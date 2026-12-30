"""STEP 3. Build the Excel report. Every number on the Report sheet is a live formula on the data sheets."""
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.formatting.rule import DataBarRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
cm = pd.read_csv(OUT / "02_circle_month.csv", parse_dates=["month"])
sec = pd.read_csv(OUT / "02_section_12_months.csv")
checks = pd.read_csv(OUT / "01_file_checks.csv")
months, circles = sorted(cm["month"].unique()), sorted(cm["circle"].unique())

F = lambda **k: Font(name="Arial", **{"size": 10, **k})
HEAD, YELLOW, SOFT = PatternFill("solid", fgColor="1757AC"), PatternFill("solid", fgColor="FFF6C7"), PatternFill("solid", fgColor="F1F5FA")
LINE = Border(bottom=Side(style="thin", color="E3E3E3"))
BLUE = "257DE0"


def head(ws, row, col, names):
    for i, n in enumerate(names):
        c = ws.cell(row, col + i, n); c.font, c.fill = F(bold=True, color="FFFFFF"), HEAD
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 0 or n in ("Circle", "Section", "Division") else "right")


def put(ws, ref, value, fmt=None, **font):
    ws[ref] = value; ws[ref].font = F(**font)
    if fmt: ws[ref].number_format = fmt
    return ws[ref]


wb = Workbook()
R = wb.active; R.title = "Report"
T, C, S, L, Q, N = (wb.create_sheet(n) for n in ("Trend", "Circle month", "Sections", "Lists", "File checks", "Notes"))

# ---------------- data sheets ----------------
head(C, 1, 1, ["Month", "Circle", "Connections", "Unbilled", "Units"])
for r in cm.itertuples(index=False): C.append([r.month.to_pydatetime(), r.circle, r.connections, int(r.unbilled), r.units])
cl = C.max_row
for row in C.iter_rows(min_row=2):
    row[0].number_format = "mmm yyyy"
    for c in row[2:]: c.number_format = "#,##0"
cM, cC, cK, cU = (f"'Circle month'!${x}$2:${x}${cl}" for x in "ABCD")

head(L, 1, 1, ["Circle", "Month"])
for i, c in enumerate(["ALL"] + circles, 2): L.cell(i, 1, c)
for i, m in enumerate(reversed(months), 2): L.cell(i, 2, pd.Timestamp(m).to_pydatetime()).number_format = "mmm yyyy"

head(S, 1, 1, ["Circle", "Division", "Section", "Connections, last 12 months", "Unbilled, last 12 months", "Connections, 12 months before",
               "Unbilled, 12 months before", "Unbilled %", "Unbilled % before", "Change in points", "Sort helper"])
for i, r in enumerate(sec.itertuples(index=False), 2):
    for j, v in enumerate([r.circle, r.division, r.section, r.connections_last12, r.unbilled_last12, r.connections_before12, r.unbilled_before12], 1):
        S.cell(i, j, None if pd.isna(v) else v)
    S.cell(i, 8, f"=E{i}/D{i}"); S.cell(i, 9, f'=IF(F{i}>0,G{i}/F{i},"")'); S.cell(i, 10, f'=IF(I{i}="","",ROUND((H{i}-I{i})*100,1))')
    # The tiny ROW part keeps two equal sections apart, so that MATCH never returns the same one twice.
    S.cell(i, 11, f'=IF(OR(Report!$C$4="ALL",A{i}=Report!$C$4),E{i}+ROW()/1000000,0)')
    for j in (4, 5, 6, 7): S.cell(i, j).number_format = "#,##0"
    for j in (8, 9): S.cell(i, j).number_format = "0.0%"
    S.cell(i, 10).number_format = "+0.0;-0.0;0.0"
sl = S.max_row

# ---------------- report ----------------
put(R, "B1", "How many homes were not billed, where, and is it improving?", size=16, bold=True)
put(R, "B2", "TGSPDCL domestic connections (Hyderabad and southern Telangana), Jun 2021 to Nov 2026. Unbilled = total connections minus billed connections.", color="666666")
put(R, "B4", "Circle", bold=True); put(R, "C4", "ALL", color="0000FF", bold=True).fill = YELLOW
put(R, "B5", "Month", bold=True); put(R, "C5", pd.Timestamp(months[-1]).to_pydatetime(), "mmm yyyy", color="0000FF", bold=True).fill = YELLOW
put(R, "D4", "Pick from the lists in the yellow cells. Circle changes the cards, the trend and the ten sections. Month changes the cards.", color="666666")
R["C5"].alignment = Alignment(horizontal="left")
for ref, rng in (("C4", f"Lists!$A$2:$A${len(circles)+2}"), ("C5", f"Lists!$B$2:$B${len(months)+1}")):
    dv = DataValidation(type="list", formula1=rng, allow_blank=False); R.add_data_validation(dv); dv.add(ref)

