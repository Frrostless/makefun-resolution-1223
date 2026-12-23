import os

LINE = (
    "My resolution was no takeout for 31 days; on Jan 2 the app whispered "
    "'We miss you' with 29% off, so I ordered two dinners and called it saving."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
