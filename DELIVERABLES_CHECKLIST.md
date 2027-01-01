# Deliverables Checklist: Healthcare Insurance Cost Analysis

Level 4 Diploma in Data Analytics with AI, Unit 1, Assignment 1. All pass criteria from 1.1 to 4.2 must be achieved.

**Source tags:** `[B]` = Assignment brief, `[G]` = Assessment guidance, `[B+G]` = both.
Items marked *(optional)* or *(if relevant)* are not required to pass.

**Status on 28 December 2026:** 270 items are done, 32 are still to do and 9 optional items are cancelled. What is left is GitHub, deployment, the two links, and checks that only the author can make.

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

- [x] Word file containing Task 1 and Task 4 `[G]`
- [ ] Live dashboard URL at the start of the Word file `[G]` (*To do: placeholder is ready in the Word file*)
- [x] Executed Jupyter Notebook (`.ipynb`) with all outputs visible `[B+G]`
- [x] Streamlit application code (`app.py`) `[B+G]`
- [ ] Deployed, working Streamlit dashboard URL `[B+G]` (*To do on the other computer*)
- [x] Dashboard testing record `[B]`
- [ ] GitHub repository, accessible to the assessor, with commit history `[B+G]` (*To do on the other computer*)
- [x] `README.md` `[B]`
- [x] `requirements.txt` `[B]`
- [x] Unchanged raw CSV in `data/raw/` `[B+G]`
- [x] Cleaned CSV in `data/cleaned/` `[B+G]` (if the licence does not permit sharing it, explain how to download and prepare it `[B]`)
- [x] AI-use record: prompts, responses, decisions `[B+G]`
- [x] Management narrative record: prompt, draft, checks, final version `[B]`
- [x] Data dictionary and data lineage `[B+G]`
- [x] References and AI acknowledgement `[B]`

---

## B. Where the two documents differ

- [x] **Location of Tasks 1 and 4.** The guidance puts them in the Word file. The brief wants the notebook to cover the business context, questions and data-management justifications, labelled against Tasks 1–4. Safest: full write-up in Word, plus labelled summaries in the notebook.
- [x] **Number of charts.** The brief says normally at least two plot types; the guidance says at least four charts. Aim for the four named charts.
- [x] **Filters.** The brief gives age group, smoking status or region as examples; the guidance asks for all three. Include all three.
- [ ] **Final submission list.** The guidance lists only the Word file, notebook and dashboard URL. The brief also requires the GitHub URL, README, `requirements.txt` and testing record. Submit everything. (*To do: all files are ready; the two links are still needed*)
- [ ] **Deadline and assessor.** Both are blank in the brief. Confirm them, and the submission channel, with the college. (*To do: ask the college*)

---

## C. Setup and data download

### Dataset
- [x] Download the CSV from https://www.kaggle.com/datasets/willianoliveiragibin/healthcare-insurance `[B+G]`
- [x] Record the exact file name `[B+G]`
- [x] Record the download/access date `[B+G]`
- [x] Record the dataset description `[B+G]`
- [x] Record the licence or permission shown at download `[B+G]`
- [x] Confirm the actual fields from the file `[B]`
- [x] Confirm the actual record count from the file `[B]`
- [x] Confirm the currency and coverage, or state that they cannot be confirmed `[B]`

### Project structure
- [x] `data/raw/` folder `[G]`
- [x] `data/cleaned/` folder `[G]`
- [x] Notebook kept separate from the data `[B+G]`
- [x] `app.py` for the dashboard `[B+G]`
- [ ] Create the GitHub repository `[B+G]` (*To do on the other computer*)

### Environment
- [x] Document a reproducible Python environment `[B]`
- [x] Document package installation with `pip` `[B]`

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

- [x] Distinguish researched applications from findings produced by this dataset `[B]`
- [x] Distinguish applications needing extra data from analyses possible with this CSV `[B]`
- [x] Show breadth beyond listing techniques `[B]`
- [x] Support the section with research and cited references `[B]`

### 1.2 Problem, questions and AI role
- [x] Define the specific planning problem or opportunity `[B+G]`
- [x] Identify the intended audience (non-technical managers) `[B]`
- [x] Identify stakeholder needs `[B]`
- [x] Select two or three questions the CSV can answer `[B+G]`. Suggested ones:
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
- [x] Connect the problem, questions, data and intended decisions `[B]`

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
- [x] Justify keeping or removing any repeated rows `[B]`
- [x] Check for inconsistent categories and typos `[B+G]`
- [x] Check for incorrect data types `[B]`
- [x] Check for implausible values `[B]`
- [x] Check for outliers `[B+G]`
- [x] Keep valid high charges and explain why `[B+G]`
- [x] Explain each cleaning decision `[B]`
- [x] Create a useful new field, such as age bands (e.g. 18–29, 30–44, 45–59, 60+) `[B+G]`
- [x] Define and justify the new field `[B]`
- [x] Show appropriate data-type handling `[B]`
- [x] Preserve readable category labels `[B]`
- [x] Encode categories only where a calculation or model needs it `[B]`
- [x] Explain when imputation or encoding is unnecessary `[B]`

