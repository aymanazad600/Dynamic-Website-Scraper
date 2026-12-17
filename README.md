# Kaggle dataset selector

I wanted to compare bank churn datasets without opening every search result and copying file details into a spreadsheet. I built a Python tool that turns a Kaggle search into an Excel shortlist.

**[See the spreadsheet](Screenshots/Excel%20Output.png)** · [Download the example workbook](output/kaggle_dataset_selector.xlsx) · [Read the Python code](agent.py)

## From a search to a shortlist

The [example search](Screenshots/Search%20Page%20Bank%20Customer%20Churn%20Dataset.png) produced a workbook with **20 results**. I can compare sources, inspect available column names and check licence details before choosing a dataset.

![An Excel sheet comparing the titles, sources, dates, downloads and fields of candidate churn datasets.](Screenshots/Excel%20Output.png)

1. **Collect results.** Playwright reads the visible Kaggle search results. The Kaggle API provides additional metadata when available and can supply results if the page returns none.
2. **Check suitability.** The tool looks for useful fields, licence information and other signals. With dataset downloads enabled, it can inspect file headers and suggest a possible target column.
3. **Export to Excel.** Each row includes the source link, available metadata, a fit score and notes about missing information.

The score is a sorting aid. A dataset with complete metadata can still have unsuitable labels or licensing restrictions. I check the source before using it.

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

[See my bank churn analysis](https://github.com/aymanazad600/bank-customer-churn-risk-analysis) · [More projects by Ayman Azad](https://github.com/aymanazad600)
