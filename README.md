# Dataset scraper and analyzer

I built a Python tool that searches Kaggle for public datasets, checks what each file contains and puts the results in Excel. A separate masking tool removes personal details before analysis.

**Can we find out whether customers who complained were more likely to leave a bank, without knowing who they were?** Here’s how the two tools help.

## 1. Find the right dataset

For my [bank customer analysis](https://github.com/aymanazad600/bank-customer-churn-risk-analysis), I needed four things about each customer — their credit score, the number of products they used, how many complaints they made and whether they left.

The scraper checked **20 Kaggle results**. Only **one** listed all four column names. I could start with that file instead of opening every spreadsheet by hand.

[Compare the 20 saved search results →](https://aymanazad600.github.io/Dynamic-Website-Scraper/?v=bank#compare)

## 2. Analyze the data without customer names

The demo uses **10,000 fictional customers**. It replaces each name with a code and removes contact details. The analyzer gets just two answers for each person. Did they complain? Did they leave?

[![Try the analysis. See an original customer record, the masked copy and what reaches the analyzer.](Screenshots/masked-bank.svg)](https://aymanazad600.github.io/Dynamic-Website-Scraper/privacy/?v=bank-data)

Select **Analyze 10,000 masked records** to compare the percentage who left in each group. You can also preview a request for an AI summary that contains only group totals. The demo runs in your browser and sends nothing to an AI service.

## How I checked the results

<details>
<summary><strong>Which file matched the bank report?</strong></summary>

| Search result | Column showing whether a customer left | What I found |
| :--- | :--- | :--- |
| 1 · Gaurav Topre | `churn` | No complaint count |
| 2 · Saurabh Badole | `Exited` | Product count present, complaint count missing |
| 19 · Sandile Desmond Mfazi | `Churn Flag` | All four names matched |

I checked the [original dataset](https://www.kaggle.com/datasets/sandiledesmondmfazi/bank-customer-churn) against the cleaned file used in my bank report. All four values matched for **115,640 customer IDs**.

</details>

<details>
<summary><strong>See the original search and Excel output</strong></summary>

![Kaggle search results for bank customer churn](Screenshots/Search%20Page%20Bank%20Customer%20Churn%20Dataset.png)

![Original Excel comparison of search results and file headers](Screenshots/Excel%20Output.png)

The [original workbook](output/kaggle_dataset_selector.xlsx) preserves the first run. It counted 231,280 text lines in result 19. Multiline fields explain the difference. The updated reader counts CSV records.

</details>

<details>
<summary><strong>Run the public Python selector</strong></summary>

Playwright reads visible Kaggle results. The Kaggle API adds metadata and downloads available files. Use public search terms only. This online tool is separate from the offline supplier pilot.

From a fresh clone, create a Python virtual environment and run the following.

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m unittest -v
python agent.py --query "Bank Customer Churn Dataset" --max 20 --require "Churn Flag,Credit Score,NumOfProducts,NumComplaints"
```

Configure Kaggle credentials locally for downloads. Check dataset permissions first. Keep credentials out of Git. Use `--no-download` for metadata only. Running the script replaces the local example workbook.

The [updated selector](agent.py) checks up to eight files per dataset individually. **Exact** means every required name appears in a single file. **Review** means an alternative name needs confirmation. **Missing** means the best readable file lacks a required field. The browser demo uses previously saved headers. Always confirm field meanings and licence terms.

</details>

<details>
<summary><strong>Separate business example · Comparing supplier quotes</strong></summary>

[Compare supplier prices](https://aymanazad600.github.io/Dynamic-Website-Scraper/supplier/) or [see how to hide supplier names](https://aymanazad600.github.io/Dynamic-Website-Scraper/masking/). The offline purchasing tool checks stock, delivery fees and deadlines before a buyer places an order.

[Request a private purchasing trial on LinkedIn](https://www.linkedin.com/in/ayman-azad-analytics/). Please describe your workflow without sending confidential files.

</details>

[Back to top ↑](#dataset-scraper-and-analyzer) · [All projects](https://github.com/aymanazad600)
