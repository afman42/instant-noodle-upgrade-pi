import os

TEXT = "Toast the seasoning in brown butter until it smells of roasted garlic and caramel, then toss the noodles through it for a glossy, deeply savoury, restaurant-grade sauce."


def main():
    assert 1 <= len(TEXT) <= 180
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as file:
        file.write(TEXT)


if __name__ == "__main__":
    main()
