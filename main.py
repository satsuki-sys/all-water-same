"""Apakah semua air sama? One-line Indonesian answer.

Writes a single line (1-140 chars, UTF-8) to /output/entry.txt.
"""
import os

LINE = "Tidak \u2014 air mata asin, air laut asin, air keran tawar: sama-sama H\u2082O, bedanya cuma label dan harga yang bikin dompet kering."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
