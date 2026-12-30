# Open the dashboard in Power BI

**Status:** the data model, the 15 measures and the report page are written as a Power BI project. The model was read without errors by Microsoft's own model library, and the report files match Microsoft's published format. It has **not been opened in Power BI Desktop yet**, so do the steps below once before you show it to anyone.

## Steps (about 20 minutes)

1. Copy the project folder to `C:\Projects\` so that the data sits in `C:\Projects\01_shop_funnel\powerbi\data\`.
2. Open Power BI Desktop (the free version, updated in 2025 or later). If it does not open `.pbip` files, turn on **File > Options > Preview features > Power BI Project (.pbip) save option** and restart.
3. Open `Shop Funnel.pbip`.
4. If your folder is somewhere else: **Transform data > Edit parameters**, change **DataFolder**, and keep the last `\`.
5. Press **Refresh**.
6. Compare the numbers with `expected_values.csv`. Every line should match.
7. Compare the page with `dashboard_preview.png`. Fix sizes, colours and labels to your taste.
8. **File > Save as** and choose `.pbix`. That is the file to show.

If a visual does not open, build it by hand from the picture. The field names match the titles, and building one page yourself is the best practice for an interview.

## Look at these measures first

- **Cart rate** and **Buy rate** divide one total by another. They never average the daily rates, because a quiet day would then count as much as a busy one.
- **Revenue Jan to Feb** uses REMOVEFILTERS on the date table, so the comparison does not change when someone picks a month.
- **Visits at step** uses SWITCH with a small helper table (`dim_step`) that has no link to the other tables. That is how three separate measures become one funnel chart.
