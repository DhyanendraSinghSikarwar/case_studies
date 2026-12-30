# Open the dashboard in Power BI

**Status:** the data model, the measures and the report page are written as a Power BI project. The model was read without errors by Microsoft's own model library, and the report files match Microsoft's published format. It has **not been opened in Power BI Desktop yet**, so do the steps below once before you show it to anyone.

## Steps (about 20 minutes)

1. Copy the project folder to `C:\Projects\` so that the data sits in `C:\Projects\04_headline_tests\powerbi\data\`.
2. Open Power BI Desktop (the free version, updated in 2025 or later). If it does not open `.pbip` files, turn on **File > Options > Preview features > Power BI Project (.pbip) save option** and restart.
3. Open `Headline Tests.pbip`.
4. If your folder is somewhere else: **Transform data > Edit parameters**, change **DataFolder**, and keep the last `\`.
5. Press **Refresh**.
6. Compare the numbers with `expected_values.csv`. Every line should match. Those values were worked out in Python from the same files.
7. Look at each page next to the preview picture. Fix sizes, colours and labels to your taste.
8. **File > Save as** and choose `.pbix`. That is the file to show.

## If a page or visual does not open

The model and the measures are the important part. Rebuild the visual by hand: the preview picture shows the layout, and the field names in the model match the titles. Building one page yourself is also the best practice for the interview.

## Look at these measures first

- **Click rate** divides total clicks by total people. It never averages single click rates.
- **Pick was the top headline %** and **Blind guess %** belong together. 75% means little until you see that guessing gives 26%.
- **Different before correction** (4,415) against **Tests with a real difference** (3,777) shows what the correction removes.

