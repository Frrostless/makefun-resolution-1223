import os

LINE = (
    "I resolved to save $20 a week, $1,040 a year; on Jan 3 my bank texted: "
    "'Coffee $6, pastry $5, tip $9 — congratulations, week 1 is fully spent.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
