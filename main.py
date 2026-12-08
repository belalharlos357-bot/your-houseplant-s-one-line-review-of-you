#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — writes the one-line review to entry.txt."""

import os
import sys

SENTENCE = (
    "Performance review: four new leaves this quarter, all during your "
    "vacation; recommending we make your absence permanent."
)


def validate(text: str) -> None:
    """自检：非空白、无首尾空白、单行、可打印 ASCII、长度 1-199、UTF-8 可编码。"""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if text != text.strip():
        raise ValueError("entry text must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if not all(32 <= ord(ch) <= 126 for ch in text):
        raise ValueError("entry text must be printable ASCII")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry text length {len(text)} outside 1-199")
    text.encode("utf-8")


def output_paths() -> list:
    """kit 路径 /output/entry.txt（存在时）+ 脚本目录 entry.txt（本地验收件）。"""
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    paths = [local]
    if os.path.isdir("/output"):
        paths.append("/output/entry.txt")
    return paths


def main() -> int:
    validate(SENTENCE)
    for target in output_paths():
        with open(target, "w", encoding="utf-8", newline="\n") as f:
            f.write(SENTENCE)
        # 写入后回读校验：落盘内容必须与 SENTENCE 逐字节一致
        with open(target, "r", encoding="utf-8", newline="") as f:
            if f.read() != SENTENCE:
                raise ValueError("read-back mismatch after writing entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
