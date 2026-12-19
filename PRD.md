---
title: "PRD: IT-Journey – Open-Source IT Education Platform"
description: "Product requirements for IT-Journey, an open-source educational platform with gamified quests, practical tutorials, and AI-enhanced learning"
date: 2026-03-30T19:01:29.000Z
lastmod: 2026-03-30T19:01:29.000Z
status: Living
version: 2026-03-30
auto_generated: true
generator: prd-machine
repository: https://github.com/bamr87/it-journey
---

# IT-Journey

*Open-Source IT Education Platform*

> **Status:** Living | **Version:** 2026-03-30 | **Auto-Generated:** ✅

## 0. WHY

Build **IT-Journey** — an open-source educational platform that democratizes IT education through gamified quests, practical tutorials, and AI-enhanced learning experiences, transforming complete beginners into skilled IT professionals.

**KFI:** 100% of learners who complete a quest path can demonstrate measurable skill improvement through hands-on projects in their portfolio.

## 1. MVP (Minimum Viable Promise)

### 1.1 Missions

IT-Journey's direction is to become the ultimate open home for all things IT learning — data, tools, resources and transparency, gathered in one place that anyone can inspect and reuse.

1. **Provide data, tools, resources and transparency for all stakeholders, IT educators and professionals, and the general public.** Learners from zer0 to her0, mentors, contributors, educators, and the general public are first-class audiences. The aim is a shared, open commons: the same quests, the same tools, and the same trail of evidence for everyone.
2. **Make a complete, trusted path from complete beginner to skilled professional, taught through gamified quests, practical tutorials and AI-enhanced learning.** Hands-on adventures, a binary level path, and real commands that stay correct are the system of record; a wrong lesson is a defect, not a draft. Optional AI helps authors and learners without replacing the quest as the source of truth.
3. **Put that path in every learner's, teacher's and builder's hands.** Serve it through the open site, the quest collection, the CLI and the contributor lanes, so anyone can learn, teach, and add a quest — an open toolkit for working with all things IT learning.

These missions set the course; they do not claim the work is finished. They serve the PRD purpose in §0 and the MVP in §1: an open educational platform that democratizes IT education. The earlier mission — building IT-Journey as a gamified path from complete beginner to skilled IT professional — is absorbed into these three. Every feature must trace to them.


As a **learner / contributor / educator**, I want:

- ✅ Gamified learning quests with progressive difficulty (Level 0000 → advanced)
- ✅ Practical tutorials that build real-world portfolio projects
- ✅ Multi-platform support (macOS, Windows, Linux, Cloud)
- ✅ AI-enhanced development workflows and automation
- ✅ Jekyll-based static site with GitHub Pages deployment
- ✅ Automated quality assurance (link checking, content validation)
- 🔄 Interactive terminal interface (`journey.sh`) for navigation
- 🔜 Certification tracking and skill progression metrics

### Current Content Status

| Source | Count | Status |
|--------|-------|--------|
| Learning Quests | 6 | ✅ Published |
| Total Markdown Files | 45 | ✅ Indexed |
| Implemented Features | 1 | ✅ Tracked |
| Recent Commits | 2 | ✅ Analyzed |
| Detected Issues | 1 | ⚠️ Review needed |

## 2. UX (User eXperience Flow)

```mermaid
graph TD
    A[New Learner] --> B[Visit IT-Journey Site]
    B --> C{Choose Path}
    C -->|Beginner| D[Zero to Hero Guide]
    C -->|Intermediate| E[Learning Quests]
    C -->|Advanced| F[Contribute & Create]
    D --> G[Complete Foundational Quests]
    E --> G
    G --> H[Build Portfolio Projects]
    H --> I[Skill Progression Tracked]
    I --> J[Community Recognition]
    F --> K[Create Quests/Tutorials]
    K --> J
    J --> L[🔄 Continue Learning Journey]
    L --> C
```

### User Journeys

**Beginner Path:**
1. **Discover**: Visit site → Browse quests by level
2. **Learn**: Start with Level 0000 quests → Follow step-by-step tutorials
3. **Practice**: Complete hands-on exercises → Build first projects
4. **Progress**: Track skill development → Unlock advanced content

**Contributor Path:**
1. **Explore**: Review existing content → Identify gaps or improvements
2. **Create**: Write new quests/tutorials → Follow content guidelines
3. **Submit**: Open PR → Get community feedback
4. **Iterate**: Refine based on learner outcomes