### Load
- [x] Keep a clearly named cleaned DataFrame `[B]`
- [x] Save the cleaned CSV to `data/cleaned/` `[B+G]`
- [x] Reload the cleaned CSV `[B+G]`
- [x] Validate types, counts and important summaries after reloading `[B]`
- [x] Keep a record of changes and exclusions `[B]`

### Calculations
- [x] Demonstrate pandas indexing/selection `[B]`
- [x] Demonstrate filtering `[B]`
- [x] Demonstrate `groupby` and aggregation `[B+G]`
- [x] Demonstrate relevant NumPy operations `[B+G]`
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
- [x] Every chart has a written interpretation `[B]`
- [x] Every chart connects to a business question `[B]`
- [x] State that correlation does not prove causation `[B+G]`

### 2.2 Code review and improvements
- [x] Review data-selection expressions `[B]`
- [x] Review calculations `[B]`
- [x] Review transformation steps `[B]`
- [x] Review plotting code `[B]`
- [x] Review readability and meaningful variable names `[B]`
- [x] Review PEP8 conventions `[B]`
- [x] Review comments or docstrings `[B]`
- [x] Review reusable functions and repeated code `[B]`
- [x] Use a linter or a documented manual review `[B]`
- [x] Apply suitable validation or `try-except` handling `[B]`
- [x] Include a Markdown section with at least two before-and-after improvements `[B+G]`

| Required for each improvement `[B]` | Improvement 1 | Improvement 2 |
|---|:---:|:---:|
| Original code and issue | ☑ | ☑ |
| Revised code | ☑ | ☑ |
| Rationale: why the change matters | ☑ | ☑ |
| Test/validation of the revised output | ☑ | ☑ |

