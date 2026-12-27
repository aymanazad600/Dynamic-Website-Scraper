# Dataset selector and supplier quote review

**Can you get a $658 order under a $650 budget?**

Pick suppliers for a fictional order, then see how a colleague can check the prices without seeing supplier names.

| Try a demo | What you’ll learn |
| :--- | :--- |
| **[Compare supplier quotes](https://aymanazad600.github.io/Dynamic-Website-Scraper/supplier/)** | Change the deadline and budget. See when a higher unit price saves money on shipping. |
| **[Mask a confidential quote](https://aymanazad600.github.io/Dynamic-Website-Scraper/masking/)** | Compare the original and coded copies. See which details disappear and which numbers stay visible. |

Choose office supplies, a café opening or a warehouse restock. All examples are fictional. **No sign-in or uploads.**

[Request a private trial](https://www.linkedin.com/in/ayman-azad-analytics/) · [Compare Kaggle datasets](https://aymanazad600.github.io/Dynamic-Website-Scraper/)

## For purchasing teams

The private pilot compares a combined CSV of supplier quotes. It flags unavailable items, checks minimum quantities and adds shipping once per supplier. Buyers can review the proposed order and export the figures before approving a purchase.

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

The private tools run offline in your browser. They use local calculations with **no AI service, account or file upload**. An optional tool replaces supplier and product names with codes and drops extra columns. Prices remain visible. Keep the lookup and exports in approved storage.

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

[Back to top ↑](#dataset-selector-and-supplier-quote-review) · [All projects](https://github.com/aymanazad600)