## 3. API (Atomic Programmable Interface)

### Site Navigation

| Route | Content | Purpose |
|-------|---------|---------|
| `/` | Home | Landing page with learning paths |
| `/quests/` | Quest Collection | Browse gamified learning experiences |
| `/about/features/` | Features Index | Platform capabilities |

Blog content lives at [lifehacker.dev](https://lifehacker.dev/). The retired `/posts/`, `/docs/` and `/notebooks/` routes stay in the feature catalog as deprecated (FR-ITJ-005 to FR-ITJ-007); `/docs/` redirects to `/notes/`.

### CLI Tools

```bash
# Interactive terminal interface
./journey.sh

# Local development
bundle exec jekyll serve --config _config.yml,_config_dev.yml

# Docker development
docker compose up jekyll

# Quest validation
docker compose run quest-validator

# PRD synchronization
docker compose run prd-machine ./scripts/prd-machine/prd-machine sync

# Link health check
python3 scripts/validation/link-checker.py --scope website

# Bashcrawl learning resources: sync the catalogue, then check every id pages use
make bashcrawl-resources
make bashcrawl-resources-check
```

### GitHub Actions Workflows

| Workflow | Trigger | Purpose |
|----------|---------|---------|
| `build-validation.yml` | Push/PR | Validate Jekyll build |
| `link-checker.yml` | Schedule/Manual | Check link health |
| `frontmatter-validation.yml` | Push | Validate content metadata |

### AI Orchestration Components

| Component | Location | Purpose | Status |
|-----------|----------|---------|--------|
| **JEV** | Planned (sits alongside `scripts/ai/`, `.github/instructions/`, `claude-run` action, agent workflows) | Harness-level AI orchestration engine: reasons over concepts, quests + docs to drive consistency harnesses, answer cross-cutting questions, validate quest logic. See [Roadmap](#7-road-roadmap) | 📋 Planned (not built) |

## 4. NFR (Non-Functional Realities)

| Category | Requirement | Metric | Current |
|----------|-------------|--------|---------|
| Accessibility | WCAG 2.1 AA compliance | Lighthouse score ≥90 | 🔄 In progress |
| Performance | Fast page loads | Time to Interactive <3s | ✅ Static site |
| Availability | Always accessible | 99.9% uptime | ✅ GitHub Pages |
| SEO | Discoverable content | Proper meta tags | ✅ Jekyll SEO |
| Security | Safe content delivery | HTTPS everywhere | ✅ GitHub Pages |
| Multi-Platform | Cross-OS support | macOS/Windows/Linux | ✅ Documented |
| Mobile | Responsive design | All breakpoints | ✅ CSS framework |
| Content Freshness | Regular updates | Activity within 30 days | ✅ Active |
| CI Token Policy | Use `secrets.GITHUB_TOKEN` only; no custom PAT secrets | No `GITHUB_PAT` references in workflows | ✅ Standardized |
| CI Permissions | Each workflow declares minimal required `permissions:` block | All workflows have explicit permissions | ✅ Enforced |

## 5. EDGE (Exceptions, Dependencies, Gotchas)

### Dependencies

- **Ruby 3.2+**: Jekyll runtime
- **Jekyll 3.9+**: Static site generator
- **Bundler**: Ruby dependency management
- **Python 3.8+**: Automation scripts and validation
- **Docker**: Containerized development environment
- **Git**: Version control and GitHub integration

### Platform Requirements

| Platform | Requirements | Notes |
|----------|--------------|-------|
| macOS | Homebrew, Xcode CLI | Primary development |
| Windows | WSL2 recommended | Docker Desktop |
| Linux | Standard dev tools | Native support |
| Cloud | GitHub Codespaces | Zero setup |

### Gotchas

- **Jekyll versions**: Pinned to 3.9.x for GitHub Pages compatibility
- **Ruby versions**: Use rbenv/rvm for version management
- **Large repos**: Initial clone may take time; use sparse checkout if needed
- **Binary files**: Images/media should go in `assets/` only
- **Frontmatter**: All content files require valid YAML frontmatter
- **Workflow tokens**: All GitHub Actions workflows use `secrets.GITHUB_TOKEN` (the built-in token); no custom PAT secrets (`GITHUB_PAT`, `PAT_TOKEN`) are needed or supported
- **Workflow permissions**: Each workflow must include a minimal `permissions:` block
- **Validator field checks**: The quest validator skips *required*-field checks for fields that have site-level defaults in `_config.yml`, preventing false positives on optional fields that are always populated by Jekyll

### AI Alignment Review

> ⚠️ *AI analysis unavailable: AI disabled (provider='none')*


### Detected Alignment Gaps

- 🟡 **FIX**: Bug fix suggests incomplete requirement: fix(prd-machine): eliminate false-positive requirement conflicts
  - *Action*: Consider if original requirement needs clarification

## Feature catalog

<!-- features:start v1 · generated by bamr87/bamr87 tools/governance_lint.py prd-sync from features/features.yml — edit the catalog, then re-run; do not edit this table by hand -->
Every user-facing capability has a stable id in the feature catalog [`features/features.yml`](features/features.yml). Each entry names the PRD requirements it serves (`prd:`); the trace below is the reverse view.

| ID | Feature | Status | Where | Requirements |
| --- | --- | --- | --- | --- |
| [FR-ITJ-001](features/features.yml) | Jekyll site generation | shipped | route `/` | §1, §3 |
| [FR-ITJ-002](features/features.yml) | Algolia Search indexing | shipped | route `/search/` | §3 |
| [FR-ITJ-003](features/features.yml) | Auto features index generation | shipped | route `/about/features/` | §3 |
| [FR-ITJ-004](features/features.yml) | Quest collection | shipped | route `/quests/` · [`pages/_quests`](pages/_quests) | §1, §3 |
| [FR-ITJ-005](features/features.yml) | Blog posts | deprecated | route `/posts/` | §3 |
| [FR-ITJ-006](features/features.yml) | Documentation section | deprecated | [`docs/`](docs) | §3 |
| [FR-ITJ-007](features/features.yml) | Jupyter notebooks | deprecated | route `/notebooks/` | §3 |
| [FR-ITJ-008](features/features.yml) | Interactive terminal interface | shipped | [`journey.sh`](journey.sh) | §3 |
| [FR-ITJ-009](features/features.yml) | Docker development and quest validation | shipped | [`docker-compose.yml`](docker-compose.yml) | §3 |
| [FR-ITJ-010](features/features.yml) | Quest validation workflow | shipped | [`.github/workflows/quest-validation.yml`](.github/workflows/quest-validation.yml) | §3 |
| [FR-ITJ-011](features/features.yml) | Front matter validation | shipped | [`.github/workflows/frontmatter-validation.yml`](.github/workflows/frontmatter-validation.yml) | §3 |
| [FR-ITJ-012](features/features.yml) | Link health check | shipped | [`scripts/validation/link-checker.py`](scripts/validation/link-checker.py) | §3 |
| [FR-ITJ-013](features/features.yml) | PRD synchronization (prd-machine) | partial | [`scripts/prd-machine`](scripts/prd-machine) | §3 |
| [FR-ITJ-014](features/features.yml) | Quest Atom feed | shipped | route `/quests/feed.xml` · [`_includes/feed/quests-atom.xml`](_includes/feed/quests-atom.xml) | §3 |
| [FR-ITJ-015](features/features.yml) | Quest page feedback | shipped | route `/quests/` · [`_config.yml`](_config.yml) | §3 |
| [FR-ITJ-016](features/features.yml) | Quest editorial charter | planned | [`docs/amendments/proposed/editorial-charter.md`](docs/amendments/proposed/editorial-charter.md) | §4, §9 |
| [FR-ITJ-017](features/features.yml) | Editorial charter CI checks | planned | [`docs/amendments/proposed/editorial-charter.md`](docs/amendments/proposed/editorial-charter.md) | §4, §9 |
| [FR-ITJ-018](features/features.yml) | Missions in constitution §1 | planned | [`docs/constitution.md`](docs/constitution.md) | §1.1 |
| [FR-ITJ-019](features/features.yml) | Bashcrawl learning resources on quests | shipped | [`_includes/bashcrawl-resources.html`](_includes/bashcrawl-resources.html) · [`_data/README.md`](_data/README.md) | §1.1, §3 |

**Requirement → feature trace**

| Requirement | Features |
| --- | --- |
| §1 | FR-ITJ-001, FR-ITJ-004 |
| §3 | FR-ITJ-001, FR-ITJ-002, FR-ITJ-003, FR-ITJ-004, FR-ITJ-005, FR-ITJ-006, FR-ITJ-007, FR-ITJ-008, FR-ITJ-009, FR-ITJ-010, FR-ITJ-011, FR-ITJ-012, FR-ITJ-013, FR-ITJ-014, FR-ITJ-015, FR-ITJ-019 |
| §4 | FR-ITJ-016, FR-ITJ-017 |
| §9 | FR-ITJ-016, FR-ITJ-017 |
| §1.1 | FR-ITJ-018, FR-ITJ-019 |
<!-- features:end -->

## 6. OOS (Out Of Scope)

IT-Journey explicitly does NOT:

- ❌ Provide paid certifications or credentials
- ❌ Offer live instructor-led training
- ❌ Host user-generated content without review
- ❌ Store personal user data or accounts
- ❌ Provide enterprise or commercial support
- ❌ Replace formal education programs
- ❌ Guarantee job placement or outcomes

### Focus Areas

The platform focuses on:
- ✅ Self-paced, asynchronous learning
- ✅ Open-source community contributions
- ✅ Practical, portfolio-building projects
- ✅ Free, accessible educational content

## 7. ROAD (Roadmap)

| Milestone | Objective | Target | Status |
|-----------|-----------|--------|--------|
| **Foundation** | Jekyll site + GitHub Pages deployment | 2024 Q1 | ✅ Complete |
| **Content** | Initial quest collection + tutorials | 2024 Q2 | ✅ Complete |
| **Guardian 2.0** | Advanced link monitoring + AI analysis | 2025 Q1 | ✅ Complete |
| **PRD Machine** | Automated requirements documentation | 2025 Q4 | 🔄 In Progress |
| **Interactive** | Enhanced terminal interface + CLI tools | 2025 Q4 | 🔄 In Progress |
| **Community** | Contributor growth + content expansion | 2026 Q1 | 📋 Planned |
| **Certification** | Skill tracking + progress metrics | 2026 Q2 | 📋 Planned |
| **AI Tutor** | Personalized learning recommendations | 2026 Q4 | 🔮 Vision |
| **JEV** | AI agent logic engine: reasons over concepts, quests + docs, validates quest logic, drives consistency harnesses | 2027 Q1 | 📋 Planned |

### Upcoming Features

- [ ] Enhanced quest progression tracking
- [ ] Community discussion integration
- [ ] Skill assessment and badging
- [ ] Mobile-optimized experience
- [ ] AI-powered content recommendations
- [ ] Integration with external learning platforms

## 8. RISK (Top Risks)

| Risk | Impact | Likelihood | Mitigation |
|------|--------|------------|------------|
| Content staleness | 🟡 Medium | Medium | Automated freshness monitoring |
| Contributor burnout | 🟡 Medium | Medium | Community growth + shared ownership |
| Technology obsolescence | 🟡 Medium | Low | Regular stack reviews + updates |
| Broken links/content | 🔴 High | Medium | Guardian 2.0 automated checking |
| SEO/discoverability issues | 🟡 Medium | Medium | Jekyll SEO plugin + sitemap |
| Accessibility gaps | 🔴 High | Medium | Regular audits + WCAG compliance |

### Risk Monitoring

The platform monitors health through:

- **Guardian 2.0**: Daily link health checks with AI-powered analysis
- **PRD Machine**: Automated requirements freshness tracking
- **GitHub Actions**: Build validation and content checks
- **Community feedback**: Issue tracking and discussion monitoring

## 9. DONE (Definition of Done)

### Success Criteria

- [ ] Learners complete quests with demonstrable skill improvements
- [ ] Contributors can easily add content following clear guidelines
- [ ] Site remains accessible and fast across all platforms
- [ ] Content stays current with regular community contributions
- [ ] Quality assurance catches issues before they impact learners

### Validation Metrics

| Metric | Target | Current | Status |
|--------|--------|---------|--------|
| Quest Completion Rate | >70% | TBD | 📋 Tracking planned |
| Content Freshness | <30 days | Active | ✅ |
| Build Success Rate | 100% | 100% | ✅ |
| Link Health | >95% | Monitored | ✅ |
| Community Growth | +10%/quarter | Growing | 🔄 |

---

**When these criteria are met, IT-Journey fulfills its mission:**

> *Democratizing IT education through open-source learning,*
> *gamified experiences, and community-driven content.*

**Keep learning. Keep building. Keep sharing.** 🚀

