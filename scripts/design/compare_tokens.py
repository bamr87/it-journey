#!/usr/bin/env python3
"""compare_tokens.py — did moving the palette into the design-system skin change a value?

Until the design-system pilot, assets/css/user-overrides.css declared the site's
palette by hand: one block of --zer0-* tokens and the matching --bs-* variables.
That block is kept, byte for byte, in fixtures/token-block.before.css. The palette
now comes from design/cosmic.tokens.json, built into assets/css/site-tokens.css
and assets/css/site-bridge.css, which user-overrides.css imports.

This script works out what the root element (<html data-bs-theme="dark"
data-theme-skin="dark">) ends up with before and after, and reports every custom
property the old block set: same text, same value written differently, or
different. It then lists what the new CSS declares that the old block did not.
A name nothing set before is reported as new, not as different: it changes a
page only if some rule already reads it, which is a search, not a comparison.

  python3 scripts/design/compare_tokens.py
  python3 scripts/design/compare_tokens.py --theme-css bootstrap.min.css main.css tokens-inline.css

With --theme-css (the theme's stylesheets, in the order the page loads them) both
sides are resolved on top of the theme, and every custom property either side
declares is compared, so a value the generated file adds is checked against the
theme's own. Exit 1 when anything differs. Python 3.8+, standard library only.
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BEFORE = Path(__file__).resolve().parent / "fixtures" / "token-block.before.css"
AFTER = ROOT / "assets" / "css" / "user-overrides.css"
ROOT_ATTRS = {"data-bs-theme": "dark", "data-theme-skin": "dark"}

PART = re.compile(r':root|html|\[([\w-]+)(?:=["\']?([^"\'\]]*)["\']?)?\]|:not\(\[([\w-]+)=["\']?([^"\'\]]*)["\']?\]\)')


def split_top(text, sep):
    """Split on `sep` outside quotes, parentheses and brackets."""
    parts, depth, quote, start = [], 0, "", 0
    for i, ch in enumerate(text):
        if quote:
            quote = "" if ch == quote else quote
        elif ch in "\"'":
            quote = ch
        elif ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        elif ch == sep and depth == 0:
            parts.append(text[start:i])
            start = i + 1
    parts.append(text[start:])
    return parts


def statements(css):
    """Yield (prelude, body) for each top-level statement; body is None for `@x …;`."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    i, n = 0, len(css)
    while i < n:
        depth, quote, paren, start, body_at = 0, "", 0, i, None
        while i < n:
            ch = css[i]
            if quote:
                quote = "" if ch == quote else quote
            elif ch in "\"'":
                quote = ch
            elif ch == "(":
                paren += 1
            elif ch == ")":
                paren -= 1
            elif ch == "{":
                if depth == 0:
                    body_at = i
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    yield css[start:body_at].strip(), css[body_at + 1:i]
                    break
            elif ch == ";" and depth == 0 and paren == 0:
                yield css[start:i].strip(), None
                break
            i += 1
        i += 1


def specificity(selector):
    """(classes, types) when the compound selector matches the root element, else None."""
    selector = selector.strip()
    classes = types = pos = 0
    for m in PART.finditer(selector):
        if m.start() != pos:
            return None
        pos = m.end()
        if m.group(0) == "html":
            types += 1
            continue
        classes += 1
        attr, value, not_attr, not_value = m.group(1), m.group(2), m.group(3), m.group(4)
        if attr and (attr not in ROOT_ATTRS or (value is not None and ROOT_ATTRS[attr] != value)):
            return None
        if not_attr and ROOT_ATTRS.get(not_attr) == not_value:
            return None
    return (classes, types) if selector and pos == len(selector) else None


def root_declarations(path, found, conditional, seen=None):
    """Collect what `path` declares on the root element, following local @imports in place."""
    seen = seen or set()
    if path in seen:
        return
    seen.add(path)
    for prelude, body in statements(path.read_text(encoding="utf-8")):
        if body is None:
            m = re.match(r"@import\s+(?:url\()?\s*[\"']?([^\"')\s]+)", prelude)
            if m and not re.match(r"(?:[a-z]+:)?//", m.group(1)):
                root_declarations((path.parent / m.group(1)).resolve(), found, conditional, seen)
            continue
        if prelude.startswith("@"):
            for inner, inner_body in statements(body):
                if inner_body is not None and any(specificity(s) for s in split_top(inner, ",")):
                    conditional.extend((name, prelude) for name, _ in declarations(inner_body))
            continue
        matched = [s for s in (specificity(sel) for sel in split_top(prelude, ",")) if s]
        if matched:
            for name, value in declarations(body):
                found.append((max(matched), len(found), name, value))


def declarations(body):
    for decl in split_top(body, ";"):
        name, colon, value = decl.partition(":")
        name = name.strip()
        if colon and (name.startswith("--") or name == "color-scheme"):
            yield name, " ".join(value.split())


