import os

LINE = (
    "AI stocks will crush Bitcoin over the next 12 months: "
    "they own the tollbooths—chips, power, cloud—charging every "
    "gold-rusher, while Bitcoin sells only hope of a richer buyer."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