- [x] Record testing, e.g. manual check of a small sample, reconciled group counts or compared results `[B]`
- [x] Evaluate correctness or clarity; claim faster speed only if measured `[B]`
- [ ] Review the Git commits `[B]` (*To do on the other computer*)
- [ ] Explain the version-control approach `[B]` (*To do: placeholder is ready at the end of the notebook's code review*)

### 2.3 Workflow quality
- [x] Structured ETL and exploratory workflow, from raw records to validated analysis `[B]`
- [x] Reusable functions where suitable `[B]`
- [x] Explain choices rather than applying every technique `[B]`
- ~~*(if relevant)* Justify any encoding or hypothesis testing `[B]`~~ **Cancelled:** optional, not being done
- ~~*(if relevant)* Additional file formats, APIs, joins or image analysis `[B]`~~ **Cancelled:** optional, not being done

### Predictive extension *(optional)* `[B]`
- ~~Build a simple regression~~ **Cancelled:** optional, not being done
- ~~Separate training and test data~~ **Cancelled:** optional, not being done
- ~~Compare with a baseline~~ **Cancelled:** optional, not being done
- ~~Show predicted versus observed charges~~ **Cancelled:** optional, not being done
- ~~Report an error metric such as MAE~~ **Cancelled:** optional, not being done
- ~~Explain uncertainty~~ **Cancelled:** optional, not being done
- ~~Avoid data leakage~~ **Cancelled:** optional, not being done

---

## F. Task 2: Streamlit dashboard (2.1, 2.3)

### Build
- [x] Separate `app.py` file `[B+G]`
- [x] Reads the cleaned CSV `[B+G]`
- [x] Sidebar filter: age group `[G]`
- [x] Sidebar filter: smoking status `[G]`
- [x] Sidebar filter: region `[G]`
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
- [x] Test with all filters unchecked `[B+G]`
- [x] Check that the numbers match the notebook `[B+G]`
- [x] Resolve any errors found `[B]`
- [x] Write up the results as a testing record `[B]`

### Deploy
- [ ] Deploy on Streamlit Community Cloud, linked to the GitHub repository `[G]` (*To do on the other computer*)
- [ ] Dependencies install successfully in the deployed environment `[B]` (*To do on the other computer*)
- [ ] Save the live URL `[G]` (*To do on the other computer*)
- [ ] Test the deployed version, including its filters `[B]` (*To do on the other computer*)
- [ ] Confirm the assessor can open it `[B]` (*To do on the other computer*)

---

## G. Task 3: AI use and evaluation (3.1, 3.2, 3.3)

*Location: Jupyter Notebook. The final narrative also goes in the dashboard.*

### 3.1 AI usage log
- [x] Use AI for a genuine task (reviewing cleaning, debugging or improving a chart) `[B+G]`
- [x] Name the AI tool `[B]`
- [x] Explain why it suits the task `[B]`
- [x] Record the prompts used `[B+G]`
- [x] Record the responses/suggestions `[B+G]`
- [x] Record what was accepted, modified or rejected `[B+G]`
- [x] Show your own domain judgement in the decisions `[B]`
- [x] Show where AI influenced the workflow `[B]`
- [x] Execute and test the AI-assisted code, and record how `[B]`
- [x] Validate AI claims before including them `[B]`
- [x] Document attribution and acknowledge the tool `[B]`
- [x] Confirm no private, identifiable or confidential data was uploaded `[B+G]`

### 3.2 Management storytelling
- [x] Use generative AI to draft or improve a short plain-English narrative `[B+G]`
- [x] Base it on your actual calculations and charts `[B]`
- [x] Retain the prompt `[B]`
- [x] Retain the generated draft `[B]`
- [x] Check every number against the Python outputs `[B+G]`
- [x] Check every comparison `[B]`
- [x] Check every recommendation `[B]`
- [x] Correct unsupported claims and record the revisions `[B]`
- [x] Retain the final revised narrative `[B]`
- [x] Make clear which findings the analysis supports `[B]`
- [x] Distinguish associations from causal explanations `[B]`
- [x] Add the final narrative to the dashboard `[B+G]`

### 3.3 Critical evaluation
- [x] Evaluate how well the results answer the original questions `[B]`
- [x] State whether each question was answered, partly answered or unresolved `[B]`
- [x] Describe the analysis stages `[B]`
- [x] Justify the key techniques `[B]`
- [x] State explicitly that the data shows association, not cause and effect `[B+G]`
- [x] Discuss data quality `[B]`
- [x] Discuss sample coverage `[B]`
- [x] Discuss missing clinical factors, e.g. medical history `[B+G]`
- [x] Discuss unavailable claim dates `[B+G]`
- [x] Discuss the lack of exact currency confirmation `[G]`
- [x] Discuss group imbalance `[B]`
- [x] Discuss confounding `[B]`
- [x] Explain how specific limitations affect the conclusions `[B]`
- [x] Evaluate the limitations of AI `[B]`
- [x] Compare mean and median, and explain why the median is safer for skewed charges `[G]`
- [x] Compare your approach with at least one reasonable alternative `[B]`
- [x] Explain the trade-off `[B]`
- [x] Record lessons learned `[B]`
- [x] Record a justified improvement `[B]`
- [x] Offer a justified alternative or next step `[B]`

---

## H. Task 4: Data management (4.1, 4.2)

*Location: final section of the Word file, with practical evidence in the notebook.*

### 4.1 Source details
- [x] Source and dataset link `[B]`
- [x] Format (CSV) `[B]`
- [x] Primary or secondary status `[B]`
- [x] Licence or permission `[B]`
- [x] Acquisition method and date `[B]`

### 4.1 Data dictionary and lineage
- [x] Table listing every column `[B+G]`
- [x] Data type of each column `[B+G]`
- [x] Meaning of each column `[B+G]`
- [x] Units of each column, where confirmed `[B+G]`
- [x] Include created fields such as the age band *(recommended)*
- [x] Lineage: Raw CSV → Cleaning → Cleaned CSV → Streamlit dashboard `[B+G]`

### 4.1 Cleaning, storage and processing
- [x] Profile completeness, validity, consistency and repeated rows `[B]`
- [x] Show before-and-after counts `[B]`
- [x] Include a change record `[B]`
- [x] Show validation of the cleaned output `[B]`
- [x] Explain whether each technique improved reliability `[B]`
- [x] Explain that matching rows may be different people because there is no patient ID `[B+G]`
- [x] Explain the storage approach `[B]`
- [x] Compare CSV with a relational database such as PostgreSQL `[B+G]`
- [x] Apply proportionate error handling in the ETL `[B]`
- [x] Apply repeatable quality checks in the ETL `[B]`

### 4.2 Six data quality dimensions
For each, record a measurable check or explain what cannot be verified `[B+G]`.

- [x] Completeness
- [x] Consistency
- [x] Accuracy
- [x] Timeliness
- [x] Uniqueness
- [x] Validity
- [x] Set justified validation rules or thresholds `[B]`
- [x] Document the action taken when a check fails `[B]`

### 4.2 Justification of methods
- [x] Justify the cleaning methods against alternatives `[B]`
- [x] Justify the storage method against alternatives `[B]`
- [x] Justify the processing methods against alternatives `[B]`
- [x] Explain the reproducible quality controls `[B]`
- [x] Document assumptions `[B]`
- [x] Link the reasons to this dataset specifically `[B]`

### 4.2 Privacy, ethics and standards
- [x] Explain why a public Kaggle dataset still needs ethical care `[G]`
- [x] Explain why public availability does not mean unrestricted reuse `[B]`
- [x] Privacy `[B]`
- [x] Security `[B]`
- [x] Data minimisation `[B]`
- [x] Access control, including restricting sensitive material `[B]`
- [x] Secure sharing `[B]`
- [x] Retention `[B]`
- [x] Discuss HIPAA and/or GDPR and whether they apply to this dataset `[B+G]`
- [x] Discuss bias `[B]`
- [x] Explain the limits on using findings for individual insurance decisions, e.g. denying coverage `[B+G]`

---

## I. GitHub repository

- [ ] Includes the executed notebook `[B]` (*To do on the other computer*)
- [ ] Includes `app.py` `[B]` (*To do on the other computer*)
- [ ] Includes `README.md` `[B]` (*To do on the other computer*)
- [ ] Includes `requirements.txt` `[B]` (*To do on the other computer*)
- [ ] Includes raw and cleaned data where permitted `[B]` (*To do on the other computer*)
- [ ] Frequent commits with meaningful messages `[B+G]` (*To do on the other computer*)
- [ ] A separate, well-defined commit for each feature or fix `[B]` (*To do on the other computer*)
- [x] Relative file paths only `[B]`
- [ ] No confidential information or credentials `[B]` (*To do on the other computer*)
- [ ] Charts and notebook outputs readable when viewed on GitHub `[B]` (*To do on the other computer*)
- [ ] Assessor can access the repository and its history `[B]` (*To do on the other computer*)

---

## J. README.md

All required by the brief `[B]`.

- [x] Project purpose
- [x] Business questions
- [x] Dataset source and link
- [x] Dataset permissions/licence
- [x] Folder structure
- [x] Setup instructions
- [x] Running instructions
- [x] Findings
- [x] Limitations
- [x] References
- [x] AI acknowledgements
- [ ] GitHub repository URL (*To do on the other computer*)
- [ ] Deployed dashboard URL (*To do on the other computer*)
- [x] Signposts to the assessment explanations (here or in the notebook)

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
- [x] Covers the business context and questions `[B]`
- [x] Covers findings and conclusions `[B]`
- [x] Covers data-management justifications `[B]`
- [x] Evidence labelled against Tasks 1–4 and criteria 1.1–4.2 `[B]`
- [x] Restart the kernel and run all cells in order `[B+G]`
- [x] No errors `[B+G]`
- [x] Saved with all outputs visible `[B+G]`
- [x] Calculations, charts and written findings agree `[B]`
- [x] File paths work within the project folder `[B]`

### Evidence for every criterion `[B]`
- [x] 1.1 Applications of data analytics
- [x] 1.2 How analytics and AI address challenges or opportunities
- [x] 2.1 Python and data science tools
- [ ] 2.2 Code review and evaluation (*To do: only the Git part is left*)
- [x] 2.3 Coding techniques and tools
- [x] 3.1 AI tools in the workflow
- [x] 3.2 Generative AI for storytelling
- [x] 3.3 Outcomes, limitations and alternatives
- [x] 4.1 Collecting, cleaning, storing and processing data
- [x] 4.2 Justified best practices

### Attribution and understanding
- [x] Credit external code `[B]`
- [x] Credit the dataset `[B]`
- [x] Reference external sources `[B]`
- [x] Acknowledge AI assistance `[B]`
- [ ] Be able to explain all code and conclusions yourself `[B]` (*To do: only the author can confirm this*)

### Submit
- [ ] Word file (Tasks 1 and 4, dashboard URL at the start) `[G]` (*To do on the other computer*)
- [ ] Executed notebook `[B+G]` (*To do on the other computer*)
- [ ] GitHub repository URL `[B]` (*To do on the other computer*)
- [ ] Deployed dashboard URL `[B+G]` (*To do on the other computer*)
- [ ] Submitted through the college's designated channel/portal `[B+G]` (*To do on the other computer*)

---

## M. Things to avoid

- [x] No high charges deleted just because they are high `[B+G]`
- [x] No invented cleaning problems `[B+G]`
- [x] No matching rows automatically deleted as duplicates `[B+G]`
- [x] No category codes treated as continuous values in a correlation matrix `[B]`
- [x] No precise location map without coordinates or boundaries `[B]`
- [x] No describing charges as premiums `[B]`
- [x] No claims of causation `[B+G]`
- [x] No unmeasured claims of improved speed `[B]`
- [x] No assumption that every named standard applies to this dataset `[B]`
