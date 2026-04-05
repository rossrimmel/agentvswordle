#!/usr/bin/env python3

from __future__ import annotations

import argparse
import gzip
import re
import xml.etree.ElementTree as ET
from pathlib import Path


LEMMA_PATTERN = re.compile(r"^[a-z]+$")


def iter_written_forms(xml_gz_path: Path):
    with gzip.open(xml_gz_path, "rb") as source:
        for _, element in ET.iterparse(source, events=("end",)):
            if element.tag != "Lemma":
                continue

            written_form = element.attrib.get("writtenForm", "").strip()
            if written_form:
                yield written_form

            element.clear()


def extract_base_words(xml_gz_path: Path) -> list[str]:
    words = {
        written_form
        for written_form in iter_written_forms(xml_gz_path)
        if LEMMA_PATTERN.fullmatch(written_form)
    }
    return sorted(words)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract clean single-token lowercase lemma strings from Open English WordNet XML."
    )
    parser.add_argument("input", type=Path, help="Path to english-wordnet-*.xml.gz")
    parser.add_argument("output", type=Path, help="Path to write base_words.txt")
    args = parser.parse_args()

    words = extract_base_words(args.input)
    args.output.write_text("".join(f"{word}\n" for word in words), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
