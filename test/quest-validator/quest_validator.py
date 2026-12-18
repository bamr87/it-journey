#!/usr/bin/env python3
"""
Quest Validator - IT-Journey Quest Testing Framework
Validates quest structure, content, and quality standards

Author: IT-Journey Team
Created: 2025-10-08
Version: 2.1.0

2.1.0 adds the report-only checks of the quest overhaul (ADR 0003): the body
skeleton defined in ``quest_registry.SKELETON_PROFILES``, figures, expected
output and the ``verified:`` block. They are listed as *advisories* and do not
change a quest's score or pass/fail unless ``--skeleton warn`` is given.
"""

import argparse
import os
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import yaml

# Single source of truth for taxonomy + schema. Import the registry so the
# validator can never drift from the data layer / templates / scaffolder.
_REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_REPO_ROOT / "scripts" / "quest"))
import quest_registry as reg  # noqa: E402
import quest_lib  # noqa: E402

__version__ = "2.1.0"


@dataclass
class ValidationResult:
    """Stores validation results for a quest"""
    quest_file: str
    passed: bool = True
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    info: List[str] = field(default_factory=list)
    # Report-only findings (skeleton, expected output, verified block). They
    # never affect score or pass/fail; ``--skeleton warn`` promotes them.
    advisories: List[str] = field(default_factory=list)
    skeleton: Optional[Dict] = None
    signals: Dict = field(default_factory=dict)
    score: int = 0
    max_score: int = 0

