# Healthcare Insurance Cost Analysis

Level 4 Diploma in Data Analytics with Artificial Intelligence, Unit 1: Data Analytics and Python for Data Preparation

| Link | URL |
|---|---|
| GitHub repository | **[add GitHub URL]** |
| Live dashboard | **[add Streamlit URL]** |

## Purpose

This project helps the planning team of a fictional healthcare insurer understand how recorded medical charges vary between customer groups. It cleans and analyses a public dataset in Python and presents the results in an interactive dashboard for non-technical managers.

## Business questions

1. Do smokers have higher recorded insurance charges than non-smokers?
2. Is there a relationship between age and healthcare insurance charges?
3. How do insurance charges differ across geographical regions?

## Main findings

- **Smoking status:** The median charge is 34,456 for smokers and 7,345 for non-smokers, about 4.7 times higher.
- **Age:** The median rises in every age band, from 3,393 (18-30) to 14,395 (61-70).
- **Region:** The northeast has the highest median (10,058) and the southwest the lowest (8,799). The southeast has the highest mean (14,735).

These are associations. They do not show that smoking, age or region causes higher charges.

## Dataset

| Item | Detail |
|---|---|
| Source | [Healthcare Insurance, Kaggle](https://www.kaggle.com/datasets/willianoliveiragibin/healthcare-insurance) |
| File | `insurance.csv`: 1,338 records and 7 columns |
| Accessed | 25 December 2026 |
| Licence | CC0: Public Domain, as shown on the dataset page |

**Cleaning decisions:** No values were missing. One pair of matching rows was kept, because there is no customer ID to show that they are the same person. High charges were kept because they are valid. Two fields were added: `age_group` and `bmi_category`. No records were removed.

## Folder structure

```
data/raw/insurance.csv                  Original file, unchanged
data/cleaned/insurance_cleaned.csv      Cleaned data used by the dashboard
notebooks/analysis.ipynb                Data preparation, analysis and evaluation
app.py                                  Streamlit dashboard
test_app.py                             Automated dashboard tests
TESTING.md                              Dashboard testing record
prompt_log.md                           AI prompts, responses and decisions
requirements.txt                        Python packages
Healthcare_Insurance_Cost_Analysis_Project.docx   Business case (Task 1) and data management (Task 4)
```

## Setup

You need Python 3.12. Run these commands in the project folder on Windows:

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On macOS or Linux, use `source .venv/bin/activate` for the second command.

## How to run

- **Notebook:** open `notebooks/analysis.ipynb` in Jupyter or VS Code, choose the `.venv` environment, then select *Restart Kernel and Run All*. This also creates the cleaned data again.
- **Dashboard:** `streamlit run app.py`
- **Tests:** `python test_app.py`

## Where to find the evidence

| Task | Criteria | Location |
|---|---|---|
| 1. Business case | 1.1, 1.2 | Word file; summary at the start of the notebook |
| 2. Python analysis | 2.1, 2.3 | Notebook: Extract, Transform, Load, Exploratory Data Analysis |
| 2. Code review | 2.2 | Notebook: Code Review and Improvements |
| 2. Dashboard | 2.1, 2.3 | `app.py`, `TESTING.md` and the live dashboard |
| 3. AI use and evaluation | 3.1, 3.2, 3.3 | Notebook: Task 3; `prompt_log.md`; summary in the dashboard |
| 4. Data management | 4.1, 4.2 | Word file; checks in the notebook |

## Limitations

- The data has no diagnoses, medical history or claim dates, so it cannot explain why charges differ.
- The currency, collection dates and the way customers were chosen are not stated.
- Some groups are small. For example, there are only 22 smokers aged 61 to 64.
- The findings should not be used to make decisions about individual customers.

## AI acknowledgement

Claude Code (Anthropic) was used to write and review code, build the dashboard and draft text. `prompt_log.md` records the prompts, responses, decisions and checks.

## References

- Anthropic. *Claude Code*. https://claude.com/claude-code
- Oliveira, W. *Healthcare Insurance* [dataset]. Kaggle. https://www.kaggle.com/datasets/willianoliveiragibin/healthcare-insurance
- Python libraries: [pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/), [Matplotlib](https://matplotlib.org/), [seaborn](https://seaborn.pydata.org/), [Plotly](https://plotly.com/python/) and [Streamlit](https://streamlit.io/)
- The sources for the business case and data management are listed in the Word file.
