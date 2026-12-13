import os

LINE = (
    "★☆☆☆☆ Fourteen respawns into the same boss slam, zero pattern learned, "
    "then he rage-quit and left me face-down in unlooted gold."
)


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
