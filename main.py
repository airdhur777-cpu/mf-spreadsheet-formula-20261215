import os

TEXT = """ONE-CELL GROUPED TOTAL - Google Sheets
Paste in D1:
=QUERY(A2:B1000,"SELECT A, SUM(B) WHERE A IS NOT NULL GROUP BY A ORDER BY SUM(B) DESC LABEL A 'Rep', SUM(B) 'Total'",0)
Example A:B -> result D:E
Rep|Amount -> Rep|Total
Ana|120 -> Ana|150
Ben|80 -> Ben|80
Ana|30 ->
When: monthly sales/expenses by person, category or status - no PivotTable to rebuild, filter or SUMIF per name; totals re-sort as data changes.
Error checklist:
- Wrong totals: B must be numbers, not "$120" text - select B, Format > Number > Number.
- Header counted/missing: data starts at row 2 and the final 0 means no header row in the range; keep both.
- New rows ignored: past row 1000, extend A2:B1000, both columns together.
- Split totals: "Ana", "ana " and "Anna" are different groups - standardise spelling, case and stray spaces.
- Blank rep vanishes (by design); blank amount adds 0 - fill or delete the source row. Excel has no QUERY: Sheets only.
- #REF!: keep D:E under/right of D1 empty so the result can spill."""


def write_entry():
    for directory in ("/output", "./output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(TEXT)
            return
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    assert 1 <= len(TEXT) <= 1000
    write_entry()


if __name__ == "__main__":
    main()
