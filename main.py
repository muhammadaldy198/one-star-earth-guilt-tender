import os

TEXT = (
    "The screen was rotated toward me offering 20, 25 or 30% extra for "
    "handing me a muffin, with no button for 'you handed me a muffin.' "
    "I paid 25 to end the eye contact; one star, guilt is legal tender."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 250
    assert TEXT.count(".") == 2
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
