"""Makes excel/cohort_workbook.xlsx: the raw counts on one sheet, and a cohort table built from formulas.

Each formula is saved together with its result, so the numbers also show in previews.
"""
from pathlib import Path

import pandas as pd
import xlsxwriter

ROOT = Path(__file__).resolve().parent.parent
WEEKS = 20


def main():
    c = pd.read_csv(ROOT / "outputs" / "q04a_cohorts.csv")
    c = c[c["week_no"] <= WEEKS]
    size = c.drop_duplicates("started").set_index("started")["starters"]
    count = c.set_index(["started", "week_no"])["active_learners"]
    groups = list(size.index)
    (ROOT / "excel").mkdir(exist_ok=True)
    book = xlsxwriter.Workbook(ROOT / "excel" / "cohort_workbook.xlsx")
    bold = book.add_format({"bold": True, "bg_color": "#F0F2F5", "border": 1, "border_color": "#D9D9D9"})
    big = book.add_format({"bold": True, "font_size": 15})
    soft = book.add_format({"font_color": "#666666"})
    number, percent = book.add_format({"num_format": "#,##0"}), book.add_format({"num_format": "0%"})
    points = book.add_format({"num_format": "+0.0%;-0.0%;0.0%"})
    choose = book.add_format({"bg_color": "#FFF2CC", "border": 1, "bold": True})

    table, data = book.add_worksheet("Cohort table"), book.add_worksheet("Data")

    # Sheet 2: plain numbers, straight from SQL
    for col, name in enumerate(["Started", "Week", "Active learners"]):
        data.write(0, col, name, bold)
    for row, r in enumerate(c.itertuples(), start=1):
        data.write_string(row, 0, r.started)
        data.write_number(row, 1, r.week_no)
        data.write_number(row, 2, r.active_learners, number)
    last = len(c) + 1
    data.set_column(0, 2, 16)
    data.freeze_panes(1, 0)

    # Sheet 1: retention with SUMIFS, so a change in Data moves the whole table
    table.write("A1", "How many learners come back each week?", big)
    table.write("A2", "Share of everyone who started. Week 1 is the first 7 days of the course.", soft)
    table.write_row("A4", ["Started", "Learners"] + [f"{w}" for w in range(1, WEEKS + 1)], bold)
    for w in range(1, WEEKS + 1):
        table.write_number(3, w + 1, w, bold)
    for i, g in enumerate(groups):
        row = 4 + i
        table.write_string(row, 0, g, bold)
        table.write_number(row, 1, int(size[g]), number)
        for w in range(1, WEEKS + 1):
            col = xlsxwriter.utility.xl_col_to_name(w + 1)
            table.write_formula(row, w + 1,
                                f"=SUMIFS(Data!$C$2:$C${last},Data!$A$2:$A${last},$A{row + 1},"
                                f"Data!$B$2:$B${last},{col}$4)/$B{row + 1}",
                                percent, count[(g, w)] / size[g])
    table.conditional_format(4, 2, 3 + len(groups), WEEKS + 1,
                             {"type": "2_color_scale", "min_color": "#FFFFFF", "max_color": "#7FB2F0"})

    # A small tool: pick two groups and a week
    table.write("A11", "Compare two groups", big)
    for row, (label, value) in enumerate([("First group", groups[1]), ("Second group", groups[3]), ("Week", 8)], 11):
        table.write(row, 0, label, bold)
        table.write(row, 1, value, choose)
    for row in (11, 12):
        table.data_validation(row, 1, row, 1, {"validate": "list", "source": f"=$A$5:$A${4 + len(groups)}"})
    table.data_validation(13, 1, 13, 1, {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": WEEKS})
    grid = f"$C$5:${xlsxwriter.utility.xl_col_to_name(WEEKS + 1)}${4 + len(groups)}"
    names, heads = f"$A$5:$A${4 + len(groups)}", f"$C$4:${xlsxwriter.utility.xl_col_to_name(WEEKS + 1)}$4"
    first, second = (count[(g, 8)] / size[g] for g in (groups[1], groups[3]))
    table.write("A16", "First group", bold)
    table.write_formula("B16", f"=INDEX({grid},MATCH(B12,{names},0),MATCH(B14,{heads},0))", percent, first)
    table.write("A17", "Second group", bold)
    table.write_formula("B17", f"=INDEX({grid},MATCH(B13,{names},0),MATCH(B14,{heads},0))", percent, second)
    table.write("A18", "Difference", bold)
    table.write_formula("B18", "=B17-B16", points, second - first)
    table.write("C12", "Change the yellow cells", soft)

    chart = book.add_chart({"type": "line"})
    for i, colour in enumerate(["#257DE0", "#F47230", "#00B894", "#F2A600"]):
        chart.add_series({"name": ["Cohort table", 4 + i, 0],
                          "categories": ["Cohort table", 3, 2, 3, WEEKS + 1],
                          "values": ["Cohort table", 4 + i, 2, 4 + i, WEEKS + 1],
                          "line": {"color": colour, "width": 2}})
    chart.set_title({"name": "Learners active each week", "name_font": {"size": 12}, "overlay": False})
    chart.set_y_axis({"num_format": "0%", "min": 0, "major_gridlines": {"visible": True, "line": {"color": "#E3E3E3"}}})
    chart.set_x_axis({"name": "Week of the course"})
    chart.set_legend({"position": "bottom"})
    chart.set_size({"width": 860, "height": 340})
    table.insert_chart("E10", chart)
    table.set_column(0, 0, 15)
    table.set_column(1, 1, 11)
    table.set_column(2, WEEKS + 1, 6)
    table.freeze_panes(4, 2)
    book.close()


if __name__ == "__main__":
    main()
