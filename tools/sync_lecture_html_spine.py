#!/usr/bin/env python3
"""
Sync web/courses/<COURSE>/lecture-NN.html with curriculum/courses/<COURSE>/lectures.md
by inserting/updating <section class="lecture-spine"> (Builds on + teachable lines).

Usage:
  python3 tools/sync_lecture_html_spine.py CSE-090
  python3 tools/sync_lecture_html_spine.py CSE-320
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _escape_plain_with_italic(segment: str) -> str:
    """Escape HTML; wrap *single-asterisk* spans in <em> (not **bold**)."""
    out: list[str] = []
    last = 0
    for m in re.finditer(r"(?<!\*)\*([^*]+)\*(?!\*)", segment):
        out.append(html.escape(segment[last : m.start()]))
        out.append("<em>" + html.escape(m.group(1)) + "</em>")
        last = m.end()
    out.append(html.escape(segment[last:]))
    return "".join(out)


def inline_md_fragment(s: str) -> str:
    """Convert **bold**, `code`, and *italics* in curriculum strings to HTML."""
    if not s:
        return ""
    # **`opcode`** must become HTML *before* escaping — use placeholders for the split pass.
    ph: dict[str, str] = {}

    def _boldcode_sub(m: re.Match[str]) -> str:
        # Avoid NUL bytes — some editors/tools strip them and break dict lookup after round-trip.
        k = f"{{{{BC_HTML_{len(ph)}}}}}"
        ph[k] = "<strong><code>" + html.escape(m.group(1)) + "</code></strong>"
        return k

    s = re.sub(r"\*\*`([^`]+)`\*\*", _boldcode_sub, s)
    parts = re.split(r"(\*\*.+?\*\*|`[^`]+`)", s)
    out: list[str] = []
    for p in parts:
        if not p:
            continue
        if p in ph:
            out.append(ph[p])
        elif p.startswith("**") and p.endswith("**") and len(p) >= 4:
            out.append("<strong>" + html.escape(p[2:-2]) + "</strong>")
        elif p.startswith("`") and p.endswith("`") and len(p) >= 2:
            out.append("<code>" + html.escape(p[1:-1]) + "</code>")
        else:
            out.append(_escape_plain_with_italic(p))
    result = "".join(out)
    for k, v in ph.items():
        result = result.replace(k, v)
    return result


def parse_lectures(md_text: str) -> dict[int, tuple[str, str, list[str]]]:
    """
    Returns lecture_num -> (title, builds_on_plain, teachable_lines_plain).
    Plain strings still contain ** and ` markers for inline_md_fragment.
    """
    # Normalize newlines
    md_text = md_text.replace("\r\n", "\n")
    header_re = re.compile(r"^### Lecture (\d+) — (.+)$", re.MULTILINE)
    matches = list(header_re.finditer(md_text))
    result: dict[int, tuple[str, str, list[str]]] = {}
    for idx, m in enumerate(matches):
        num = int(m.group(1))
        title = m.group(2).strip()
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(md_text)
        body = md_text[start:end]

        builds = ""
        mb = re.search(
            r"\*\*Builds on:\*\*\s*(.+?)(?=\n\n\*\*Teachable lines)",
            body,
            re.DOTALL,
        )
        if mb:
            builds = " ".join(mb.group(1).split())

        lines: list[str] = []
        mt = re.search(
            r"\*\*Teachable lines \(\d+\):\*\*\s*\n((?:^\d+\..+$\n?)+)",
            body,
            re.MULTILINE,
        )
        if mt:
            block = mt.group(1).strip()
            for line in block.split("\n"):
                line = line.strip()
                if not line:
                    continue
                mline = re.match(r"^\d+\.\s*(.+)$", line)
                if mline:
                    lines.append(mline.group(1).strip())

        result[num] = (title, builds, lines)

    return result


SPINE_OPEN = '<section class="lecture-spine"'
SPINE_RE = re.compile(
    r"<section\s+class=\"lecture-spine\"[\s\S]*?</section>\s*\n?",
    re.MULTILINE,
)


def build_spine_html(course: str, num: int, title: str, builds: str, lines: list[str]) -> str:
    md_path = f"../../../curriculum/courses/{course}/lectures.md"
    builds_html = inline_md_fragment(builds)
    lis = "".join(f"          <li>{inline_md_fragment(line)}</li>\n" for line in lines)
    count = len(lines)
    return (
        f'      <section class="lecture-spine" aria-labelledby="lecture-spine-{num}">\n'
        f'        <h2 id="lecture-spine-{num}">Lecture spine</h2>\n'
        f'        <p class="lecture-spine-source">\n'
        f'          Mirrors the expanded outline in\n'
        f'          <a href="{html.escape(md_path)}"><code>{html.escape(course)}/lectures.md</code></a>\n'
        f'          (<strong>Lecture {num}</strong> — {html.escape(title)}).\n'
        f"        </p>\n"
        f'        <p class="lecture-builds-on">\n'
        f'          <strong>Builds on:</strong> {builds_html}\n'
        f"        </p>\n"
        f'        <h3 class="teachable-lines-heading">Teachable lines ({count})</h3>\n'
        f'        <ol class="teachable-lines">\n'
        f"{lis}"
        f"        </ol>\n"
        f"      </section>\n\n"
    )


def sync_course(course: str) -> None:
    md_file = ROOT / "curriculum" / "courses" / course / "lectures.md"
    if not md_file.is_file():
        raise SystemExit(f"Missing {md_file}")

    parsed = parse_lectures(md_file.read_text(encoding="utf-8"))
    web_dir = ROOT / "web" / "courses" / course

    for num in range(1, 11):
        html_file = web_dir / f"lecture-{num:02d}.html"
        if not html_file.is_file():
            print(f"Skip missing {html_file}")
            continue
        if num not in parsed:
            print(f"Warning: no Lecture {num} in {md_file}")
            continue
        title, builds, lines = parsed[num]
        spine = build_spine_html(course, num, title, builds, lines)
        raw = html_file.read_text(encoding="utf-8")

        if SPINE_RE.search(raw):
            new_raw = SPINE_RE.sub(spine, raw, count=1)
        elif "      <p class=\"lead-in\">" in raw:
            new_raw = raw.replace(
                "      <p class=\"lead-in\">", spine + "      <p class=\"lead-in\">", 1
            )
        else:
            raise SystemExit(f"Cannot anchor insert in {html_file}")

        # Normalize indentation drift from older sync runs / merges
        new_raw = new_raw.replace(
            "\n<p class=\"lead-in\">", "\n      <p class=\"lead-in\">"
        )
        new_raw = new_raw.replace(
            "\n            <section class=\"lecture-spine\"",
            "\n      <section class=\"lecture-spine\"",
        )

        html_file.write_text(new_raw, encoding="utf-8")
        print(f"Updated {html_file.relative_to(ROOT)}")


def main() -> None:
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sync_course(sys.argv[1])


if __name__ == "__main__":
    main()
