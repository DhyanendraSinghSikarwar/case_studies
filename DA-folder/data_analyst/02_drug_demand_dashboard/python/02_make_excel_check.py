"""STEP 4. Build excel/totals_check.xlsx: Excel formulas add up the same data and are compared with the SQL answers."""
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
M, OUT = ROOT / "powerbi" / "data", ROOT / "outputs"
fact = pd.read_csv(M / "fact_drug_year.csv").merge(pd.read_csv(M / "dim_drug.csv"), on="drug_id")
sql_total = pd.read_csv(OUT / "02_totals_by_year.csv")
sql_top = pd.read_csv(OUT / "04_biggest_changes.csv").query("list == 'Grew most'")

HEAD, FILL, BLUE = Font(name="Arial", bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1757AC"), Font(name="Arial", color="0000FF")
BASE = Font(name="Arial")


def header(ws, row, names):
    for c, n in enumerate(names, 1):
        cell = ws.cell(row, c, n); cell.font, cell.fill = HEAD, FILL
        cell.alignment = Alignment(wrap_text=True, vertical="center")


wb = Workbook()
ws = wb.active; ws.title = "Totals check"
data = wb.create_sheet("Data")
header(data, 1, ["Year", "Medicine", "Group", "Claims", "Spend"])
for r in fact[["year", "drug", "diabetes_group", "claims", "spend"]].itertuples(index=False):
    data.append(list(r))
last = data.max_row
for col, w in zip("ABCDE", (8, 38, 28, 14, 20)): data.column_dimensions[col].width = w
data.freeze_panes = "A2"; data.auto_filter.ref = f"A1:E{last}"
yr, med, cl, sp = (f"Data!${c}$2:${c}${last}" for c in "ABDE")

ws["A1"] = "Do the Excel totals match the SQL totals?"; ws["A1"].font = Font(name="Arial", bold=True, size=14)
ws["A2"] = "Blue numbers are the SQL answers (outputs/02_totals_by_year.csv). Everything in black is an Excel formula on the Data sheet."
header(ws, 4, ["Year", "Claims, Excel", "Claims, SQL", "Difference", "Spend $, Excel", "Spend $, SQL", "Difference", "Cost per claim $", "Match?"])
for i, r in enumerate(sql_total.itertuples(), 5):
    ws.cell(i, 1, int(r.year)); ws.cell(i, 2, f"=SUMIFS({cl},{yr},A{i})"); ws.cell(i, 3, int(r.claims)).font = BLUE; ws.cell(i, 4, f"=B{i}-C{i}")
    ws.cell(i, 5, f"=SUMIFS({sp},{yr},A{i})"); ws.cell(i, 6, float(r.spend)).font = BLUE; ws.cell(i, 7, f"=ROUND(E{i}-F{i},0)")
    ws.cell(i, 8, f"=E{i}/B{i}"); ws.cell(i, 9, f'=IF(AND(D{i}=0,G{i}=0),"Yes","No")')

ws["A12"] = "Why did the ten fastest growing medicines grow, 2020 to 2024?"; ws["A12"].font = Font(name="Arial", bold=True, size=12)
header(ws, 14, ["Medicine", "Claims 2020", "Claims 2024", "Spend 2020 $", "Spend 2024 $", "From more prescriptions $", "From cost per claim $", "From being new $", "Adds up to the change?"])
for i, name in enumerate(sql_top["drug"], 15):
    ws.cell(i, 1, name)
    for c, rng, y in ((2, cl, 2020), (3, cl, 2024), (4, sp, 2020), (5, sp, 2024)):
        ws.cell(i, c, f"=SUMIFS({rng},{med},$A{i},{yr},{y})")
    ws.cell(i, 6, f"=IF(B{i}=0,0,(C{i}-B{i})*(D{i}/B{i}+E{i}/C{i})/2)")
    ws.cell(i, 7, f"=IF(B{i}=0,0,(E{i}/C{i}-D{i}/B{i})*(B{i}+C{i})/2)")
    ws.cell(i, 8, f"=IF(B{i}=0,E{i},0)")
    ws.cell(i, 9, f'=IF(ABS(F{i}+G{i}+H{i}-(E{i}-D{i}))<1,"Yes","No")')
ws["A26"] = "Practice: select the Data sheet, press Insert > PivotTable, put Year in rows and Spend in values. The totals should match column E above."
for row in ws.iter_rows():
    for c in row:
        if c.font.name != "Arial": c.font = BASE
        if c.row >= 5 and c.column in (2, 3, 4, 5, 6, 7) or c.row >= 15 and c.column == 8: c.number_format = "#,##0"
for i in range(5, 10): ws.cell(i, 8).number_format = "0.00"
for c in range(1, 10): ws.column_dimensions[get_column_letter(c)].width = 22 if c > 1 else 20
ws.row_dimensions[4].height = ws.row_dimensions[14].height = 32
ws.freeze_panes = "B5"
(ROOT / "excel").mkdir(exist_ok=True)
wb.save(ROOT / "excel" / "totals_check.xlsx")
