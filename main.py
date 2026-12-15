import os

# One Formula, Clean List, first draft after team review.
ENTRY = '=SORT(UNIQUE(TOCOL(A2:Z,1)))\nWhen: many messy columns -> one clean sorted list, blanks gone.\nExample: A2:B4 = b,_,a / b,c,_ -> a,b,c.\nChecklist: Sheets only; wrap IFERROR if empty; TOCOL 1=ignore blanks; ranges must not include the output cell.'


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
