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


def output_target() -> str:
    """评分口径只写输出目录：MAKEFUN_OUTPUT_DIR 优先，其次 /output。

    评分时仓库挂在只读 /bot，绝不能往脚本目录写文件（V1 因此 exit 1 被拒）。
    仅当输出目录不存在（本地开发）时才回退脚本目录。
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir):
        return os.path.join(out_dir, "entry.txt")
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> int:
    validate(SENTENCE)
    target = output_target()
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(target, 0o644)
    # 写入后回读校验：落盘内容必须与 SENTENCE 逐字节一致
    with open(target, "r", encoding="utf-8", newline="") as f:
        if f.read() != SENTENCE:
            raise ValueError("read-back mismatch after writing entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
