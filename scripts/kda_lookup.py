# SPDX-License-Identifier: Apache-2.0
"""Resolve one KDA guide from a Markdown index without scanning the library."""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LINK = re.compile(r"\[[^]]+\]\(([\w./-]+\.md)\)")


def index_path(root, backend):
    if backend is None:
        return root / "docs" / "INDEX.md"
    if not SLUG.fullmatch(backend):
        raise ValueError("Invalid backend name")
    return root / "skills" / f"{backend}-optimization" / "references" / "INDEX.md"


def routes(index):
    """Parse the documented table format, leaving every linked file unopened."""
    result = {}
    for line in index.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        fields = [part.strip() for part in line.strip("|").split("|")]
        if fields[0] == "Topic" or fields[0].startswith("---"):
            continue
        if len(fields) != 3 or not SLUG.fullmatch(fields[0]) or not fields[1]:
            raise ValueError(f"Invalid index row in {index}: {line}")
        topic, symptom, link = fields
        match = LINK.fullmatch(link)
        if not match or topic in result:
            raise ValueError(f"Invalid link or duplicate topic: {topic}")
        relative = Path(match[1])
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError(f"Expected a local guide for {topic}")
        result[topic] = (symptom, relative)
    if not result:
        raise ValueError(f"No topics in {index}")
    return result


def lookup(root, backend=None, topic=None, read=False):
    index = index_path(root, backend)
    if not index.is_file():
        raise ValueError(f"No index at {index}. Check the branch or omit --backend.")
    entries = routes(index)
    if topic is None:
        if read:
            raise ValueError("--read requires a topic")
        return "\n".join(f"{key}\t{info[0]}" for key, info in entries.items())
    if topic not in entries:
        raise ValueError(f"Unknown topic {topic}. Available: {', '.join(entries)}")
    guide = (index.parent / entries[topic][1]).resolve()
    if not guide.is_relative_to(index.parent.resolve()) or not guide.is_file():
        raise ValueError(f"Missing or out-of-tree guide for {topic}")
    return guide.read_text(encoding="utf-8") if read else guide.relative_to(root).as_posix()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topic", nargs="?", help="omit to list symptoms")
    parser.add_argument("--backend", help="use one backend index instead of the common one")
    parser.add_argument("--read", action="store_true", help="print the selected guide")
    args = parser.parse_args()
    try:
        print(lookup(ROOT, args.backend, args.topic, args.read))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
