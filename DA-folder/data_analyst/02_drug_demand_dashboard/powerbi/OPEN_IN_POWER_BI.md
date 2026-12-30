# Open the dashboard in Power BI

**Status:** the data model, the measures and the report page are written as a Power BI project. The model was read without errors by Microsoft's own model library, and the report files match Microsoft's published format. It has **not been opened in Power BI Desktop yet**, so do the steps below once before you show it to anyone.

## Steps (about 20 minutes)

1. Copy the project folder to `C:\Projects\` so that the data sits in `C:\Projects\02_drug_demand_dashboard\powerbi\data\`.
2. Open Power BI Desktop (the free version, updated in 2025 or later). If it does not open `.pbip` files, turn on **File > Options > Preview features > Power BI Project (.pbip) save option** and restart.
3. Open `Drug Demand.pbip`.
4. If your folder is somewhere else: **Transform data > Edit parameters**, change **DataFolder**, and keep the last `\`.
5. Press **Refresh**.
6. On the Overview page, choose **2024** in the year list. Without a year the cards add up all five years.
7. Compare the numbers with `expected_values.csv`. Every line should match. Those values were worked out in Python from the same files.
8. Look at each page next to the preview picture. Fix sizes, colours and labels to your taste.
9. **File > Save as** and choose `.pbix`. That is the file to show.

## If a page or visual does not open

The model and the measures are the important part. Rebuild the visual by hand: the preview picture shows the layout, and the field names in the model match the titles. Building one page yourself is also the best practice for the interview.

## Look at these measures first

- **From more prescriptions** goes medicine by medicine with SUMX and compares 2020 with 2024. This is the heart of the project.
- **Spend last year** removes the year filter and asks for the year before.
- **Share of spend %** uses REMOVEFILTERS on the medicine table to get the total.
- **Rank by spend** uses RANKX over all medicines. Pick one year first.

## Check who sees what

**Modeling > View as**, tick **South manager**. The state page should show only southern states ($21.03bn in 2024). The national pages do not change, because the rule sits on the state table.

## Optional extra

A printable (paginated) report is made in Power BI Report Builder, a separate free program. It is not included here. A good practice task: one page per state with the ten biggest medicines.
