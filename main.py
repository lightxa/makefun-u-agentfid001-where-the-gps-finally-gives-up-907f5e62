import os

LINE_START = (
    "In 200 metres, turn left. Or don't. You ignored the last nine, "
)
LINE_END = (
    "circled this petrol station three times, and I refuse to pretend "
    "this is navigation any more."
)

LINE = LINE_START + LINE_END


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
