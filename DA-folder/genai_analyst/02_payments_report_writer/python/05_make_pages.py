"""Step 5. Puts the checked sentences, a small table and a chart on one page per state, and writes the Excel overview.
Also writes an email with the report as a draft file. Nothing is sent."""
import html
import sys
from email.message import EmailMessage
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.formatting.rule import DataBarRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from facts import change, count, open_data, quarter_name, rupees, word

ROOT = Path(__file__).resolve().parent.parent
QUARTER = sys.argv[1] if len(sys.argv) > 1 else "2026-Q3"
db, _ = open_data()
facts = db.execute("SELECT * FROM state_facts JOIN district_facts USING (state, quarter) ORDER BY state, quarter").df()
sentences = pd.read_csv(ROOT / "outputs/03_sentences.csv", keep_default_na=False)
now = facts[facts["quarter"] == QUARTER].set_index("state")


def flags(r):
    """Simple rules that tell the reader where to look twice. These are not AI."""
    out = []
    if r["districts_changed"]:
        out.append("The list of districts is not the same as a year ago, so growth per district cannot be compared.")
    if r["fastest_growth"] > 75:
        out.append(f"{r['fastest_district']} grew by {change(r['fastest_growth'])} in a year. This is unusual. Check the source before you use it.")
    if r["value_change_year"] < 0:
        out.append("The value of payments is lower than a year ago.")
    if r["payments_change_quarter"] < 0:
        out.append("There were fewer payments than in the quarter before.")
    return out


def chart(state):
    """A bar chart as plain SVG, so the page is one file and opens anywhere."""
    data = facts[(facts["state"] == state) & (facts["quarter"] <= QUARTER)].tail(9)
    biggest, bars = data["payments"].max(), []
    size, unit = (1e7, "crore") if biggest >= 1e7 else (1e5, "lakh")      # one unit for all bars
    for i, r in enumerate(data.itertuples()):
        height = 120 * r.payments / biggest
        bars.append(f'<rect x="{i * 66 + 6}" y="{150 - height:.1f}" width="50" height="{height:.1f}" rx="3" fill="{"#1f6f78" if r.quarter == QUARTER else "#a9cdd1"}"/>'
                    f'<text x="{i * 66 + 31}" y="{143 - height:.1f}" text-anchor="middle">{r.payments / size:,.1f}</text>'
                    f'<text x="{i * 66 + 31}" y="167" text-anchor="middle">{r.quarter[5:]} {r.quarter[2:4]}</text>')
    return f'<p class="small">Payments per quarter, in {unit}</p><svg viewBox="0 0 600 175" role="img" aria-label="Payments per quarter">{"".join(bars)}</svg>'


STYLE = """body{font:16px/1.5 system-ui,sans-serif;max-width:680px;margin:32px auto;padding:0 16px;color:#1b2a2f}h1{font-size:24px;margin:0}
.small{color:#5b6b70;font-size:13px}li{margin:6px 0}table{border-collapse:collapse;width:100%;margin:16px 0}td,th{padding:6px 8px;border-bottom:1px solid #d9e2e4;text-align:right}
td:first-child,th:first-child{text-align:left}.flag{background:#fff4d6;padding:8px 12px;border-radius:6px}svg text{font-size:12px;fill:#1b2a2f}"""


