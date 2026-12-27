# Supplier quotes and data privacy

**Can you turn a $658 order into a $623 order by paying more for paper?**

Try the three demos below. A quote is a supplier’s offer to sell goods at a given price. All names, prices and orders are made up. No sign-in or uploads.

[![Try demo quotes. Compare prices and delivery fees for paper, tape and labels.](Screenshots/demo-supplier.png)](https://aymanazad600.github.io/Dynamic-Website-Scraper/supplier/)

[![Try quote masking. Compare a buyer’s original quote with the coded copy a colleague sees.](Screenshots/demo-masking.png)](https://aymanazad600.github.io/Dynamic-Website-Scraper/masking/)

[![Try the data demo. Encrypt a copy of 10,000 fictional orders, mask records and estimate delivery delays locally.](Screenshots/demo-privacy.png)](https://aymanazad600.github.io/Dynamic-Website-Scraper/privacy/)

[Request a private trial](https://www.linkedin.com/in/ayman-azad-analytics/) · [Compare Kaggle datasets](https://aymanazad600.github.io/Dynamic-Website-Scraper/)

## How the privacy demo works

1. **Encrypt a copy.** Lock 10,000 orders in your browser. Unlock them with a temporary key and verify every row.
2. **Mask the records.** Replace supplier and product names with codes. Remove eight fields, including prices, emails and addresses.
3. **Estimate a delay.** A local model uses only the deadline, route length and stock level to make a prediction. Historical delivery outcomes help it learn.

The model uses readable inputs on your device. It sends no order data to an outside AI service. Masked records can still reveal patterns, so share only what a reviewer needs.

## For purchasing teams

The private pilot compares prices from a spreadsheet saved as a CSV file. It checks stock, deadlines and minimum quantities, then adds delivery fees once per supplier. The buyer reviews the order before purchasing.

<details>
<summary><strong>See the solution for five-day delivery</strong></summary>

| Sample order | Lowest unit prices | Lowest delivered cost |
| :--- | ---: | ---: |
| Goods | $578 | $598 |
| Freight | $80 | $25 |
| **Total** | **$658** | **$623** |

*Illustrative CAD figures for three products and three suppliers. Paying $20 more for goods reduced freight by $55. Actual results depend on the quotes.*

</details>

### Confidential quotes stay with your team

The private quote tool works offline. Its optional masking tool keeps prices visible so buyers can check costs. Store the list that links codes to names separately. Encryption and delay estimates are demonstrations on fictional data only.

**Interested in a trial?** [Message Ayman Azad on LinkedIn](https://www.linkedin.com/in/ayman-azad-analytics/) with your purchasing question. We can start with fictional quotes. Please keep confidential files out of messages and GitHub issues.

## The comparison

### How I used the public selector

**20 Kaggle datasets. One exact match.** All 20 originally scored 9/10. Only result 19 listed the four field names I needed for my [bank churn analysis](https://github.com/aymanazad600/bank-customer-churn-risk-analysis).

| Search result | Departure field | What I found |
| :--- | :--- | :--- |
| 1 · Gaurav Topre | `churn` | Different names and no complaint count |
| 2 · Saurabh Badole | `Exited` | Product count present, complaint count missing |
| 19 · Sandile Desmond Mfazi | `Churn Flag` | All four names matched |

I verified the [source file](https://www.kaggle.com/datasets/sandiledesmondmfazi/bank-customer-churn) against the cleaned bank data. All **115,640 customer IDs** matched on departure status, credit score, product count and complaint count.

[Compare the 20 saved results →](https://aymanazad600.github.io/Dynamic-Website-Scraper/#compare)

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

[Back to top ↑](#supplier-quotes-and-data-privacy) · [All projects](https://github.com/aymanazad600)