class QuestValidator:
    """Validates IT-Journey quest files against standards"""
    
    # Required frontmatter fields — canonical set, owned by the registry.
    REQUIRED_FIELDS = list(reg.REQUIRED_FIELDS)
    # Required fields a _config.yml default can never satisfy.
    NEVER_DEFAULTED = {'permalink'}

    # Enhanced quest hierarchy fields (scored as quality bonuses, not required).
    # quest_relationships / learning_paths are retired (migrated into
    # quest_dependencies), so they are no longer rewarded here.
    HIERARCHY_FIELDS = [
        'quest_line', 'quest_arc', 'prerequisites', 'quest_dependencies',
        'rewards', 'validation_criteria'
    ]

    # Playable quest_type values and difficulty enum — from the registry.
    VALID_QUEST_TYPES = list(reg.QUEST_TYPES)
    VALID_DIFFICULTIES = list(reg.DIFFICULTIES)

    # Level format pattern (4-bit binary) — from the registry.
    LEVEL_PATTERN = reg.LEVEL_RE

    # Canonical permalink regex per quest_type. Side quests are FLATTENED to
    # /quests/XXXX/slug/ (no /side-quests/ segment) per the routing model.
    #   main_quest / side_quest / epic_quest : /quests/XXXX/slug/
    #   bonus_quest                          : /quests/codex/slug/
    #   any page under pages/_quests/codex/  : /quests/codex/slug/ (epic hubs)
    CODEX_PERMALINK_RE = re.compile(r'^/quests/codex/[a-z0-9][a-z0-9-]*/$')
    PERMALINK_PATTERNS = {
        'main_quest':  re.compile(r'^/quests/[01]{4}/[a-z0-9][a-z0-9-]*/$'),
        'side_quest':  re.compile(r'^/quests/[01]{4}/[a-z0-9][a-z0-9-]*/$'),
        'epic_quest':  re.compile(r'^/quests/[01]{4}/[a-z0-9][a-z0-9-]*/$'),
        'bonus_quest': re.compile(r'^/quests/codex/[a-z0-9][a-z0-9-]*/$'),
    }

    # Generic canonical permalink regex (any valid quest-tree path)
    PERMALINK_RE = re.compile(
        r'^/quests/'
        r'('
        r'[01]{4}/[a-z0-9][a-z0-9-]*'               # quest:       /quests/XXXX/slug/
        r'|[01]{4}'                                  # level index: /quests/XXXX/
        r'|codex/[a-z0-9][a-z0-9-]*'                # codex/bonus: /quests/codex/slug/
        r'|templates/[a-z0-9][a-z0-9-]*'            # template:    /quests/templates/slug/
        r'|tools/[a-z0-9][a-z0-9-]*'                # tools:       /quests/tools/slug/
        r'|docs/[a-z0-9][a-z0-9-]*'                 # docs:        /quests/docs/slug/
        r')/$'
    )

    def __init__(self, verbose: bool = False, exclude_drafts: bool = False, fail_threshold: int = 0, config_path: Optional[str] = None,
                 skeleton_mode: str = 'report'):
        self.verbose = verbose
        # report: skeleton findings are advisories (default) · warn: they are
        # warnings · off: the skeleton and learning-signal checks do not run.
        self.skeleton_mode = skeleton_mode
        self.exclude_drafts = exclude_drafts
        self.fail_threshold = fail_threshold
        self.results: List[ValidationResult] = []
        self.config_defaults: Dict[str, set] = {}  # path -> set of default field names
        if config_path:
            self._load_config_defaults(config_path)

    def _load_config_defaults(self, config_path: str):
        """Load default values from _config.yml to exclude from required field checks.

        Parses the 'defaults' section and maps each scope path to the set of
        field names that have values defined, so the validator can skip those
        fields when checking individual files.
        """
        try:
            with open(config_path, 'r') as f:
                raw = f.read()
            try:
                config = yaml.safe_load(raw)
            except yaml.YAMLError:
                # _config.yml may use YAML anchors/aliases that safe_load can't handle.
                # Fall back to extracting the defaults section via regex.
                config = self._parse_defaults_fallback(raw)
            if not config or 'defaults' not in config:
                return
            for entry in config['defaults']:
                scope = entry.get('scope', {})
                values = entry.get('values', {})
                path = scope.get('path', '')
                if path and values:
                    fields_with_defaults = {k for k, v in values.items() if v}
                    if path in self.config_defaults:
                        self.config_defaults[path] |= fields_with_defaults
                    else:
                        self.config_defaults[path] = fields_with_defaults
            if self.verbose:
                for p, fields in self.config_defaults.items():
                    self.log_info(f"Config defaults for '{p}': {sorted(fields)}")
        except Exception as e:
            self.log_warning(f"Could not load config defaults from {config_path}: {e}")

    def _parse_defaults_fallback(self, raw: str) -> Optional[Dict]:
        """Extract the defaults section from _config.yml when full YAML parsing fails.

        Uses line-by-line parsing to extract scope paths and their value keys,
        handling YAML anchors by stripping anchor/alias syntax before parsing.
        """
        # Find defaults: up to the next top-level key (non-indented, non-blank, non-comment line)
        defaults_match = re.search(
            r'^(defaults:\s*\n(?:(?:[ \t#].*|)\n)*)',
            raw, re.MULTILINE
        )
        if not defaults_match:
            return None

        defaults_text = defaults_match.group(1)
        # Strip YAML anchors (&name) and aliases (*name) so safe_load can handle it
        cleaned = re.sub(r'&\w+\s*', '', defaults_text)
        cleaned = re.sub(r'\*\w+', '""', cleaned)
        try:
            parsed = yaml.safe_load(cleaned)
            if isinstance(parsed, dict):
                return parsed
        except yaml.YAMLError:
            pass
        return None

    def _get_config_default_fields(self, filepath: Path) -> set:
        """Return the set of frontmatter fields that have defaults in _config.yml for the given file path.

        Matches are based on the file path containing the scope path from _config.yml,
        with more specific paths (longer) taking priority via accumulation.
        """
        defaults = set()
        file_str = str(filepath)
        # Sort by path length so broader scopes are applied first, then narrower scopes add on top
        for scope_path in sorted(self.config_defaults, key=len):
            if scope_path in file_str:
                defaults |= self.config_defaults[scope_path]
        return defaults
    
    def log_info(self, message: str):
        """Log info message"""
        if self.verbose:
            print(f"ℹ️  {message}")
    
    def log_success(self, message: str):
        """Log success message"""
        print(f"✅ {message}")
    
    def log_warning(self, message: str):
        """Log warning message"""
        print(f"⚠️  {message}")
    
    def log_error(self, message: str):
        """Log error message"""
        print(f"❌ {message}")
    
    def extract_frontmatter(self, content: str) -> Tuple[Optional[Dict], str]:
        """Extract YAML frontmatter from markdown file"""
        # Match frontmatter between --- delimiters
        pattern = r'^---\s*\n(.*?)\n---\s*\n(.*)'
        match = re.match(pattern, content, re.DOTALL)
        
        if not match:
            return None, content
        
        try:
            frontmatter = yaml.safe_load(match.group(1))
            body = match.group(2)
            return frontmatter, body
        except yaml.YAMLError as e:
            self.log_error(f"YAML parsing error: {e}")
            return None, content
    
    def validate_frontmatter_required(self, fm: Dict, result: ValidationResult, filepath: Optional[Path] = None):
        """Validate required frontmatter fields, excluding those with defaults in _config.yml"""
        self.log_info("Validating required frontmatter fields...")
        
        config_defaults = self._get_config_default_fields(filepath) if filepath else set()
        
        for field in self.REQUIRED_FIELDS:
            # _config.yml gives every quest a default permalink pattern, but the
            # canonical /quests/XXXX/slug/ URL can only come from the quest itself.
            defaulted = field in config_defaults and field not in self.NEVER_DEFAULTED
            if defaulted and (field not in fm or not fm[field]):
                result.info.append(f"Field '{field}' has default in _config.yml, skipping requirement")
                result.score += 1
                result.max_score += 1
                continue
            if field not in fm or not fm[field]:
                result.errors.append(f"Missing required field: {field}")
                result.passed = False
            else:
                result.score += 1
                result.max_score += 1

        # fmContentType must equal 'quest' for playable content. Authors who
        # need a different content type should not run the quest validator on
        # the file (the test/quest-validator pipeline already skips templates,
        # docs, and codex examples).
        if 'fmContentType' in fm and fm['fmContentType'] not in ('quest', None, ''):
            result.errors.append(
                f"fmContentType must equal 'quest' for quest content, got {fm['fmContentType']!r}"
            )
            result.passed = False
    
    def validate_frontmatter_hierarchy(self, fm: Dict, result: ValidationResult):
        """Validate enhanced quest hierarchy fields"""
        self.log_info("Validating quest hierarchy fields...")
        
        for field in self.HIERARCHY_FIELDS:
            if field in fm and fm[field]:
                result.score += 1
                result.info.append(f"Enhanced field present: {field}")
            else:
                result.warnings.append(f"Missing enhanced field: {field}")
            result.max_score += 1
    
    def validate_level_format(self, fm: Dict, result: ValidationResult):
        """Validate level format (binary)"""
        if 'level' not in fm:
            return
        
        level = str(fm['level'])
        if not self.LEVEL_PATTERN.match(level):
            result.errors.append(f"Invalid level format: {level}. Must be 4-digit binary (e.g., '0010')")
            result.passed = False
        else:
            result.score += 5
            decimal = int(level, 2)
            result.info.append(f"Level {level} (decimal: {decimal}) valid")
        result.max_score += 5
    
    def validate_difficulty(self, fm: Dict, result: ValidationResult):
        """Validate difficulty level"""
        if 'difficulty' not in fm:
            return
        
        difficulty = fm['difficulty']
        if difficulty not in self.VALID_DIFFICULTIES:
            result.errors.append(f"Invalid difficulty: {difficulty}. Must be one of {self.VALID_DIFFICULTIES}")
            result.passed = False
        else:
            result.score += 5
            result.info.append(f"Difficulty {difficulty} valid")
        result.max_score += 5
    
    def validate_estimated_time(self, fm: Dict, result: ValidationResult):
        """Validate estimated time format"""
        if 'estimated_time' not in fm:
            return
        
        time = fm['estimated_time']
        # Canonical format (registry): "N minutes", "N-M minutes", "N hours", "N-M hours".
        if not reg.ESTIMATED_TIME_RE.match(str(time)):
            result.warnings.append(f"Estimated time format unusual: {time}. Use 'N-M minutes' or 'N-M hours'")
        else:
            result.score += 2
        result.max_score += 2

    def validate_quest_type(self, fm: Dict, result: ValidationResult):
        """Validate quest_type against the canonical enum."""
        if 'quest_type' not in fm or not fm['quest_type']:
            return  # absence is caught by required-field validation
        qt = fm['quest_type']
        if qt not in self.VALID_QUEST_TYPES:
            result.errors.append(
                f"Invalid quest_type: {qt!r}. Must be one of {self.VALID_QUEST_TYPES}"
            )
            result.passed = False
        else:
            result.score += 5
            result.info.append(f"quest_type {qt} valid")
        result.max_score += 5

    def validate_primary_technology(self, fm: Dict, result: ValidationResult):
        """Reject corrupted numeric primary_technology values (e.g. 1, 8, 64)."""
        pt = fm.get('primary_technology')
        if pt is None or str(pt).strip() == '':
            return
        if re.fullmatch(r'\d+', str(pt).strip()):
            result.errors.append(
                f"primary_technology is a corrupted numeric value ({pt!r}); "
                f"set it to a technology slug (e.g. 'github-copilot')"
            )
            result.passed = False

    def validate_slug_matches_filename(self, fm: Dict, result: ValidationResult,
                                       filepath: Optional[Path] = None):
        """Warn when the permalink slug doesn't match the filename slug."""
        if filepath is None or not fm.get('permalink'):
            return
        if filepath.name.upper() in ('README.MD', 'INDEX.MD', 'HOME.MD'):
            return
        perm_slug = reg.slug_from_permalink(str(fm['permalink']))
        file_slug = reg.slug_from_filename(filepath.name)
        if perm_slug and file_slug and perm_slug != file_slug:
            result.warnings.append(
                f"Filename slug '{file_slug}' does not match permalink slug '{perm_slug}'"
            )
    
    def validate_permalink(self, fm: Dict, result: ValidationResult, filepath: Optional[Path] = None):
        """Validate permalink against canonical pattern based on quest_type"""
        if 'permalink' not in fm or fm['permalink'] is None:
            return

        permalink = fm['permalink']
        quest_type = fm.get('quest_type', 'main_quest')
        level = str(fm.get('level', ''))

        # Must start with /quests/
        if not permalink.startswith('/quests/'):
            result.errors.append(f"Permalink should start with '/quests/': {permalink}")
            result.passed = False
            result.max_score += 5
            return

        # Reject broken paths (relative or literal README)
        if '../' in permalink or 'README' in permalink:
            result.errors.append(f"Broken permalink (contains relative path or README): {permalink}")
            result.passed = False
            result.max_score += 5
            return

        # Reject the obsolete /quests/level-XXXX-slug/ format outright.
        if re.match(r'^/quests/level-[01]{4}', permalink):
            result.errors.append(f"Obsolete permalink format (use /quests/XXXX/slug/): {permalink}")
            result.passed = False
            result.max_score += 5
            return

        # A page that lives in pages/_quests/codex/ (an epic campaign hub) is
        # served from /quests/codex/<slug>/ whatever its quest_type.
        in_codex = filepath is not None and 'codex' in filepath.parts

        # Validate quest_type ↔ permalink prefix
        pattern = self.CODEX_PERMALINK_RE if in_codex else self.PERMALINK_PATTERNS.get(quest_type)
        if pattern:
            if not pattern.match(permalink):
                if in_codex or quest_type == 'bonus_quest':
                    expected = "/quests/codex/<slug>/"
                elif quest_type in ('main_quest', 'side_quest', 'epic_quest'):
                    expected = f"/quests/{level or 'XXXX'}/<slug>/"
                else:
                    expected = f"canonical pattern for quest_type='{quest_type}'"
                result.errors.append(
                    f"Permalink '{permalink}' does not match expected pattern for "
                    f"quest_type='{quest_type}'. Expected: {expected}"
                )
                result.passed = False
            else:
                result.score += 5
                result.info.append(f"Permalink canonical for {quest_type}: {permalink}")
        else:
            # Unknown quest_type — use generic regex, warn only
            if not self.PERMALINK_RE.match(permalink):
                result.warnings.append(
                    f"Permalink '{permalink}' may not follow canonical convention for quest_type='{quest_type}'"
                )
            else:
                result.score += 5

        # For a level-folder quest: cross-check level in permalink against level field
        if not in_codex and quest_type in ('main_quest', 'side_quest', 'epic_quest') and level:
            level_str = str(level).zfill(4)
            if not permalink.startswith(f"/quests/{level_str}/"):
                result.warnings.append(
                    f"Permalink level does not match frontmatter level. "
                    f"level={level}, permalink={permalink}"
                )

        result.max_score += 5

    def validate_dir_level_match(self, fm: Dict, result: ValidationResult, filepath: Optional[Path] = None):
        """Validate that the file's directory name (4-digit binary) matches frontmatter level"""
        if filepath is None or 'level' not in fm:
            return

        level = str(fm.get('level', ''))
        dir_level = None
        for part in self._quest_parts(filepath)[:-1]:
            if re.match(r'^\d{4}$', part):
                dir_level = part
                break

        if dir_level and level and dir_level != level:
            result.errors.append(
                f"Directory level '{dir_level}' does not match frontmatter level '{level}'"
            )
            result.passed = False
        elif dir_level and level:
            result.info.append(f"Directory level matches frontmatter level: {level}")
    
    def validate_content_structure(self, body: str, result: ValidationResult, fm: Optional[Dict] = None):
        """Validate quest content structure.

        ``## 🎯 Quest Objectives`` is the canonical section authors must
        provide (per ``.github/instructions/quest.instructions.md``). It is
        promoted to an error here so CI blocks merges that drop it.
        """
        self.log_info("Validating content structure...")

        fm = fm or {}
        # Hard requirement — fails the quest if missing. A draft is unfinished
        # by definition, so there it is a warning (the placeholder check still
        # keeps a draft out of the published set).
        if re.search(r'##\s+🎯\s+Quest Objectives', body, re.IGNORECASE):
            result.score += 3
            result.info.append("Found: Quest Objectives section")
        elif reg.is_draft(fm):
            result.warnings.append("Draft is missing '## 🎯 Quest Objectives' — required before publishing")
        else:
            result.errors.append("Missing required section: '## 🎯 Quest Objectives'")
            result.passed = False
        result.max_score += 3

        # Recommended sections — emit warnings only.
        recommended_sections = [
            (r'##\s+🗺️\s+Quest Prerequisites', 'Quest Prerequisites section'),
        ]
        # The platform section is asked for only when the quest does not declare
        # a single operating system: a Linux-only quest has no platforms to choose.
        env = fm.get('environment') if isinstance(fm.get('environment'), dict) else {}
        os_list = env.get('os') if isinstance(env.get('os'), list) else None
        if os_list is None or len(os_list) != 1:
            recommended_sections.append(
                (r'##\s+🌍\s+Choose Your Adventure Platform', 'Platform-specific instructions'))
        for pattern, description in recommended_sections:
            if re.search(pattern, body, re.IGNORECASE):
                result.score += 3
                result.info.append(f"Found: {description}")
            else:
                result.warnings.append(f"Missing recommended section: {description}")
            result.max_score += 3
    
    def validate_code_blocks(self, body: str, result: ValidationResult):
        """Validate code blocks have language specifications"""
        self.log_info("Validating code blocks...")
        
        # Find opening code fences only (not closing fences)
        # Handles nested fences: a fence opened with N backticks is only closed
        # by a line with >= N backticks and no language identifier.
        # Lines inside a higher-level fence are treated as content, not fences.
        lines = body.split('\n')
        fence_stack = []  # stack of backtick counts for nested fences
        total_blocks = 0
        unspecified_count = 0
        for line in lines:
            stripped = line.strip()
            # Match lines that are only backticks (3+) optionally followed by a language id
            m = re.match(r'^(`{3,})(.*)', stripped)
            if m:
                tick_count = len(m.group(1))
                lang = m.group(2).strip()
                if fence_stack and tick_count >= fence_stack[-1] and not lang:
                    # Closing fence: >= same backtick count and no language
                    fence_stack.pop()
                elif not fence_stack or tick_count < fence_stack[-1]:
                    # Opening fence at top level or nested inside a higher fence
                    if not fence_stack:
                        # Only count top-level fences for validation
                        total_blocks += 1
                        if not lang:
                            unspecified_count += 1
                    fence_stack.append(tick_count)
        
        if total_blocks > 0:
            if unspecified_count > 0:
                result.warnings.append(f"{unspecified_count} code blocks without language specification")
            else:
                result.score += 5
                result.info.append(f"All {total_blocks} code blocks have language specification")
            result.max_score += 5
    
    def validate_checkboxes(self, body: str, result: ValidationResult):
        """Validate presence of interactive checkboxes"""
        self.log_info("Validating interactive elements...")
        
        checkboxes = re.findall(r'- \[ \]', body)
        if checkboxes:
            result.score += 5
            result.info.append(f"Found {len(checkboxes)} interactive checkboxes for learner engagement")
        else:
            result.warnings.append("No interactive checkboxes found. Consider adding checklist items.")
        result.max_score += 5
    
    def validate_fantasy_theme(self, body: str, fm: Dict, result: ValidationResult):
        """Validate fantasy/gamification theme elements"""
        self.log_info("Validating fantasy theme integration...")
        
        fantasy_indicators = [
            r'quest',
            r'adventure',
            r'(spell|magic|enchant)',
            r'(wizard|master|hero)',
            r'(tower|realm|kingdom)',
            r'🎯|⚔️|🏆|🌟|🧙',  # Emoji indicators
        ]
        
        theme_score = 0
        for pattern in fantasy_indicators:
            if re.search(pattern, body, re.IGNORECASE):
                theme_score += 1
        
        if theme_score >= 4:
            result.score += 10
            result.info.append(f"Strong fantasy theme integration (score: {theme_score}/6)")
        elif theme_score >= 2:
            result.score += 5
            result.warnings.append(f"Moderate fantasy theme integration (score: {theme_score}/6)")
        else:
            result.warnings.append("Limited fantasy theme integration. Consider adding more gamification elements.")
        result.max_score += 10
    
    def validate_accessibility(self, body: str, result: ValidationResult):
        """Validate the images a reader sees: markdown ``![alt](src)`` and HTML
        ``<img>``, outside fenced code. Every one needs alt text, and a
        root-relative ``src`` must point at a file that exists."""
        self.log_info("Validating figures...")

        figures = quest_lib.extract_figures(body)
        result.signals['figures'] = len(figures)
        if not figures:
            return
        empty_alt = [f for f in figures if not f.alt]
        missing = []
        for fig in figures:
            target = quest_lib.figure_path(fig.src)
            if target is not None and not target.exists():
                missing.append(fig.src)
        if empty_alt:
            result.warnings.append(f"{len(empty_alt)} images missing alt text")
        else:
            result.score += 3
            result.info.append(f"All {len(figures)} images have alt text")
        result.max_score += 3
        for src in missing:
            result.warnings.append(f"Image file not found: {src}")

    def validate_skeleton(self, fm: Dict, body: str, result: ValidationResult,
                          filepath: Optional[Path] = None):
        """Compare the body with its skeleton profile (registry SKELETON_PROFILES).

        Report-only: findings go to ``result.advisories`` and never change the
        score. With ``skeleton_mode == 'warn'`` they are warnings instead, so
        ``--strict`` can ratchet a harmonized corpus.
        """
        if self.skeleton_mode == 'off':
            return
        report = quest_lib.analyze_skeleton(fm, body, filepath)
        result.skeleton = report.as_dict()
        sink = result.warnings if self.skeleton_mode == 'warn' else result.advisories
        for section_id in report.missing:
            heading = reg.canonical_heading(section_id, report.profile)
            suffix = " N: <title>" if section_id == 'chapter' else ""
            sink.append(f"Skeleton: missing section '## {heading}{suffix}'")
        for current, canonical in report.renames:
            sink.append(f"Skeleton: rename '## {current}' to '## {canonical}'")
        if report.out_of_order:
            names = ", ".join(reg.SECTIONS[s]['title'] for s in report.out_of_order)
            sink.append(f"Skeleton: sections out of canonical order ({names})")

    def validate_learning_signals(self, fm: Dict, body: str, result: ValidationResult):
        """Report-only signals from the quest quality bar: does the quest show
        expected output, and does it record when it was last verified?"""
        if self.skeleton_mode == 'off':
            return
        sink = result.warnings if self.skeleton_mode == 'warn' else result.advisories
        shows_output = quest_lib.shows_expected_output(body)
        result.signals['expected_output'] = shows_output
        has_commands = bool(quest_lib.runnable_snippets(body))
        if has_commands and not shows_output:
            sink.append("No expected output shown for any command")
        verified = fm.get('verified')
        ok = isinstance(verified, dict) and all(verified.get(k) for k in reg.VERIFIED_REQUIRED_KEYS)
        result.signals['verified'] = ok
        if not ok:
            sink.append("No 'verified:' block (date, by) recording the last run as written")
    
    def validate_citations(self, body: str, result: ValidationResult):
        """Validate presence of citations and references"""
        self.log_info("Validating citations...")
        
        # Look for citations or references sections
        if re.search(r'(##\s+.*Citations?|##\s+.*References?|##\s+.*Resources?)', body, re.IGNORECASE):
            result.score += 5
            result.info.append("Citations/references section found")
        else:
            result.warnings.append("No citations/references section found. Consider adding external resources.")
        result.max_score += 5
    
    # Path components that mark content this validator does not score. Owned by
    # the registry (SKIP_SUBDIRS + the transitional UNSCORED_SUBDIRS); 'scripts'
    # is the helper-script folder that sits beside a quest. When the validator
    # is invoked on a single file (e.g. by CI iterating changed files) it uses
    # the same scope, so collection meta files are not scored as quests.
    NON_QUEST_DIR_PARTS = set(reg.SKIP_SUBDIRS) | set(reg.UNSCORED_SUBDIRS) | {'scripts'}

    @staticmethod
    def _quest_parts(filepath: Path) -> Tuple[str, ...]:
        """Path components below the quest collection. A clone that happens to
        live under a folder called ``tools`` or ``0001`` must not change which
        quests are scored or what level they are checked against."""
        parts = filepath.parts
        if '_quests' in parts:
            last = len(parts) - 1 - parts[::-1].index('_quests')
            return parts[last + 1:]
        return parts

    @classmethod
    def _is_non_quest_file(cls, filepath: Path) -> Optional[str]:
        """Return a skip reason string when filepath isn't quest content."""
        name = filepath.name
        if name.upper() in ('README.MD', 'INDEX.MD', 'HOME.MD'):
            return 'collection meta file (README/INDEX/HOME)'
        stem = filepath.stem
        if stem.isupper() and '_' in stem:
            # NETWORK_REPORT, QUEST_BUILD_PLAN, PHASE1_COMPLETE, etc.
            return 'collection report/meta file (ALL_CAPS_NAME)'
        for part in cls._quest_parts(filepath)[:-1]:
            if part in cls.NON_QUEST_DIR_PARTS:
                return f"non-quest directory ({part}/)"
        return None

    def validate_quest_file(self, filepath: Path) -> ValidationResult:
        """Validate a single quest file"""
        result = ValidationResult(quest_file=str(filepath))
        
        self.log_info(f"\n{'='*60}")
        self.log_info(f"Validating: {filepath.name}")
        self.log_info(f"{'='*60}")

        skip_reason = self._is_non_quest_file(filepath)
        if skip_reason:
            # Mark passing with zero score so per-file CI loops treat the
            # file as accepted (these files have their own validators).
            result.info.append(f"Skipped: {skip_reason}")
            return result

        try:
            # Try UTF-8 first, then fallback to other encodings
            try:
                content = filepath.read_text(encoding='utf-8')
            except UnicodeDecodeError:
                # Try with error handling
                content = filepath.read_text(encoding='utf-8', errors='replace')
                self.log_warning(f"File contains invalid UTF-8 characters, replaced with placeholders")
        except Exception as e:
            result.errors.append(f"Failed to read file: {e}")
            result.passed = False
            return result
        
        # Extract frontmatter
        frontmatter, body = self.extract_frontmatter(content)
        
        if frontmatter is None:
            result.errors.append("Failed to parse frontmatter")
            result.passed = False
            return result

        # Files explicitly marked as non-quest content (codex examples,
        # templates, documentation) should not be scored against quest rules.
        # Authors can mark such files with fmContentType != 'quest'.
        if frontmatter.get('fmContentType') and frontmatter['fmContentType'] != 'quest':
            result.info.append(
                f"Skipped: fmContentType={frontmatter['fmContentType']!r} (not a quest)"
            )
            return result

        # Check if this is a draft and we should skip it
        is_draft = frontmatter.get('draft', False)
        if is_draft and self.exclude_drafts:
            result.info.append("Skipped: draft quest (--exclude-drafts)")
            return result
        
        # Run all validations
        self.validate_frontmatter_required(frontmatter, result, filepath)
        self.validate_frontmatter_hierarchy(frontmatter, result)
        self.validate_level_format(frontmatter, result)
        self.validate_difficulty(frontmatter, result)
        self.validate_quest_type(frontmatter, result)
        self.validate_primary_technology(frontmatter, result)
        self.validate_estimated_time(frontmatter, result)
        self.validate_permalink(frontmatter, result, filepath)
        self.validate_dir_level_match(frontmatter, result, filepath)
        self.validate_slug_matches_filename(frontmatter, result, filepath)
        self.validate_content_structure(body, result, frontmatter)
        self.validate_skeleton(frontmatter, body, result, filepath)
        self.validate_learning_signals(frontmatter, body, result)
        self.validate_code_blocks(body, result)
        self.validate_checkboxes(body, result)
        self.validate_fantasy_theme(body, frontmatter, result)
        self.validate_accessibility(body, result)
        self.validate_citations(body, result)
        self.validate_liquid_safety(body, result)
        self.validate_placeholder_status(frontmatter, body, result)
        
        # Check against fail threshold
        if self.fail_threshold > 0 and result.max_score > 0:
            score_pct = (result.score / result.max_score) * 100
            if score_pct < self.fail_threshold:
                if reg.is_draft(frontmatter):
                    # A draft is not in any quest list; it has to reach the
                    # threshold before draft: true comes off, not before.
                    result.warnings.append(
                        f"Draft scores {score_pct:.1f}%, below the {self.fail_threshold}% "
                        f"threshold it must reach before publishing")
                else:
                    result.errors.append(f"Score {score_pct:.1f}% below threshold {self.fail_threshold}%")
                    result.passed = False
        
        return result
    
    def print_result(self, result: ValidationResult):
        """Print validation result"""
        print(f"\n{'='*60}")
        print(f"Quest: {Path(result.quest_file).name}")
        print(f"{'='*60}")
        
        # Overall status
        if result.passed and not result.warnings:
            self.log_success("PASSED - Excellent quest quality!")
        elif result.passed:
            self.log_success("PASSED - With warnings")
        else:
            self.log_error("FAILED - Needs improvement")
        
        # Score
        percentage = (result.score / result.max_score * 100) if result.max_score > 0 else 0
        print(f"\n📊 Quality Score: {result.score}/{result.max_score} ({percentage:.1f}%)")
        
        # Errors
        if result.errors:
            print(f"\n❌ Errors ({len(result.errors)}):")
            for error in result.errors:
                try:
                    # Ensure the error message is properly encoded
                    safe_error = str(error).encode('utf-8', errors='replace').decode('utf-8')
                    print(f"   • {safe_error}")
                except Exception:
                    print(f"   • [Error message contains invalid characters]")
        
        # Warnings
        if result.warnings:
            print(f"\n⚠️  Warnings ({len(result.warnings)}):")
            for warning in result.warnings:
                try:
                    # Ensure the warning message is properly encoded
                    safe_warning = str(warning).encode('utf-8', errors='replace').decode('utf-8')
                    print(f"   • {safe_warning}")
                except Exception:
                    print(f"   • [Warning message contains invalid characters]")
        
        # Advisories (report-only)
        if result.advisories:
            print(f"\n🧭 Advisories — report-only ({len(result.advisories)}):")
            for advisory in result.advisories:
                print(f"   • {advisory}")

        # Info
        if self.verbose and result.info:
            print(f"\nℹ️  Information ({len(result.info)}):")
            for info in result.info:
                try:
                    # Ensure the info message is properly encoded
                    safe_info = str(info).encode('utf-8', errors='replace').decode('utf-8')
                    print(f"   • {safe_info}")
                except Exception:
                    print(f"   • [Info message contains invalid characters]")
    
    def validate_liquid_safety(self, body: str, result: ValidationResult):
        """Catch unbalanced ``{% raw %}`` / ``{% endraw %}`` — a single unclosed
        raw tag aborts the WHOLE Jekyll build, so it is a hard error.
        """
        raws = len(re.findall(r'\{%-?\s*raw\s*-?%\}', body))
        endraws = len(re.findall(r'\{%-?\s*endraw\s*-?%\}', body))
        if raws != endraws:
            result.errors.append(
                f"Unbalanced Liquid raw tags ({raws} raw / {endraws} endraw) — "
                f"an unclosed raw block breaks the site build. Wrap each Liquid "
                f"example in a matched {{% raw %}}…{{% endraw %}} pair."
            )
            result.passed = False

    def validate_placeholder_status(self, fm: Dict, body: str, result: ValidationResult):
        """A placeholder/scaffold quest is a PUBLICATION BLOCKER unless it is
        explicitly marked ``draft: true``. This is what stops unfinished
        ``[technology]`` scaffolds from shipping as "passing".
        """
        # Authoritative signals from the registry: the "🔮 Placeholder ..."
        # marker and the [technology]/[Advanced Topic]/... token regex.
        placeholder = reg.has_placeholder_marker(body)

        # Legacy template bracket placeholders (e.g. [Requirement 1], [Badge Name]).
        bracket_hits = len(re.findall(
            r'\[(?:Requirement \d|Badge Name|Next Quest|Side Quest|Achievement|'
            r'Brief description|Complex Implementation|How to verify|'
            r'What to build|Suggested Quest|Related|Your |Technology|'
            r'Advanced Skill|Integration Skill|Campaign|Story arc)\b[^\]]*\]',
            body, re.IGNORECASE
        ))
        if bracket_hits >= 3:
            placeholder = True

        # Very short body is also a placeholder signal.
        body_lines = [l for l in body.strip().split('\n') if l.strip()]
        if len(body_lines) < 20:
            placeholder = True

        if not placeholder:
            return

        # Record for the report's placeholder count regardless of draft status.
        result.info.append("PLACEHOLDER_QUEST: scaffold/placeholder content detected")
        if reg.is_draft(fm):
            result.warnings.append(
                "Placeholder content allowed because draft: true — fill in before publishing"
            )
        else:
            result.errors.append(
                "PLACEHOLDER_QUEST: unfinished scaffold (placeholder tokens or the "
                "'🔮 Placeholder (Content to be developed)' marker present). "
                "Write real content or set 'draft: true'."
            )
            result.passed = False

    def validate_directory(self, directory: Path, pattern: str = "*.md", recursive: bool = True) -> List[ValidationResult]:
        """Validate all quest files in a directory"""
        # Skip directories that are not quest content
        skip_dirs = self.NON_QUEST_DIR_PARTS
        
        if recursive:
            quest_files = sorted(directory.rglob(pattern))
        else:
            quest_files = sorted(directory.glob(pattern))
        
        if not quest_files:
            self.log_warning(f"No quest files found in {directory}")
            return []
        
        self.log_info(f"Found {len(quest_files)} quest files to validate")
        
        for quest_file in quest_files:
            # Skip README, INDEX, HOME files
            if quest_file.name.upper() in ['README.MD', 'INDEX.MD', 'HOME.MD']:
                self.log_info(f"Skipping: {quest_file.name}")
                continue
            
            # Skip non-quest directories
            rel_parts = quest_file.relative_to(directory).parts
            if any(part in skip_dirs for part in rel_parts[:-1]):
                self.log_info(f"Skipping (non-quest dir): {quest_file}")
                continue
            
            # Skip files that don't have frontmatter (like NETWORK_REPORT.md)
            if quest_file.stem.isupper() and '_' in quest_file.stem:
                self.log_info(f"Skipping (non-quest file): {quest_file.name}")
                continue
            
            result = self.validate_quest_file(quest_file)
            # Skip adding draft results when --exclude-drafts is active
            if self.exclude_drafts and any('Skipped: draft quest' in i for i in result.info):
                self.log_info(f"Skipping draft: {quest_file.name}")
                continue
            # A page that is not a quest (fmContentType: codex, …) was not
            # scored, so it must not be counted as a quest that passed.
            if result.max_score == 0 and any(i.startswith('Skipped:') for i in result.info):
                self.log_info(f"Not a quest: {quest_file.name}")
                continue
            self.results.append(result)
            self.print_result(result)
        
        return self.results
    
    def generate_report(self) -> Dict:
        """Generate summary report"""
        total = len(self.results)
        passed = sum(1 for r in self.results if r.passed)
        failed = total - passed
        total_errors = sum(len(r.errors) for r in self.results)
        total_warnings = sum(len(r.warnings) for r in self.results)
        # Avoid division by zero
        scores = [r.score / r.max_score * 100 for r in self.results if r.max_score > 0]
        avg_score = sum(scores) / len(scores) if scores else 0
        
        # Count placeholders vs complete quests
        placeholders = sum(1 for r in self.results
                          if any('PLACEHOLDER_QUEST' in i for i in r.info))
        complete = total - placeholders
        
        # Per-level breakdown
        level_stats = {}
        for r in self.results:
            # Extract level from path (e.g., pages/_quests/0010/file.md → 0010)
            parts = Path(r.quest_file).parts
            level = 'root'
            for part in parts:
                if re.match(r'^\d{4}$', part):
                    level = part
                    break
            if level not in level_stats:
                level_stats[level] = {'total': 0, 'passed': 0, 'failed': 0, 'scores': [], 'placeholders': 0}
            level_stats[level]['total'] += 1
            if r.passed:
                level_stats[level]['passed'] += 1
            else:
                level_stats[level]['failed'] += 1
            if r.max_score > 0:
                level_stats[level]['scores'].append(r.score / r.max_score * 100)
            if any('PLACEHOLDER_QUEST' in i for i in r.info):
                level_stats[level]['placeholders'] += 1
        
        # Score distribution buckets
        score_distribution = {'90-100': 0, '80-89': 0, '70-79': 0, '60-69': 0, '50-59': 0, '<50': 0}
        for s in scores:
            if s >= 90: score_distribution['90-100'] += 1
            elif s >= 80: score_distribution['80-89'] += 1
            elif s >= 70: score_distribution['70-79'] += 1
            elif s >= 60: score_distribution['60-69'] += 1
            elif s >= 50: score_distribution['50-59'] += 1
            else: score_distribution['<50'] += 1
        
        # Most common errors and warnings
        error_counts = {}
        warning_counts = {}
        for r in self.results:
            for e in r.errors:
                # Normalize error messages (strip variable parts)
                key = re.sub(r': .*$', '', e)
                error_counts[key] = error_counts.get(key, 0) + 1
            for w in r.warnings:
                key = re.sub(r': .*$', '', w)
                warning_counts[key] = warning_counts.get(key, 0) + 1
        
        top_errors = sorted(error_counts.items(), key=lambda x: -x[1])[:10]
        top_warnings = sorted(warning_counts.items(), key=lambda x: -x[1])[:10]

        # Report-only roll-up: how the corpus compares with the body skeleton
        # and the quality-bar signals. None of this affects pass/fail.
        analyzed = [r for r in self.results if r.skeleton is not None]
        advisory_counts = {}
        for r in self.results:
            for a in r.advisories:
                key = re.sub(r"'## .*$", '', a).rstrip(" :'")
                advisory_counts[key] = advisory_counts.get(key, 0) + 1
        skeleton = {
            'analyzed': len(analyzed),
            'conformant': sum(1 for r in analyzed if r.skeleton.get('conformant')),
            'with_missing_sections': sum(1 for r in analyzed if r.skeleton.get('missing')),
            'with_renames': sum(1 for r in analyzed if r.skeleton.get('renames')),
            'out_of_order': sum(1 for r in analyzed if r.skeleton.get('out_of_order')),
            'expected_output': sum(1 for r in analyzed if r.signals.get('expected_output')),
            'verified': sum(1 for r in analyzed if r.signals.get('verified')),
            'with_figures': sum(1 for r in analyzed if r.signals.get('figures')),
            'total_advisories': sum(len(r.advisories) for r in self.results),
            'top_advisories': sorted(advisory_counts.items(), key=lambda x: -x[1])[:10],
        }

        return {
            'skeleton': skeleton,
            'total': total,
            'passed': passed,
            'failed': failed,
            'complete': complete,
            'placeholders': placeholders,
            'total_errors': total_errors,
            'total_warnings': total_warnings,
            'average_score': avg_score,
            'score_distribution': score_distribution,
            'level_stats': {k: {**v, 'avg_score': sum(v['scores'])/len(v['scores']) if v['scores'] else 0}
                           for k, v in sorted(level_stats.items())},
            'top_errors': top_errors,
            'top_warnings': top_warnings,
            'results': self.results
        }
    
    def print_summary(self, detailed: bool = False):
        """Print validation summary"""
        report = self.generate_report()
        
        print(f"\n{'='*60}")
        print("VALIDATION SUMMARY")
        print(f"{'='*60}")
        print(f"Total Quests:     {report['total']}")
        print(f"  Complete:       {report['complete']}")
        print(f"  Placeholders:   {report['placeholders']}")
        print(f"Passed:           {report['passed']} ✅")
        print(f"Failed:           {report['failed']} ❌")
        print(f"Total Errors:     {report['total_errors']}")
        print(f"Total Warnings:   {report['total_warnings']}")
        print(f"Average Score:    {report['average_score']:.1f}%")
        print(f"{'='*60}")
        
        if detailed:
            print(f"\n{'='*60}")
            print("SCORE DISTRIBUTION")
            print(f"{'='*60}")
            for bucket, count in report['score_distribution'].items():
                bar = '█' * count
                print(f"  {bucket:>7}: {count:3d} {bar}")
            
            print(f"\n{'='*60}")
            print("PER-LEVEL BREAKDOWN")
            print(f"{'='*60}")
            print(f"{'Level':<8} {'Total':>5} {'Pass':>5} {'Fail':>5} {'Avg%':>6} {'Placeholders':>12}")
            print(f"{'-'*46}")
            for level, stats in report.get('level_stats', {}).items():
                avg = stats.get('avg_score', 0)
                print(f"{level:<8} {stats['total']:>5} {stats['passed']:>5} {stats['failed']:>5} {avg:>5.1f}% {stats['placeholders']:>12}")
            
            if report['top_errors']:
                print(f"\n{'='*60}")
                print("TOP ERRORS")
                print(f"{'='*60}")
                for err, count in report['top_errors']:
                    print(f"  [{count:3d}x] {err}")
            
            if report['top_warnings']:
                print(f"\n{'='*60}")
                print("TOP WARNINGS")
                print(f"{'='*60}")
                for warn, count in report['top_warnings']:
                    print(f"  [{count:3d}x] {warn}")

            sk = report['skeleton']
            if sk['analyzed']:
                print(f"\n{'='*60}")
                print("SKELETON AND QUALITY BAR (report-only)")
                print(f"{'='*60}")
                n = sk['analyzed']
                print(f"  On the canonical skeleton : {sk['conformant']:3d} / {n}")
                print(f"  Missing a required section: {sk['with_missing_sections']:3d}")
                print(f"  Headings to rename        : {sk['with_renames']:3d}")
                print(f"  Sections out of order     : {sk['out_of_order']:3d}")
                print(f"  Shows expected output     : {sk['expected_output']:3d} / {n}")
                print(f"  Has a verified: block     : {sk['verified']:3d} / {n}")
                print(f"  Has at least one figure   : {sk['with_figures']:3d} / {n}")
                for adv, count in sk['top_advisories']:
                    print(f"  [{count:3d}x] {adv}")
        
        print()

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='IT-Journey Quest Validator - Validate quest files against standards',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s quest.md                    # Validate single quest
  %(prog)s -d pages/_quests/           # Validate all quests in directory
  %(prog)s -d pages/_quests/ -v        # Verbose output
  %(prog)s quest.md --report report.json  # Generate JSON report
        '''
    )
    
    parser.add_argument('quest_file', nargs='?', help='Quest file to validate')
    parser.add_argument('-d', '--directory', help='Directory containing quest files')
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')
    parser.add_argument('-r', '--report', help='Generate JSON report to file')
    parser.add_argument('--pattern', default='*.md', help='File pattern to match (default: *.md)')
    parser.add_argument('--no-recursive', action='store_true', help='Do not recurse into subdirectories')
    parser.add_argument('--exclude-drafts', action='store_true', help='Skip quests with draft: true')
    parser.add_argument('--fail-threshold', type=int, default=0,
                        help='Minimum score percentage to pass (0=disabled, e.g. 60 or 80)')
    parser.add_argument('--summary', action='store_true', help='Show detailed aggregate summary with per-level stats')
    parser.add_argument('-c', '--config', help='Path to _config.yml to load default field values (fields with defaults are excluded from required checks)')
    parser.add_argument('--json', help='Output full results as JSON to file (alias for --report)')
    parser.add_argument('--strict', action='store_true', help='Exit non-zero if any warnings exist (in addition to errors)')
    parser.add_argument('--skeleton', choices=['report', 'warn', 'off'], default='report',
                        help='Body-skeleton and quality-bar checks: report = advisories that never '
                             'affect pass/fail (default), warn = warnings, off = skip them')
    
    args = parser.parse_args()
    
    # Validate arguments
    if not args.quest_file and not args.directory:
        parser.error("Either quest_file or --directory must be specified")
    
    # Auto-detect _config.yml if not explicitly provided
    config_path = args.config
    if not config_path:
        for candidate in [Path('_config.yml'), Path('../_config.yml'), Path('../../_config.yml')]:
            if candidate.exists():
                config_path = str(candidate)
                break

    # Create validator
    validator = QuestValidator(
        verbose=args.verbose,
        exclude_drafts=args.exclude_drafts,
        fail_threshold=args.fail_threshold,
        config_path=config_path,
        skeleton_mode=args.skeleton
    )
    
    # Validate
    if args.directory:
        directory = Path(args.directory)
        if not directory.exists():
            print(f"❌ Directory not found: {directory}")
            sys.exit(1)
        validator.validate_directory(directory, args.pattern, recursive=not args.no_recursive)
    else:
        quest_file = Path(args.quest_file)
        if not quest_file.exists():
            print(f"❌ File not found: {quest_file}")
            sys.exit(1)
        result = validator.validate_quest_file(quest_file)
        validator.results.append(result)
        validator.print_result(result)
    
    # Print summary
    validator.print_summary(detailed=args.summary)
    
    # Generate report if requested
    report_path = args.report or args.json
    if report_path:
        import json
        report = validator.generate_report()
        # Convert results to dict for JSON serialization
        report['results'] = [
            {
                'quest_file': r.quest_file,
                'passed': r.passed,
                'errors': r.errors,
                'warnings': r.warnings,
                'advisories': r.advisories,
                'skeleton': r.skeleton,
                'signals': r.signals,
                'info': r.info,
                'score': r.score,
                'max_score': r.max_score,
                'score_pct': round(r.score / r.max_score * 100, 1) if r.max_score > 0 else 0,
                'is_placeholder': any('PLACEHOLDER_QUEST' in i for i in r.info)
            }
            for r in report['results']
        ]
        # Remove non-serializable score lists from level_stats
        for level, stats in report.get('level_stats', {}).items():
            stats.pop('scores', None)
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=2)
        print(f"✅ Report generated: {report_path}")

    # Exit with appropriate code
    report = validator.generate_report()
    has_warnings = report['total_warnings'] > 0
    if args.strict and has_warnings:
        sys.exit(1)
    sys.exit(0 if report['failed'] == 0 else 1)

if __name__ == '__main__':
    main()
