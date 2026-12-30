"""Step 5. The Excel file for the shop manager: what do customers ask about, how far can the AI be trusted, and which messages need a person."""
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
data = pd.read_csv(ROOT / "outputs/04_final_all_methods.csv")
topics = pd.read_csv(ROOT / "data/topics.csv")
AI = "AI, prompt 2"

book = Workbook()
messages = book.active
messages.title = "Messages"
messages.append(["Id", "Message", "Topic from AI", "Topic from people", "Same?", "Needs a person"])
for r in data.to_dict("records"):
    n = messages.max_row + 1
    messages.append([r["id"], str(r["safe_message"]), r[AI], r["human_topic"], f'=IF(C{n}=D{n},"yes","no")', "yes" if r["send_to_person"] else "no"])
    messages.cell(n, 2).data_type = "s"            # a message that starts with = must not become a formula
rows = messages.max_row

report = book.create_sheet("Report", 0)
report["A1"], report["A1"].font = "What do customers ask about?", Font(bold=True, size=16)
report["A2"] = "Test on 297 messages to an Indian mattress shop. Personal project on public data."
for i, (label, formula, form) in enumerate([
        ("Messages", f"=COUNTA(Messages!A2:A{rows})", "0"),
        ("AI chose the same topic as the people", f'=COUNTIF(Messages!E2:E{rows},"yes")/B4', "0.0%"),
        ("Sent to a person (AI and small model disagree)", f'=COUNTIF(Messages!F2:F{rows},"yes")/B4', "0.0%"),
        ("AI right among the messages not sent to a person", f'=COUNTIFS(Messages!E2:E{rows},"yes",Messages!F2:F{rows},"no")/COUNTIF(Messages!F2:F{rows},"no")', "0.0%")], 4):
    report.cell(i, 1, label), report.cell(i, 2, formula)
    report.cell(i, 2).number_format, report.cell(i, 2).font = form, Font(bold=True)
report.append([])
report.append(["Topic", "Team", "Count by people", "Count by AI", "Both the same", "Found by AI", "AI right when it says this"])
head = report.max_row
order = data["human_topic"].value_counts().index.tolist() + [t for t in topics["topic"] if t not in set(data["human_topic"])]
for topic in order:
    n = report.max_row + 1
    report.append([topic, topics.set_index("topic").loc[topic, "team"], f"=COUNTIF(Messages!D$2:D${rows},A{n})", f"=COUNTIF(Messages!C$2:C${rows},A{n})",
                   f"=COUNTIFS(Messages!D$2:D${rows},A{n},Messages!C$2:C${rows},A{n})", f'=IF(C{n}=0,"",E{n}/C{n})', f'=IF(D{n}=0,"",E{n}/D{n})'])
    report.cell(n, 6).number_format = report.cell(n, 7).number_format = "0%"
end = report.max_row
chart = BarChart()
chart.type, chart.title, chart.height, chart.width = "bar", "Messages per topic, without 'None of these'", 14, 18
start = head + 2 if order[0] == "None of these" else head + 1
chart.add_data(Reference(report, min_col=3, max_col=4, min_row=start, max_row=end))
from openpyxl.chart.series import SeriesLabel  # noqa: E402
for series, name, color in zip(chart.series, ("People", "AI"), ("A9CDD1", "1F6F78")):
    series.tx, series.graphicalProperties.solidFill = SeriesLabel(v=name), color
chart.set_categories(Reference(report, min_col=1, min_row=start, max_row=end))
chart.y_axis.delete = chart.x_axis.delete = False
chart.x_axis.scaling.orientation = "maxMin"
report.add_chart(chart, f"I{head}")

for sheet, header, widths in ((report, head, [48, 11, 11, 11, 11, 11, 14]), (messages, 1, [8, 80, 28, 28, 8, 10])):
    for i, width in enumerate(widths, 1):
        sheet.column_dimensions[get_column_letter(i)].width = width
        cell = sheet.cell(header, i)
        cell.font, cell.fill, cell.alignment = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1F6F78"), Alignment(wrap_text=True, vertical="center")
messages.freeze_panes, messages.auto_filter.ref = "A2", f"A1:F{rows}"
book.save(ROOT / "outputs/customer_topics_report.xlsx")
print("outputs/customer_topics_report.xlsx written")
