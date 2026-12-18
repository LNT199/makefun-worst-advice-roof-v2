"""Print a one-line joke and save it for judging."""

LINE = "'Never pay full price.' I waited for the roof repair to go on sale. Three storms later, the rain lives here rent-free."


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
