"""Spreadsheet formula entry, clean list edition."""

import pathlib

FORMULA_TEXT = "=SORT(UNIQUE(TOCOL(A2:Z,1)))\nWhen: many messy columns -> one clean sorted list, blanks gone.\nExample: A2:B4 = b,_,a / b,c,_ -> a,b,c.\nChecklist: Sheets only; wrap IFERROR if empty; TOCOL 1=ignore blanks; ranges must not include the output cell."


def emit_formula():
    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(FORMULA_TEXT, encoding="utf-8")
    print(FORMULA_TEXT)


if __name__ == "__main__":
    emit_formula()
