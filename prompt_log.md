# AI Prompt Log

**Tool:** Claude Code (Anthropic's Claude Sonnet 5.6 and Opus 5.6 models), used in Visual Studio Code.

**Why this tool:** It can read the project files, change code and run it in the same place, so its suggestions can be tested on the real data.

**Data used:** The only dataset shared with the tool was the public Kaggle dataset (CC0), which has no names or customer IDs.

Prompts are quoted as they were typed, including spelling mistakes. Long prompts are shortened where marked with [...]. Requests about recovering files or changing settings are left out. Figures quoted before Prompt 17 come from the earlier 1,337-row version of the data.

---

## Part 1: Data preparation and analysis

### Prompt 1: Data dictionary (25 December 2026)

> got to https://www.kaggle.com/datasets/willianoliveiragibin/healthcare-insurance?
> And in the analysis.ipynb under the data dictionary add a markdown table for it

- **Response:** Claude read the column descriptions on Kaggle and checked them against `insurance.csv` (1,338 rows, 7 columns, no missing values, one matching row).
- **Decision:** Accepted. The table was added to the notebook.
- **Check:** Types and ranges were taken from the CSV, not only from the web page.

### Prompt 2: Business problem (25 December 2026)

> read @Assignment_brief_Shana_Zoroglu.pdf and check to see if @Healthcare_Insurance_Cost_Analysis_Project_(1).docx is living up to it or not. Make sure it does not perfrom predictive analytics and give me the valid Business Problems listed. [...]

- **Response:** Task 1 was mostly covered but had no references. The Word file had two different sets of questions, and one included forecasting.
- **Decision:** Accepted. The three questions on smoking status, age and region were kept, and no predictive model was built.
- **Check:** Each question can be answered with columns in the CSV.

### Prompt 3: Cleaning review and new features (25 December 2026)

> read @analysis.ipynb and tell me did i miss any data cleaning step and ill do the feature engibneering afterwads so tell me what feature or features to created at max two

- **Response:** Claude pointed out a missing outlier check and said that deleting the matching row needed a reason, because there is no customer ID. It suggested `age_group` (18-29, 30-39, 40-49, 50-64) and `bmi_category` (limits at 18.5, 25 and 30).
- **Decision:** Partly accepted. Both features were created, but with the author's own age bands (18-30, 31-40, 41-50, 51-60, 61-70). The points about outliers and the matching row were dealt with later (Prompt 17).
- **Check:** The cleaned CSV was saved and reloaded.

### Prompt 4: Charts (25 December 2026)

> Do the following:
> 1. univariate analysis on each variable, histogram with desnity line for continuous and countplots for categorical use, subplots to reserve space.
> 2. bivariate - charges against all other columns, subplots only where necessary. bargraphs, horizontal or vertical depending on label length, and scatter plots. May answer any business question
> 3. multivariate, heatmap only selected columns complete rest of the business questions
>
> Make sure to the data visualization points are convered mentioned inside @Assignment_brief_Shana_Zoroglu.pdf , use seaborn with matplot but keep the code minimal and tidy.

- **Response:** Claude added histograms, count plots, a box plot, bar charts, scatter plots, heatmaps and short findings.
- **Decision:** Modified in Prompts 5 to 9.
- **Check:** The cells were run and the findings compared with the tables.

### Prompt 5: Findings for single variables (25 December 2026)

> first lets start with fixing univariate:
> 1. in the findings, you missed out on the bmi category see its shows a noticebale aptterns somention that also dont mix smokers with 61-70 band. disucss age group sperately
> 2. make one poit per chart that shows notiecable pattern, exclude findings for those charts where pattern is nto notecebale, and dont just mention the pattern, mention what it means in business sense too where applicabvle

- **Response:** Claude rewrote the findings with one point for each clear pattern and its business meaning.
- **Decision:** Accepted after this correction. The first version had missed BMI category and mixed two unrelated groups.
- **Check:** Counts matched the charts.

### Prompt 6: Findings for charges against other variables (25 December 2026)

> use tableau paltely for clors in bivariate:
> write findings same way as you did for for uniavriate.
> Q2 is more than 2 valriabel so place it udner multivariate.
> In the findings sections, mention the finding related to q1 separately by reinstating teh questions and what the answer came. Mention asssociation and not causation as note at the end

- **Response:** Claude changed the colours, moved the question 2 scatter plots, and wrote out each question with its answer and a note on causation.
- **Decision:** Modified in Prompt 7.
- **Check:** Medians were compared with the grouped tables.

### Prompt 7: Missing findings (25 December 2026)

> i9n birairate why dowews otehr findings talk only aboru age group, mention all thsoe variables that show noteciable aptterns and exclude only those that dont matter, also what about the numerical summary that you produced who is going to talk about that. Also you did not sue tableay color paltte for bivariate plots do that

- **Response:** Claude added findings on BMI category, children, region and the numerical summary. The colours had been faded by a seaborn setting, which it changed.
- **Decision:** Accepted. The first version had left out too much.
- **Check:** Figures were compared with the summary tables.

### Prompt 8: Heatmap design (25 December 2026)

> for multivariate analysis make the two heatmaps in two separate cells and make them look aesthetically better for example use: [example heatmap code] do somethign similar for other heatmap so that it looks aestheically appeasing
> Put pivo table in a sperate cell too. [...]

- **Response:** Claude split the cells, hid the repeated half of the correlation heatmap and gave the region heatmap one colour scale.
- **Decision:** Accepted. The style was adapted from the example code supplied (a dry bean correlation heatmap).
- **Check:** This showed a problem, fixed in Prompt 9.

### Prompt 9: Missing labels (25 December 2026)

> I do not see the annotation on the first heatmap fix it

- **Response:** Claude said the likely cause was a clash between the seaborn and Matplotlib versions, and wrote the labels with `ax.text` instead.
- **Decision:** Accepted.
- **Check:** The cells were run again and all labels appeared.

---

## Part 2: Dashboard

### Prompt 10: Requirements (25 December 2026)

> whata re teh requirements for the strealmlit dashbaord do I continue in the same notebook or do I createa a separat .py file?

- **Response:** Use a separate `app.py`. Claude listed the brief's requirements, including filters, a management summary and a testing record.
- **Decision:** Accepted.
- **Check:** Compared with the brief.

### Prompt 11: Build the dashboard (25 December 2026)

> please go ahead and implement that, the github part will be done later.

- **Response:** Claude wrote `app.py`, `requirements.txt`, automated tests and the first management summary (see Part 3).
- **Decision:** Modified in Prompts 12 to 15.
- **Check:** `test_app.py` compares the dashboard figures with separate calculations.

### Prompt 12: Switch, charts and filters (28 December 2026)

> there is a problem in streamlit app, the median vs mean char toggle does nothing, at least I see nothing, second use only those graphs that were in @analysis.ipynb I never created a multiple bar chart so dont not invest one yourself. Also the dropdown shoule be multi select with check boxes.

- **Response:** The switch changed charts far below it, so Claude moved it next to them. It removed the grouped bar charts and rebuilt the filters as lists of checkboxes.
- **Decision:** The grouped bar charts were **rejected**, because the dashboard should match the analysis.
- **Check:** New tests cover the switch and each filter.

### Prompt 13: App would not start (28 December 2026)

> error running app

- **Response:** An older Streamlit version was installed than the one Claude had tested with. It set up a project environment (`.venv`) with the versions in `requirements.txt`.
- **Decision:** Accepted.
- **Check:** The app started and the tests passed in the new environment.

### Prompt 14: Regional difference (28 December 2026)

> Typical charges are fairly close between regions but there is still a difference betweeb regions so address that, in the summary.

- **Response:** Claude rewrote the regional paragraph with the size of the gap in medians and means, and the range among smokers.
- **Decision:** Accepted. The first draft had played the difference down.
- **Check:** Tests recalculate each figure.

### Prompt 15: Colours (28 December 2026)

> too many purple graphs adapt to better color tones

- **Response:** Claude used teal for the histogram and age groups and gold for regions. Smoking status kept the notebook's blue and orange.
- **Decision:** Accepted.
- **Check:** Viewed in the browser.

---

## Part 3: Management summary (criterion 3.2)

The summary was requested as part of Prompt 11 and revised after Prompts 14 and 17.

### First draft by Claude

> **Smoking status shows the clearest difference in recorded charges.** The median charge is 34,456 for smokers and 7,346 for non-smokers, about 4.7 times higher. Smokers are about 20% of the customers in the data.
>
> **Charges also tend to rise with age.** The median goes from 3,393 in the 18-30 group to 14,395 in the 61-70 group, and smokers are higher in every age group.
>
> **Region matters less on its own.** Regional medians run from 8,799 (southwest) to 10,058 (northeast). The southeast has the lowest median for non-smokers (6,653) but the highest for smokers (37,484).
>
> **What this means for planning:** look at smoking status and age together before comparing regions, and use medians alongside averages, because a few very high charges pull the average up (mean 13,279, median 9,386).

### Final version, shown in the dashboard

> **Smoking status shows the clearest difference in recorded charges.** The median charge is 34,456 for smokers and 7,345 for non-smokers, about 4.7 times higher. Smokers are about 20% of the customers in the data.
>
> **Charges also tend to rise with age.** The median goes from 3,393 in the 18-30 group to 14,395 in the 61-70 group, and smokers are higher in every age group.
>
> **Charges also differ by region, though less than by smoking status or age.** The northeast has the highest median (10,058), about 14% above the southwest, which has the lowest (8,799). The southeast has the highest mean (14,735), about 19% above the southwest (12,347). The regional gap is widest among smokers, where medians run from 27,489 (northwest) to 37,484 (southeast).
>
> **What this means for planning:** look at smoking status and age together before comparing regions, and use medians alongside averages, because a few very high charges pull the average up (mean 13,270, median 9,382).

### Checks and revisions

| Check | Result |
|---|---|
| Every figure worked out again from the data | Match, in the notebook (Management Narrative) and `test_app.py` |
| Comparisons, such as "higher in every age group" | Supported by the tables in the notebook |
| Recommendations | Limited to how to read the figures. No claim is made about cutting costs |
| Unsupported or misleading wording | "Region matters less on its own" was replaced |
| Cause and effect | None claimed. The dashboard says the findings are associations |
| Figures after keeping both matching rows | 7,346 became 7,345; 13,279 became 13,270; 9,386 became 9,382 |

---

## Part 4: Review and documentation

### Prompt 16: Checklist and review (25 and 28 December 2026)

> read @Assessment_guidance_Shana_Zoroglu.pdf and @Assignment_brief_Shana_Zoroglu.pdf . Create an MD file that is checklist of all the deliverables mentioned/required [...]

> read through all the files, and check the checklist for deliverables already completed

- **Response:** Claude listed the deliverables and compared them with the files. It found that a matching row had been deleted without enough reason, that the BMI limits were slightly wrong, and that two findings had no code shown.
- **Decision:** Accepted, and dealt with in Prompt 17.
- **Check:** The notebook and the dashboard tests were run again.

### Prompt 17: Complete the remaining parts (28 December 2026)

> The git part will be done on a different computer, do everythin else, and for AI logf I have prompt log, but see my chats with you in this folder and add to them. oPTIONAL PARTS WILL NOT BE DONE SO CANCEL THEM OUT AS WELL.

- **Response:** Claude:
  - kept both matching rows, corrected the BMI limits, and added quality checks and the code for the two findings
  - drafted the code review, evaluation and data management sections, the references and the README
  - moved the dashboard filters to the sidebar and completed this log from the earlier chats
- **Decision:** The optional predictive model was left out. The drafted text needs the author's own review before submission.
- **Check:** The notebook was run from start to finish without errors, and all dashboard tests passed.