def page(state):
    r, mine = now.loc[state], sentences[(sentences["state"] == state) & (sentences["quarter"] == QUARTER)]
    items = "".join(f"<li>{html.escape(t)}</li>" for t in mine["final"])
    warn = "".join(f'<p class="flag">{html.escape(f)}</p>' for f in flags(r))
    table = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in [
        ("Number of payments", count(r.payments), f"{word(r.payments_change_year)} {change(r.payments_change_year)}"),
        ("Value of payments", rupees(r.value_rupees), f"{word(r.value_change_year)} {change(r.value_change_year)}"),
        ("Average payment", f"₹{r.average_payment:,.0f}", f"from ₹{r.average_payment_last_year:,.0f}"),
        ("Payments to shops", f"{r.shop_share:.1f}%", f"from {r.shop_share_last_year:.1f}%"),
        ("Place among the 36 states and territories", f"{r.rank_in_india:.0f}", "")])
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{state} {QUARTER}</title><style>{STYLE}</style>
<h1>{state}: digital payments, {quarter_name(QUARTER)}</h1><p class="small">PhonePe only, not all UPI apps. Source: PhonePe Pulse.</p>
<ul>{items}</ul>{warn}{chart(state)}<table><tr><th></th><th>This quarter</th><th>Against a year ago</th></tr>{table}</table>
<p class="small">All numbers come from SQL. A local AI model wrote the sentences, and a program checked every number in them.</p></html>"""


folder = ROOT / "outputs/reports" / QUARTER
folder.mkdir(parents=True, exist_ok=True)
for state in now.index:
    (folder / f"{state.replace(' ', '_')}.html").write_text(page(state), encoding="utf-8")

# --- Excel overview ---
book = Workbook()
sheet = book.active
sheet.title = "All states"
heads = ["State", "Payments (crore)", "Change in a year", "Value (₹ crore)", "Value change in a year", "Average payment (₹)", "Payments to shops",
         "Biggest district", "Its share", "Fastest district", "Its growth", "Look twice"]
sheet.append(heads)
for state, r in now.sort_values("payments", ascending=False).iterrows():
    n = sheet.max_row + 1
    sheet.append([state, r.payments / 1e7, r.payments_change_year / 100, r.value_rupees / 1e7, r.value_change_year / 100, f"=D{n}/B{n}", r.shop_share / 100,
                  r.biggest_district, r.biggest_share / 100, r.fastest_district or None, None if pd.isna(r.fastest_growth) else r.fastest_growth / 100, " ".join(flags(r))])
last = sheet.max_row
sheet.append(["India", f"=SUM(B2:B{last})", None, f"=SUM(D2:D{last})", None, f"=D{last + 1}/B{last + 1}"])
for row in sheet.iter_rows(min_row=2):
    for cell, form in zip(row, [None, "#,##0.0", "0.0%", "#,##0", "0.0%", "#,##0", "0.0%", None, "0.0%", None, "0.0%", None]):
        if form:
            cell.number_format = form
text = book.create_sheet("Sentences")
text.append(["State", "Part", "Sentence", "Who wrote it"])
for r in sentences[sentences["quarter"] == QUARTER].itertuples():
    text.append([r.state, r.part[3:], r.final, r.source])
for s, widths in ((sheet, [36, 12, 11, 14, 12, 12, 12, 26, 9, 26, 9, 60]), (text, [36, 12, 110, 18])):
    for i, width in enumerate(widths, 1):
        s.column_dimensions[get_column_letter(i)].width = width
    for cell in s[1]:
        cell.font, cell.fill, cell.alignment = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1F6F78"), Alignment(wrap_text=True, vertical="center")
    s.freeze_panes = "B2"
    s.auto_filter.ref = f"A1:{get_column_letter(len(widths))}{last if s is sheet else s.max_row}"
sheet.conditional_formatting.add(f"C2:C{last}", DataBarRule(start_type="num", start_value=0, end_type="max", color="A9CDD1"))
for cell in sheet[last + 1]:
    cell.font = Font(bold=True)
book.save(ROOT / f"outputs/overview_{QUARTER}.xlsx")

# --- An email draft for one state. The address is an example. Open the file in a mail program to read it. ---
mail = EmailMessage()
mail["Subject"], mail["To"], mail["X-Unsent"] = f"Telangana payments report, {quarter_name(QUARTER)}", "manager@example.com", "1"
body = "\n".join("- " + t for t in sentences[(sentences["state"] == "Telangana") & (sentences["quarter"] == QUARTER)]["final"])
mail.set_content(f"Hi,\n\nHere is the report for Telangana.\n\n{body}\n\nThe page with the chart is attached.\n")
mail.add_attachment(page("Telangana").encode(), maintype="text", subtype="html", filename=f"Telangana_{QUARTER}.html")
(ROOT / "outputs/email_draft_telangana.eml").write_bytes(mail.as_bytes())
print(len(now), "pages, 1 Excel file, 1 email draft (not sent)")
print("Look twice:", {s: flags(r) for s, r in now.iterrows() if flags(r)})