pick = 'IF($C$4="ALL","*",$C$4)'
kpis = [("B", "Connections", f"=SUMIFS({cK},{cM},$C$5,{cC},{pick})", "#,##0"), ("C", "Unbilled", f"=SUMIFS({cU},{cM},$C$5,{cC},{pick})", "#,##0"),
        ("D", "Unbilled %", "=IF(B8=0,0,C8/B8)", "0.00%"),
        ("E", "A year earlier", f'=IF(SUMIFS({cK},{cM},EDATE($C$5,-12),{cC},{pick})=0,"no data",SUMIFS({cU},{cM},EDATE($C$5,-12),{cC},{pick})/SUMIFS({cK},{cM},EDATE($C$5,-12),{cC},{pick}))', "0.00%"),
        ("F", "Change, points", '=IF(E8="no data","no data",(D8-E8)*100)', "+0.00;-0.00;0.00")]
for col, name, f, fmt in kpis:
    put(R, f"{col}7", name, color="666666").fill = SOFT; put(R, f"{col}8", f, fmt, size=16, bold=True).fill = SOFT
    for r in (7, 8): R[f"{col}{r}"].alignment = Alignment(horizontal="left", vertical="center")
R.row_dimensions[8].height = 28

put(R, "B28", "Ten sections with the most unbilled homes (average month, last 12 months)", size=12, bold=True)
head(R, 29, 2, ["Section", "Circle", "Connections", "Unbilled", "Unbilled %", "Change in points"])
for k in range(1, 11):
    r = 29 + k
    m = f"MATCH(LARGE(Sections!$K$2:$K${sl},{k}),Sections!$K$2:$K${sl},0)"
    ok = f"LARGE(Sections!$K$2:$K${sl},{k})>0"
    for col, src, fmt in (("B", "C", None), ("C", "A", None), ("D", "D", "#,##0"), ("E", "E", "#,##0"), ("F", "H", "0.0%"), ("G", "J", "+0.0;-0.0;0.0")):
        put(R, f"{col}{r}", f'=IF({ok},INDEX(Sections!${src}$2:${src}${sl},{m}),"")', fmt).border = LINE

put(R, "I28", "All circles (average month, last 12 months)", size=12, bold=True)
head(R, 29, 9, ["Circle", "Unbilled", "Unbilled %", "Change in points"])
last12 = cm[cm["month"] > cm["month"].max() - pd.DateOffset(months=12)].groupby("circle")[["connections", "unbilled"]].sum()
order = (last12["unbilled"] / last12["connections"]).sort_values(ascending=False).index
top = f"MAX({cM})"
for i, name in enumerate(order, 30):
    now = f'{cM},">"&EDATE({top},-12),{cC},$I{i}'
    old = f'{cM},">"&EDATE({top},-24),{cM},"<="&EDATE({top},-12),{cC},$I{i}'
    put(R, f"I{i}", name).border = LINE
    put(R, f"J{i}", f"=SUMIFS({cU},{now})/12", "#,##0").border = LINE
    put(R, f"K{i}", f"=SUMIFS({cU},{now})/SUMIFS({cK},{now})", "0.0%").border = LINE
    put(R, f"L{i}", f"=ROUND((K{i}-SUMIFS({cU},{old})/SUMIFS({cK},{old}))*100,1)", "+0.0;-0.0;0.0").border = LINE
R.conditional_formatting.add("K30:K49", DataBarRule("num", 0, "num", 0.3, color="84B9F3"))
R.conditional_formatting.add("F30:F39", DataBarRule("num", 0, "num", 0.6, color="84B9F3"))
put(R, "B42", "Unbilled does not mean money lost.", color="666666", italic=True)
put(R, "B43", "The data does not say why a home was not billed: it may be locked, empty or newly connected.", color="666666", italic=True)

# ---------------- trend sheet and charts ----------------
head(T, 1, 1, ["Month", "Connections", "Unbilled", "Unbilled %"])
for i, m in enumerate(months, 2):
    T.cell(i, 1, pd.Timestamp(m).to_pydatetime()).number_format = "mmm yy"
    P = pick.replace("$C$4", "Report!$C$4")
    T.cell(i, 2, f"=SUMIFS({cK},{cM},A{i},{cC},{P})").number_format = "#,##0"
    T.cell(i, 3, f"=SUMIFS({cU},{cM},A{i},{cC},{P})").number_format = "#,##0"
    T.cell(i, 4, f"=IF(B{i}=0,0,C{i}/B{i})").number_format = "0.0%"
tl = T.max_row


