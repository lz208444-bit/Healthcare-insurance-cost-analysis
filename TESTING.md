# Dashboard testing record

Last tested locally on 28 December 2026 with Python 3.12, using the versions in `requirements.txt`.
The automated checks were written and run with an AI assistant (Claude).
Run them again with `python test_app.py`.

| Test | Expected result | Result |
|---|---|---|
| Open with default filters | 6 charts load; headline figures match the cleaned data (1,338 records) | Pass |
| Filter by age group (18-30), smoking status (Smoker) and region (southeast), one at a time | Headline figures match a separate calculation | Pass |
| Combine three filters (61-70, Smoker, northwest) | Figures match and no error with a very small group | Pass |
| Untick, then tick, "Select all" in each dropdown | All customers return | Pass |
| Clear each filter in turn | A warning appears instead of an error | Pass |
| Clear all three filters together | A warning appears instead of an error | Pass |
| Filters are in the sidebar | All three filters appear there | Pass |
| Switch from median to mean | Only the charts beside each switch change (age bar chart; region bar chart and heatmap) | Pass |
| Management summary | Every figure matches a recalculation from the data | Pass |
| Visual check in Chrome | Titles, labels, legends and colours are readable | Pass |

## Issues found and fixed

| Issue | Fix |
|---|---|
| The histogram and overall region chart used the same blue as non-smokers, which could mislead readers | Charts not split by smoking status now use their own colours |
| The median/mean switch seemed to do nothing, because the charts it changed were further down the page | Each switch now sits next to the charts it changes |
| Grouped bar charts did not match the notebook | Replaced with the notebook's age bar chart and region heatmap |
| The app failed to start with an older Streamlit version | A project environment was set up with the versions in `requirements.txt` |
| Figures changed after both matching rows were kept in the cleaned data | The summary was updated and every figure checked again |

All automated tests were run again after these changes and passed.

## Still to do

Repeat these checks on the deployed dashboard and record the results here.

| Test on the live dashboard | Result |
|---|---|
| Link opens without signing in | |
| 6 charts load and the headline figures match | |
| Each filter works | |
| Clearing all filters shows a warning | |
