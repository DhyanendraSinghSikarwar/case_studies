# Open the dashboard in Power BI

**Status:** the data model, the measures and the report page are written as a Power BI project. The model was read without errors by Microsoft's own model library, and the report files match Microsoft's published format. It has **not been opened in Power BI Desktop yet**, so do the steps below once before you show it to anyone.

## Steps (about 20 minutes)

1. Copy the project folder to `C:\Projects\` so that the data sits in `C:\Projects\01_grocery_loyalty\powerbi\data\`.
2. Open Power BI Desktop (the free version, updated in 2025 or later). If it does not open `.pbip` files, turn on **File > Options > Preview features > Power BI Project (.pbip) save option** and restart.
3. Open `Grocery Loyalty.pbip`.
4. If your folder is somewhere else: **Transform data > Edit parameters**, change **DataFolder**, and keep the last `\`.
5. Press **Refresh**.
6. Compare the numbers with `expected_values.csv`. Every line should match. Those values were worked out in Python from the same files.
7. Look at each page next to the preview picture. Fix sizes, colours and labels to your taste.
8. **File > Save as** and choose `.pbix`. That is the file to show.

## If a page or visual does not open

The model and the measures are the important part. Rebuild the visual by hand: the preview picture shows the layout, and the field names in the model match the titles. Building one page yourself is also the best practice for the interview.

## Look at these measures first

- **Sales change %** uses DATEADD on the date table to fetch last month.
- **At-risk %** divides two counts from the shopper table with DIVIDE, which avoids a divide by zero error.
- **Spend kept %** divides two sums. It does not average the percentages of single shoppers, because a $50 shopper would then count as much as a $5,000 one.

