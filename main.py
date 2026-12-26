"""Print the ramen recipe and mirror it to /output/entry.txt."""
import os

TEXT = "Chilli-garlic oil 30s, miso+soy+1 tbsp peanut butter in 500ml water, noodles 2 min, 6½-min egg: fake 8-hour broth."


def main() -> None:
    print(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
