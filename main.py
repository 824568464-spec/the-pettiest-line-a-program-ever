ENTRY = (
    "My password manager forgot the one password it existed to remember, "
    "then offered to save the wrong one instead."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space.


def main():
    if not (1 <= len(ENTRY) <= 140) or not ENTRY.strip():
        raise SystemExit("entry fails the 1-140 character gate")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