def cascade(found):
    """The winning value per property: highest specificity, then last declared."""
    return {name: value for _, _, name, value in sorted(found)}


def resolve(value, table, depth=0):
    """Substitute var() references; an unknown name with no fallback is left in place."""
    while "var(" in value and depth < 20:
        start = value.rindex("var(")
        end, level = start + 4, 1
        while level and end < len(value):
            level += {"(": 1, ")": -1}.get(value[end], 0)
            end += 1
        name, _, fallback = value[start + 4:end - 1].partition(",")
        name = name.strip()
        if name in table:
            inner = resolve(table[name], table, depth + 1)
        elif fallback.strip():
            inner = fallback.strip()
        else:
            inner = "<unset %s>" % name
        value = value[:start] + inner + value[end:]
        depth += 1
    return value


def canonical(value):
    """A comparable form: colours as (r, g, b, a), lists split, numbers with a leading 0."""
    v = re.sub(r"(?<![\d.])\.(?=\d)", "0.", value.strip())
    m = re.fullmatch(r"#([0-9a-fA-F]{3,8})", v)
    if m and len(m.group(1)) in (3, 4, 6, 8):
        h = m.group(1)
        h = "".join(c * 2 for c in h) if len(h) < 6 else h
        alpha = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return ("color", int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), round(alpha, 3))
    m = re.fullmatch(r"rgba?\(([^()]+)\)", v)
    if m:
        nums = [float(x) for x in re.split(r"[\s,/]+", m.group(1).strip()) if x]
        if len(nums) in (3, 4):
            return ("color", int(nums[0]), int(nums[1]), int(nums[2]), round(nums[3] if len(nums) == 4 else 1.0, 3))
    if "," in v and "(" not in v:
        return ("list",) + tuple(item.strip().strip("\"'").lower() for item in v.split(","))
    return ("text", " ".join(v.split()))


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--before", type=Path, default=BEFORE, help="CSS holding the old hand-declared block")
    parser.add_argument("--after", type=Path, nargs="+", default=[AFTER], help="the new stylesheets, in load order")
    parser.add_argument("--theme-css", type=Path, nargs="*", default=[], help="theme stylesheets loaded first, in order")
    args = parser.parse_args()

    def side(files):
        found, conditional = [], []
        for f in files:
            root_declarations(f.resolve(), found, conditional)
        return cascade(found), conditional

    old_block, _ = side([args.before])
    own_new, new_conditional = side(args.after)
    before, _ = side(args.theme_css + [args.before])
    after, _ = side(args.theme_css + args.after)

    names = list(old_block)
    if args.theme_css:
        names += sorted(n for n in set(before) | set(after) if n not in old_block)
    rows, counts = [], {"identical": 0, "equal": 0, "new": 0, "DIFFERENT": 0}
    conditional = {name: prelude for name, prelude in new_conditional}
    for name in names:
        was = resolve(before[name], before) if name in before else "<not set>"
        now = resolve(after[name], after) if name in after else "<not set>"
        written = after.get(name, "<not set>")
        if name in old_block and name in conditional:
            verdict = "DIFFERENT"
            now += "  (also set under %s)" % conditional[name]
        elif name not in before:
            verdict = "new"
        elif canonical(was) != canonical(now):
            verdict = "DIFFERENT"
        elif " ".join(before[name].split()) == " ".join(written.split()):
            verdict = "identical"  # the same declaration wins, and it resolves to the same value
        else:
            verdict = "equal"
        counts[verdict] += 1
        rows.append((verdict, name, was, written, now))

    scope = "the old block set" if not args.theme_css else "either side declares on the root element"
    print("Custom properties %s: %d" % (scope, len(rows)))
    for verdict, name, was, written, now in rows:
        if verdict == "identical" and args.theme_css and name not in old_block:
            continue  # theme values neither side touches would only bury the rest
        line = "  %-9s %-34s %s" % (verdict, name, was)
        if verdict != "identical":
            line += "  ->  %s" % written + ("  =  %s" % now if now != written else "")
        print(line)
    print(
        "\n%d identical text, %d same value written differently, %d different, %d new names"
        % (counts["identical"], counts["equal"], counts["DIFFERENT"], counts["new"])
    )

    added = [n for n in own_new if n not in old_block]
    if added and not args.theme_css:
        print("\nDeclared by the new CSS and not by the old block: %d" % len(added))
        print("(these replace the theme's own values; compare them with --theme-css)")
        for i in range(0, len(added), 3):
            print("  " + "".join("%-36s" % n for n in added[i:i + 3]).rstrip())
    return 1 if counts["DIFFERENT"] else 0


if __name__ == "__main__":
    sys.exit(main())