def tidy(ch, title, w, h, fmt):
    ch.title, ch.width, ch.height, ch.legend, ch.roundedCorners = title, w, h, None, False
    ch.title.overlay = False
    ch.x_axis.delete = ch.y_axis.delete = False
    ch.y_axis.number_format = fmt; ch.y_axis.majorGridlines.spPr = GraphicalProperties(ln=None)
    ch.y_axis.majorGridlines.spPr.ln = __import__("openpyxl").drawing.line.LineProperties(solidFill="E3E3E3", w=6350)


ch = LineChart(); ch.add_data(Reference(T, min_col=4, min_row=1, max_row=tl), titles_from_data=True); ch.set_categories(Reference(T, min_col=1, min_row=2, max_row=tl))
tidy(ch, "Unbilled % by month", 17.5, 8.6, "0%"); ch.y_axis.scaling.min = 0; ch.x_axis.number_format = "mmm yy"; ch.x_axis.tickLblSkip = 6; ch.x_axis.tickMarkSkip = 6
ch.series[0].graphicalProperties.line.solidFill = BLUE; ch.series[0].graphicalProperties.line.width = 25400; ch.series[0].smooth = False
R.add_chart(ch, "B10")
bc = BarChart(); bc.type = "bar"; bc.add_data(Reference(R, min_col=11, min_row=29, max_row=49), titles_from_data=True); bc.set_categories(Reference(R, min_col=9, min_row=30, max_row=49))
tidy(bc, "Unbilled % by circle", 11.6, 8.6, "0%"); bc.x_axis.tickLblSkip = 1; bc.gapWidth = 40; bc.x_axis.scaling.orientation = "maxMin"
bc.series[0].graphicalProperties.solidFill = BLUE
from openpyxl.chart.text import RichText
from openpyxl.drawing.text import CharacterProperties, Paragraph, ParagraphProperties, RichTextProperties
bc.x_axis.txPr = RichText(bodyPr=RichTextProperties(), p=[Paragraph(pPr=ParagraphProperties(defRPr=CharacterProperties(sz=700)), endParaRPr=CharacterProperties(sz=700))])
R.add_chart(bc, "I10")

# ---------------- checks and notes ----------------
head(Q, 1, 1, ["File", "Rows", "Repeated rows", "Blank billed count", "Negative units", "Connections", "Problem"])
for r in checks[["file", "rows", "repeated_rows", "blank_billed_count", "negative_units", "connections", "problem"]].fillna("").itertuples(index=False): Q.append(list(r))
notes = ["How to read this workbook", "Report: one page. Change the two yellow cells.", "Trend, Circle month, Sections: the data behind it. Do not type over them.",
         "Sections with fewer than 1,000 connections are left out of the ten worst, because small numbers give jumpy percentages.",
         "", "Cleaning decisions", "1. 2,695 rows in the Aug 2025 file are exact repeats. They were removed. Without that, August shows 1.5 million homes that do not exist.",
         "2. In 19,513 rows the billed count is blank. In every one of them the units are zero, and no row anywhere says 0 billed. So blank means nobody was billed, and it is counted as 0.",
         "3. 1,286 rows have negative units. These look like corrections to earlier bills. Units are not used in the unbilled figures, so they were left as they are.",
         "", "Source: TGSPDCL domestic consumption files, Open Data Telangana, Open Government Licence India. Read from a copy on GitHub (Adeen0504/Telangana_Domestic_Electricity_Consumption)."]
for i, t in enumerate(notes, 1): put(N, f"A{i}", t, bold=t in ("How to read this workbook", "Cleaning decisions"))
N.column_dimensions["A"].width = 150

for ws in (T, C, S, L, Q):
    ws.freeze_panes = "A2"
    for row in ws.iter_rows(min_row=2):
        for c in row: c.font = F()
    for col in "ABCDEFGHIJK": ws.column_dimensions[col].width = 20
C.auto_filter.ref = f"A1:E{cl}"; S.auto_filter.ref = f"A1:J{sl}"; S.column_dimensions["K"].hidden = True
R.sheet_view.showGridLines = False
for col, w in {"A": 2, "B": 24, "C": 22, "D": 13, "E": 13, "F": 13, "G": 13, "H": 3, "I": 22, "J": 12, "K": 13, "L": 13}.items(): R.column_dimensions[col].width = w
R.page_setup.orientation = "landscape"; R.page_setup.paperSize = 9; R.page_setup.fitToWidth = 1; R.page_setup.fitToHeight = 1
R.sheet_properties.pageSetUpPr = __import__("openpyxl").worksheet.properties.PageSetupProperties(fitToPage=True)
R.print_area = "A1:L50"
(ROOT / "excel").mkdir(exist_ok=True)
wb.save(ROOT / "excel" / "unbilled_homes_report.xlsx")
