import os

LINE = (
    "Resolution: phone down by 10 p.m. At 10:04 on Jan 1 my screen-time report "
    "said, '4 minutes down, 3 hours 56 to go' — read in bed, at full brightness."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
