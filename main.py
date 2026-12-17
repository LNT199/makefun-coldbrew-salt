import os

RECIPE = (
    "100g coffee coarse as sea salt; 800g cold water (1:8); 0.5g salt; "
    "stir 10s; steep 16h at room temp; filter twice; "
    "never squeeze grounds: bitter fines; dilute 1:1 with water/ice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)
    print(f"{len(RECIPE)} characters")


if __name__ == "__main__":
    main()
