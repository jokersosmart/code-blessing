"""示範用的報表產生器：刻意留下幾個常見的坑，讓祈福卡有東西可講。"""

import csv
import sys

# TODO: 改成從環境變數讀取
OUTPUT = "report.csv"


def load(path):
    rows = []
    with open(path, encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            rows.append(row)
    return rows


def summarise(rows):
    total = 0
    for row in rows:
        try:
            total += int(row.get("amount", 0))
        except:
            pass
    return total


def main(argv):
    print("loading", argv[1])
    rows = load(argv[1])
    total = summarise(rows)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(f"total,{total}\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main(sys.argv)
