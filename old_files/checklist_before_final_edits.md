# Deliverables Checklist: Healthcare Insurance Cost Analysis

Level 4 Diploma in Data Analytics with AI, Unit 1, Assignment 1. All pass criteria from 1.1 to 4.2 must be achieved.

**Source tags:** `[B]` = Assignment brief, `[G]` = Assessment guidance, `[B+G]` = both.
Items marked *(optional)* or *(if relevant)* are not required to pass.

**Status on 28 December 2026:** 129 of 311 checkbox items are done and 68 are partly done, plus all 21 boxes in the Task 1 applications table. An item is ticked only if the files show it is complete. Partly done items stay unticked, with a note on what is missing. Unticked items with no note have not been started or could not be confirmed from the files.

## Contents

- [A. Main deliverables](#a-main-deliverables)
- [B. Where the two documents differ](#b-where-the-two-documents-differ)
- [C. Setup and data download](#c-setup-and-data-download)
- [D. Task 1: Business case (1.1, 1.2)](#d-task-1-business-case-11-12)
- [E. Task 2: Python analysis (2.1, 2.2, 2.3)](#e-task-2-python-analysis-21-22-23)
- [F. Task 2: Streamlit dashboard (2.1, 2.3)](#f-task-2-streamlit-dashboard-21-23)
- [G. Task 3: AI use and evaluation (3.1, 3.2, 3.3)](#g-task-3-ai-use-and-evaluation-31-32-33)
- [H. Task 4: Data management (4.1, 4.2)](#h-task-4-data-management-41-42)
- [I. GitHub repository](#i-github-repository)
- [J. README.md](#j-readmemd)
- [K. requirements.txt](#k-requirementstxt)
- [L. Final checks and submission](#l-final-checks-and-submission)
- [M. Things to avoid](#m-things-to-avoid)

---

## A. Main deliverables

- [ ] Word file containing Task 1 and Task 4 `[G]` (*Partly done: Task 1 is there; Task 4 is missing*)
- [ ] Live dashboard URL at the start of the Word file `[G]`
- [ ] Executed Jupyter Notebook (`.ipynb`) with all outputs visible `[B+G]` (*Partly done: outputs are visible, but Tasks 3 and 4 and the code review are missing*)
- [x] Streamlit application code (`app.py`) `[B+G]`
- [ ] Deployed, working Streamlit dashboard URL `[B+G]`
- [x] Dashboard testing record `[B]`
- [ ] GitHub repository, accessible to the assessor, with commit history `[B+G]`
- [ ] `README.md` `[B]`
- [x] `requirements.txt` `[B]`
- [ ] Unchanged raw CSV in `data/raw/` `[B+G]` (*Partly done: the raw file is unchanged, but it is in the main folder*)
- [ ] Cleaned CSV in `data/cleaned/` `[B+G]` (if the licence does not permit sharing it, explain how to download and prepare it `[B]`) (*Partly done: the file exists, but it is in the main folder*)
- [ ] AI-use record: prompts, responses, decisions `[B+G]` (*Partly done: prompt_log.md has one prompt and is out of date*)
- [ ] Management narrative record: prompt, draft, checks, final version `[B]` (*Partly done: final version and number checks exist; prompt and draft are missing*)
- [ ] Data dictionary and data lineage `[B+G]` (*Partly done: dictionary is in the notebook; lineage is missing*)
- [ ] References and AI acknowledgement `[B]` (*Partly done: the dashboard credits Kaggle and Claude; there is no reference list*)

---

## B. Where the two documents differ

- [ ] **Location of Tasks 1 and 4.** The guidance puts them in the Word file. The brief wants the notebook to cover the business context, questions and data-management justifications, labelled against Tasks 1–4. Safest: full write-up in Word, plus labelled summaries in the notebook.
- [x] **Number of charts.** The brief says normally at least two plot types; the guidance says at least four charts. Aim for the four named charts.
- [x] **Filters.** The brief gives age group, smoking status or region as examples; the guidance asks for all three. Include all three.
- [ ] **Final submission list.** The guidance lists only the Word file, notebook and dashboard URL. The brief also requires the GitHub URL, README, `requirements.txt` and testing record. Submit everything.
- [ ] **Deadline and assessor.** Both are blank in the brief. Confirm them, and the submission channel, with the college.

---

## C. Setup and data download

### Dataset
- [x] Download the CSV from https://www.kaggle.com/datasets/willianoliveiragibin/healthcare-insurance `[B+G]`
- [ ] Record the exact file name `[B+G]` (*Partly done: insurance.csv is named in the code and prompt log, but not in the source details*)
- [ ] Record the download/access date `[B+G]`
- [x] Record the dataset description `[B+G]`
- [ ] Record the licence or permission shown at download `[B+G]`
- [x] Confirm the actual fields from the file `[B]`
- [x] Confirm the actual record count from the file `[B]`
- [ ] Confirm the currency and coverage, or state that they cannot be confirmed `[B]` (*Partly done: the dashboard says the currency is not stated; coverage is not confirmed against the source*)

### Project structure
- [ ] `data/raw/` folder `[G]`
- [ ] `data/cleaned/` folder `[G]`
- [ ] Notebook kept separate from the data `[B+G]`
- [x] `app.py` for the dashboard `[B+G]`
- [ ] Create the GitHub repository `[B+G]`

### Environment
- [ ] Document a reproducible Python environment `[B]` (*Partly done: requirements.txt and .venv exist; setup is not written up*)
- [ ] Document package installation with `pip` `[B]`

---

## D. Task 1: Business case (1.1, 1.2)

*Location: Word file, summarised in the notebook.*

### 1.1 Industry applications
Analyse at least three applications, such as expense estimation, customer risk/population grouping, resource allocation, cost comparison or treatment effectiveness `[B+G]`.

| Required for each application | App 1 | App 2 | App 3 |
|---|:---:|:---:|:---:|
| How it is used `[B]` | ☑ | ☑ | ☑ |
| Data it needs `[B+G]` | ☑ | ☑ | ☑ |
| Realistic management decision it supports `[B+G]` | ☑ | ☑ | ☑ |
| Benefits `[B+G]` | ☑ | ☑ | ☑ |
| Limitations `[B+G]` | ☑ | ☑ | ☑ |
| Relevant example `[B]` | ☑ | ☑ | ☑ |
| Extra clinical/operational data needed that the CSV lacks `[B+G]` | ☑ | ☑ | ☑ |

- [ ] Distinguish researched applications from findings produced by this dataset `[B]` (*Note: the Word file says the examples are "drawn from my project dataset", which blurs this*)
- [x] Distinguish applications needing extra data from analyses possible with this CSV `[B]`
- [x] Show breadth beyond listing techniques `[B]`
- [ ] Support the section with research and cited references `[B]`

### 1.2 Problem, questions and AI role
- [x] Define the specific planning problem or opportunity `[B+G]`
- [x] Identify the intended audience (non-technical managers) `[B]`
- [x] Identify stakeholder needs `[B]`
- [x] Select two or three questions the CSV can answer `[B+G]`. Suggested ones: (*Note: the Word file also has a second, different set of questions in 1.2; keep only one set*)
  - How do charges differ between smokers and non-smokers?
  - What is the relationship between age, BMI and charges?
  - How do mean and median charges compare across regions, and do differences remain when groups are considered separately?
- [x] Explain how the CSV will answer each question `[G]`
- [x] Explain the role of analytics `[B]`
- [x] Explain at least one data challenge (quality, interpretability, privacy or missing clinical context) `[B+G]`
- [x] Explain one opportunity for improved planning `[B]`
- [x] Explain a realistic AI contribution (e.g. coding support, future expense estimation) `[B+G]`
- [x] Explain how the analytics/AI approach supports stakeholder needs `[B]`
- [x] Explain how AI outputs would be checked `[B+G]`
- [x] Present AI benefits as proposed, not proven `[B]`
- [ ] Connect the problem, questions, data and intended decisions `[B]` (*Partly done: the two sets of questions do not match, and the analysis answers only the first*)

---

## E. Task 2: Python analysis (2.1, 2.2, 2.3)

*Location: Jupyter Notebook.*

### Extract
- [x] Load the raw CSV with pandas `[B+G]`
- [x] Show sample records with `.head()` `[B+G]`
- [x] Show dimensions with `.shape` `[B+G]`
- [x] Show data types with `.info()` `[B+G]`
- [x] Show missing-value counts `[B+G]`
- [x] Show category values `[B]`
- [x] Leave the raw file untouched `[B+G]`

### Transform
- [x] Check missing values; if there are none, show the code proving it `[B+G]`
- [x] Check repeated rows `[B+G]`
- [ ] Justify keeping or removing any repeated rows `[B]` (*Partly done: a reason is given, but removal goes against the advice that matching rows may be different people*)
- [x] Check for inconsistent categories and typos `[B+G]`
- [x] Check for incorrect data types `[B]`
- [x] Check for implausible values `[B]`
- [ ] Check for outliers `[B+G]` (*Partly done: high values are noted from describe() and the box plot; there is no explicit outlier check*)
- [x] Keep valid high charges and explain why `[B+G]`
- [x] Explain each cleaning decision `[B]`
- [x] Create a useful new field, such as age bands (e.g. 18–29, 30–44, 45–59, 60+) `[B+G]`
- [ ] Define and justify the new field `[B]` (*Partly done: bands are defined in code; the choice is not justified*)
- [ ] Show appropriate data-type handling `[B]` (*Partly done: types are checked; age_group and bmi_category reload as plain text, with no handling*)
- [x] Preserve readable category labels `[B]`
- [x] Encode categories only where a calculation or model needs it `[B]`
- [ ] Explain when imputation or encoding is unnecessary `[B]`

### Load
- [ ] Keep a clearly named cleaned DataFrame `[B]` (*Partly done: it is just called df*)
- [ ] Save the cleaned CSV to `data/cleaned/` `[B+G]` (*Partly done: saved in the main folder instead*)
- [x] Reload the cleaned CSV `[B+G]`
- [ ] Validate types, counts and important summaries after reloading `[B]` (*Partly done: shape and types are checked; summaries are not compared with the data before saving*)
- [ ] Keep a record of changes and exclusions `[B]` (*Partly done: the duplicate removal is noted; there is no change record*)

### Calculations
- [x] Demonstrate pandas indexing/selection `[B]`
- [x] Demonstrate filtering `[B]`
- [x] Demonstrate `groupby` and aggregation `[B+G]`
- [ ] Demonstrate relevant NumPy operations `[B+G]` (*Partly done: NumPy is used for bins and chart masks, not for statistics*)
- [x] Summarise overall charges: count, mean, median, spread `[B]`
- [x] Calculate group counts `[B+G]`
- [x] Calculate group means `[B+G]`
- [x] Calculate group medians `[B+G]`
- [x] Calculate group standard deviations `[B+G]`
- [x] Interpret the mean, median or spread where relevant `[B]`
- [x] Compare the dataset's region categories `[B]`

### Charts
- [x] **Histogram:** overall distribution of charges `[B+G]`
- [x] Explain why the distribution is skewed `[B+G]`
- [x] **Box plot:** charges by smoking status `[B+G]`
- [x] **Bar chart:** mean or median charges by region `[B+G]`
- [x] Report group sizes with the bar chart `[B+G]`
- [x] **Scatter plot:** age or BMI against charges, coloured by smoking status `[B+G]`
- [x] *(optional)* Correlation heatmap, numeric fields only `[B+G]`
- [x] Every chart has a title `[B+G]`
- [x] Every chart has axis labels `[B+G]`
- [ ] Every chart has a written interpretation `[B]` (*Partly done: the median charges by sex chart is not interpreted*)
- [ ] Every chart connects to a business question `[B]` (*Partly done: the sex and children charts do not link to a question*)
- [x] State that correlation does not prove causation `[B+G]`

### 2.2 Code review and improvements
- [ ] Review data-selection expressions `[B]`
- [ ] Review calculations `[B]`
- [ ] Review transformation steps `[B]`
- [ ] Review plotting code `[B]`
- [ ] Review readability and meaningful variable names `[B]`
- [ ] Review PEP8 conventions `[B]`
- [ ] Review comments or docstrings `[B]`
- [ ] Review reusable functions and repeated code `[B]`
- [ ] Use a linter or a documented manual review `[B]`
- [ ] Apply suitable validation or `try-except` handling `[B]` (*Partly done: app.py has try-except; the notebook has none*)
- [ ] Include a Markdown section with at least two before-and-after improvements `[B+G]` (*Partly done: TESTING.md lists fixes, but without before-and-after code, and not in the notebook*)

| Required for each improvement `[B]` | Improvement 1 | Improvement 2 |
|---|:---:|:---:|
| Original code and issue | ☐ | ☐ |
| Revised code | ☐ | ☐ |
| Rationale: why the change matters | ☐ | ☐ |
| Test/validation of the revised output | ☐ | ☐ |

- [ ] Record testing, e.g. manual check of a small sample, reconciled group counts or compared results `[B]` (*Partly done: done for the dashboard in TESTING.md; not for notebook code*)
- [ ] Evaluate correctness or clarity; claim faster speed only if measured `[B]`
- [ ] Review the Git commits `[B]`
- [ ] Explain the version-control approach `[B]`

### 2.3 Workflow quality
- [x] Structured ETL and exploratory workflow, from raw records to validated analysis `[B]`
- [ ] Reusable functions where suitable `[B]` (*Partly done: app.py has them; the notebook has none*)
- [ ] Explain choices rather than applying every technique `[B]` (*Partly done: the use of the median is explained; most other choices are not*)
- [ ] *(if relevant)* Justify any encoding or hypothesis testing `[B]` (*not applicable so far: neither is used*)
- [ ] *(if relevant)* Additional file formats, APIs, joins or image analysis `[B]` (*not applicable so far: none used*)

### Predictive extension *(optional)* `[B]`
- [ ] Build a simple regression
- [ ] Separate training and test data
- [ ] Compare with a baseline
- [ ] Show predicted versus observed charges
- [ ] Report an error metric such as MAE
- [ ] Explain uncertainty
- [ ] Avoid data leakage

---

## F. Task 2: Streamlit dashboard (2.1, 2.3)

### Build
- [x] Separate `app.py` file `[B+G]`
- [x] Reads the cleaned CSV `[B+G]`
- [ ] Sidebar filter: age group `[G]` (*Partly done: the filter works, but it is on the main page, not in a sidebar*)
- [ ] Sidebar filter: smoking status `[G]` (*Partly done: same as above*)
- [ ] Sidebar filter: region `[G]` (*Partly done: same as above*)
- [x] KPI: total records `[G]`
- [x] KPI: average charge `[G]`
- [x] KPI: median charge `[G]`
- [x] Main charts included and clearly labelled `[B+G]`
- [x] Content answers the business questions `[B]`
- [x] Findings explained for a non-technical audience `[B]`
- [x] Verified AI-assisted narrative shown alongside the relevant charts `[B+G]`
- [x] Empty selections handled without crashing `[B+G]`

### Test
- [x] Test each filter `[B]`
- [x] Test that charts respond correctly to selections `[B]`
- [x] Test with all filters unchecked `[B+G]` (*Note: not in TESTING.md, but checked separately on 28 Dec 2026: a warning shows and nothing crashes*)
- [x] Check that the numbers match the notebook `[B+G]`
- [x] Resolve any errors found `[B]`
- [x] Write up the results as a testing record `[B]`

### Deploy
- [ ] Deploy on Streamlit Community Cloud, linked to the GitHub repository `[G]`
- [ ] Dependencies install successfully in the deployed environment `[B]`
- [ ] Save the live URL `[G]`
- [ ] Test the deployed version, including its filters `[B]`
- [ ] Confirm the assessor can open it `[B]`

---

## G. Task 3: AI use and evaluation (3.1, 3.2, 3.3)

*Location: Jupyter Notebook. The final narrative also goes in the dashboard.*

### 3.1 AI usage log
- [x] Use AI for a genuine task (reviewing cleaning, debugging or improving a chart) `[B+G]`
- [x] Name the AI tool `[B]`
- [ ] Explain why it suits the task `[B]`
- [ ] Record the prompts used `[B+G]` (*Partly done: only one prompt is recorded*)
- [ ] Record the responses/suggestions `[B+G]` (*Partly done: only one summary is recorded, and it is out of date*)
- [ ] Record what was accepted, modified or rejected `[B+G]`
- [ ] Show your own domain judgement in the decisions `[B]`
- [ ] Show where AI influenced the workflow `[B]` (*Partly done: noted in app.py and TESTING.md; not in the notebook*)
- [x] Execute and test the AI-assisted code, and record how `[B]`
- [x] Validate AI claims before including them `[B]`
- [ ] Document attribution and acknowledge the tool `[B]` (*Partly done: done in app.py and TESTING.md; not in the notebook or Word file*)
- [ ] Confirm no private, identifiable or confidential data was uploaded `[B+G]` (*Note: the dataset is public, but there is no statement; you need to confirm this*)

### 3.2 Management storytelling
- [x] Use generative AI to draft or improve a short plain-English narrative `[B+G]`
- [x] Base it on your actual calculations and charts `[B]`
- [ ] Retain the prompt `[B]`
- [ ] Retain the generated draft `[B]`
- [x] Check every number against the Python outputs `[B+G]`
- [x] Check every comparison `[B]`
- [ ] Check every recommendation `[B]` (*Partly done: the numbers are tested; there is no record of checking the recommendations*)
- [ ] Correct unsupported claims and record the revisions `[B]`
- [x] Retain the final revised narrative `[B]`
- [x] Make clear which findings the analysis supports `[B]`
- [x] Distinguish associations from causal explanations `[B]`
- [x] Add the final narrative to the dashboard `[B+G]`

### 3.3 Critical evaluation
- [ ] Evaluate how well the results answer the original questions `[B]` (*Partly done: the findings answer the questions; there is no evaluation of how well*)
- [ ] State whether each question was answered, partly answered or unresolved `[B]` (*Partly done: answers are given, but not a status for each question*)
- [ ] Describe the analysis stages `[B]` (*Partly done: the Word file describes the planned stages*)
- [ ] Justify the key techniques `[B]` (*Partly done: the median is justified; other techniques are not*)
- [x] State explicitly that the data shows association, not cause and effect `[B+G]`
- [x] Discuss data quality `[B]`
- [x] Discuss sample coverage `[B]`
- [x] Discuss missing clinical factors, e.g. medical history `[B+G]`
- [x] Discuss unavailable claim dates `[B+G]`
- [x] Discuss the lack of exact currency confirmation `[G]`
- [x] Discuss group imbalance `[B]`
- [ ] Discuss confounding `[B]` (*Partly done: regions are split by smoking status, but confounding is not explained*)
- [ ] Explain how specific limitations affect the conclusions `[B]` (*Partly done: mentioned in places, such as small groups; not brought together*)
- [ ] Evaluate the limitations of AI `[B]` (*Partly done: the Word file covers the proposed model, not the AI actually used*)
- [x] Compare mean and median, and explain why the median is safer for skewed charges `[G]`
- [ ] Compare your approach with at least one reasonable alternative `[B]`
- [ ] Explain the trade-off `[B]`
- [ ] Record lessons learned `[B]`
- [ ] Record a justified improvement `[B]`
- [ ] Offer a justified alternative or next step `[B]` (*Partly done: the Word file says more data is needed; there is no specific next step*)

---

## H. Task 4: Data management (4.1, 4.2)

*Location: final section of the Word file, with practical evidence in the notebook.*

### 4.1 Source details
- [x] Source and dataset link `[B]`
- [x] Format (CSV) `[B]`
- [ ] Primary or secondary status `[B]`
- [ ] Licence or permission `[B]`
- [ ] Acquisition method and date `[B]` (*Partly done: Kaggle download is stated; the date is missing*)

### 4.1 Data dictionary and lineage
- [x] Table listing every column `[B+G]` (*Note: in the notebook; also needed in the Word file*)
- [x] Data type of each column `[B+G]`
- [x] Meaning of each column `[B+G]`
- [ ] Units of each column, where confirmed `[B+G]` (*Partly done: no units column*)
- [ ] Include created fields such as the age band *(recommended)*
- [ ] Lineage: Raw CSV → Cleaning → Cleaned CSV → Streamlit dashboard `[B+G]`

### 4.1 Cleaning, storage and processing
- [x] Profile completeness, validity, consistency and repeated rows `[B]`
- [x] Show before-and-after counts `[B]`
- [ ] Include a change record `[B]`
- [ ] Show validation of the cleaned output `[B]` (*Partly done: shape and types only*)
- [ ] Explain whether each technique improved reliability `[B]`
- [ ] Explain that matching rows may be different people because there is no patient ID `[B+G]` (*Partly done: the notebook raises this, then rejects it*)
- [ ] Explain the storage approach `[B]`
- [ ] Compare CSV with a relational database such as PostgreSQL `[B+G]`
- [ ] Apply proportionate error handling in the ETL `[B]` (*Partly done: in app.py only*)
- [ ] Apply repeatable quality checks in the ETL `[B]` (*Partly done: the checks can be rerun, but there are no pass/fail rules*)

### 4.2 Six data quality dimensions
For each, record a measurable check or explain what cannot be verified `[B+G]`.

- [ ] Completeness (*Partly done: checked in the notebook (0 missing); not written up*)
- [ ] Consistency (*Partly done: checked in the notebook; not written up*)
- [ ] Accuracy (*Partly done: the Word file says accuracy is unverified; not written up under Task 4*)
- [ ] Timeliness
- [ ] Uniqueness (*Partly done: checked in the notebook (1 matching row); not written up*)
- [ ] Validity (*Partly done: ranges checked in the notebook; not written up*)
- [ ] Set justified validation rules or thresholds `[B]`
- [ ] Document the action taken when a check fails `[B]`

### 4.2 Justification of methods
- [ ] Justify the cleaning methods against alternatives `[B]`
- [ ] Justify the storage method against alternatives `[B]`
- [ ] Justify the processing methods against alternatives `[B]`
- [ ] Explain the reproducible quality controls `[B]`
- [ ] Document assumptions `[B]`
- [ ] Link the reasons to this dataset specifically `[B]`

### 4.2 Privacy, ethics and standards
- [ ] Explain why a public Kaggle dataset still needs ethical care `[G]` (*Partly done: the Word file covers sensitive data in general, not this public dataset*)
- [ ] Explain why public availability does not mean unrestricted reuse `[B]`
- [x] Privacy `[B]`
- [x] Security `[B]`
- [ ] Data minimisation `[B]`
- [x] Access control, including restricting sensitive material `[B]`
- [ ] Secure sharing `[B]`
- [ ] Retention `[B]`
- [ ] Discuss HIPAA and/or GDPR and whether they apply to this dataset `[B+G]`
- [x] Discuss bias `[B]`
- [x] Explain the limits on using findings for individual insurance decisions, e.g. denying coverage `[B+G]`

---

## I. GitHub repository

- [ ] Includes the executed notebook `[B]`
- [ ] Includes `app.py` `[B]`
- [ ] Includes `README.md` `[B]`
- [ ] Includes `requirements.txt` `[B]`
- [ ] Includes raw and cleaned data where permitted `[B]`
- [ ] Frequent commits with meaningful messages `[B+G]`
- [ ] A separate, well-defined commit for each feature or fix `[B]`
- [ ] Relative file paths only `[B]` (*Partly done: true for analysis.ipynb and app.py; Health_care_Insurance-2.ipynb has absolute paths*)
- [ ] No confidential information or credentials `[B]`
- [ ] Charts and notebook outputs readable when viewed on GitHub `[B]`
- [ ] Assessor can access the repository and its history `[B]`

---

## J. README.md

All required by the brief `[B]`.

- [ ] Project purpose
- [ ] Business questions
- [ ] Dataset source and link
- [ ] Dataset permissions/licence
- [ ] Folder structure
- [ ] Setup instructions
- [ ] Running instructions
- [ ] Findings
- [ ] Limitations
- [ ] References
- [ ] AI acknowledgements
- [ ] GitHub repository URL
- [ ] Deployed dashboard URL
- [ ] Signposts to the assessment explanations (here or in the notebook)

---

## K. requirements.txt

- [x] Lists the packages needed for the notebook `[B]`
- [x] Lists the packages needed for the dashboard, including Streamlit `[B]`
- [x] Lists the libraries actually used `[B]`
- [x] Compatible versions given where appropriate `[B]`

---

## L. Final checks and submission

### Notebook
- [x] Contains executable code, visible outputs and Markdown explanations `[B]`
- [ ] Covers the business context and questions `[B]` (*Partly done: the questions are there; the business context is not*)
- [ ] Covers findings and conclusions `[B]` (*Partly done: findings are there; there is no conclusion*)
- [ ] Covers data-management justifications `[B]`
- [ ] Evidence labelled against Tasks 1–4 and criteria 1.1–4.2 `[B]`
- [ ] Restart the kernel and run all cells in order `[B+G]` (*Partly done: all cells ran in order without errors in a test copy; the saved notebook still has out-of-order cell numbers*)
- [x] No errors `[B+G]`
- [x] Saved with all outputs visible `[B+G]`
- [x] Calculations, charts and written findings agree `[B]` (*Note: but the "BMI of 30 or more" smoker medians and the smoker-by-age-band claim have no code shown in the notebook*)
- [x] File paths work within the project folder `[B]`

### Evidence for every criterion `[B]`
- [ ] 1.1 Applications of data analytics (*Partly done: content is complete; references are missing*)
- [x] 1.2 How analytics and AI address challenges or opportunities
- [ ] 2.1 Python and data science tools (*Partly done: the main work is done; see the open items in section E*)
- [ ] 2.2 Code review and evaluation
- [ ] 2.3 Coding techniques and tools (*Partly done: the workflow is there; see the open items in section E*)
- [ ] 3.1 AI tools in the workflow (*Partly done: AI was used; the record is thin*)
- [ ] 3.2 Generative AI for storytelling (*Partly done: the narrative is done; the prompt and draft are missing*)
- [ ] 3.3 Outcomes, limitations and alternatives (*Partly done: some limitations are covered; the evaluation is missing*)
- [ ] 4.1 Collecting, cleaning, storing and processing data (*Partly done: checks and dictionary are done; the rest is missing*)
- [ ] 4.2 Justified best practices

### Attribution and understanding
- [ ] Credit external code `[B]`
- [x] Credit the dataset `[B]`
- [ ] Reference external sources `[B]`
- [ ] Acknowledge AI assistance `[B]` (*Partly done: in the dashboard and TESTING.md only*)
- [ ] Be able to explain all code and conclusions yourself `[B]`

### Submit
- [ ] Word file (Tasks 1 and 4, dashboard URL at the start) `[G]`
- [ ] Executed notebook `[B+G]`
- [ ] GitHub repository URL `[B]`
- [ ] Deployed dashboard URL `[B+G]`
- [ ] Submitted through the college's designated channel/portal `[B+G]`

---

## M. Things to avoid

- [x] No high charges deleted just because they are high `[B+G]`
- [x] No invented cleaning problems `[B+G]`
- [ ] No matching rows automatically deleted as duplicates `[B+G]` (*Note: one matching row was removed, leaving 1,337 of 1,338*)
- [x] No category codes treated as continuous values in a correlation matrix `[B]`
- [x] No precise location map without coordinates or boundaries `[B]`
- [x] No describing charges as premiums `[B]`
- [x] No claims of causation `[B+G]`
- [x] No unmeasured claims of improved speed `[B]`
- [ ] No assumption that every named standard applies to this dataset `[B]`
