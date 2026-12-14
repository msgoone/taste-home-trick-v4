import os

LINE = (
    "Mom's golden fried rice, sizzling and crackling in the wok: "
    "spread yesterday's rice thin, leave it 3 silent minutes for the crust, "
    "then toss once—she called the crispy bits the cook's tax."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
