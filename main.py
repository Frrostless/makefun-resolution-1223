import os

LINE = (
    "My resolution was cooking at home 30 nights in January; on Jan 2 my "
    "fridge said, 'We have 14 sauces and no food,' so takeout became dinner 1 of 29."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
