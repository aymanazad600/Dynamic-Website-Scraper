# Kaggle dataset selector

**Two bank churn datasets scored 9 out of 10. One used `churn` for the outcome. The other used `Exited`.** I built a Python tool that brings the file structure, source and possible target column into one Excel workbook so I can compare datasets before writing an analysis.

[Example workbook](output/kaggle_dataset_selector.xlsx) · [Python source](agent.py)

## The search

Several results for “Bank Customer Churn Dataset” shared the same title. A title alone gave me no way to tell whether my analysis could use the same columns.

![Kaggle results for bank customer churn, with similar dataset titles from different authors.](Screenshots/Search%20Page%20Bank%20Customer%20Churn%20Dataset.png)

*Figure 1. The search page identifies authors and download counts. The file headers answer a different question.*

## The comparison

Playwright reads the visible results. The Kaggle API fills in available metadata and can supply results if the page returns none. With downloads enabled, the tool checks file headers and suggests a target column.

![Excel output showing candidate datasets, links, authors, download counts and column names.](Screenshots/Excel%20Output.png)

*Figure 2. The saved workbook contains 20 results. The table below compares the first two entries.*

| Source | Columns | Suggested target | Fit score |
| :--- | ---: | :--- | ---: |
| Gaurav Topre | 12 | `churn` | 9/10 |
| Saurabh Badole | 14 | `Exited` | 9/10 |

The tied scores put both files on the shortlist. The headers showed where my import code would need to change. I still check the source documentation to confirm what each label means and whether the licence permits the intended use.

<details>
<summary><strong>Run a search locally</strong></summary>

From the repository root, use a Python virtual environment and run the following commands.

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
python agent.py --query "Bank Customer Churn Dataset" --max 10 --no-download
```

This example requests up to ten results and skips dataset downloads. The script writes to `output/kaggle_dataset_selector.xlsx`, replacing the example workbook in your local copy. Save a copy first if you need the original.

- Use `--url` for a Kaggle search URL. Without command-line input, the script reads the first non-comment entry in [urls.txt](urls.txt).
- For richer metadata, configure Kaggle API credentials locally. Keep credentials outside the repository.
- Remove `--no-download` only when you want the tool to inspect available dataset files. Results depend on Kaggle access and the current search page.
- If a search fails, check the metadata notes in the workbook. A file can contain an error row instead of results.
</details>

[Bank churn analysis](https://github.com/aymanazad600/bank-customer-churn-risk-analysis) · [Ayman Azad · All projects](https://github.com/aymanazad600)
