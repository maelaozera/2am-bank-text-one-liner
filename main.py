import os

PARTS = [
    "Hi, it's your checking account. You just paid $43.17 to have one ",
    "burrito delivered 0.4 miles at 2 a.m. I have $6.02 left and a new ",
    "respect for your commitment to avoiding pants.",
]

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write("".join(PARTS))


if __name__ == "__main__":
    main()
