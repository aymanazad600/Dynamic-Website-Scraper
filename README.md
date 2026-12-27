# Supplier quotes and data privacy

I built these tools to help purchasing teams **find the lowest total cost for an order** and **control which details colleagues can see**. Buyers can compare prices, check delivery dates and share a copy of a quote without revealing the supplier’s name.

**Select a picture to try a demo.** Each uses fictional data. You don’t need an account or a file.

## 1. Which supplier offers the best deal?

You need paper, tape and labels within five days. Buying each item at the lowest price costs **CAD $658** after shipping. Your budget is **$650**.

Try buying paper from North, the company already delivering your tape. The paper costs more, but you avoid a separate delivery fee.

[![Try demo quotes. Compare prices and delivery fees for paper, tape and labels.](Screenshots/demo-supplier.png)](https://aymanazad600.github.io/Dynamic-Website-Scraper/supplier/)

<details>
<summary><strong>See how the order comes in $27 under budget</strong></summary>

| Cost | Cheapest price for each item | Paper and tape from North |
| :--- | ---: | ---: |
| Products | $578 | $598 |
| Delivery | $80 | $25 |
| **Total** | **$658** | **$623** |

The paper costs $20 more. Delivery costs $55 less. **You save $35 on this sample order.**

</details>

## 2. What does a colleague need to see?

A colleague needs to check the delivery fees. They need to know which items came from the same supplier, but they don’t need the supplier’s name or email address.

The tool replaces each supplier’s name with a code. When the same code appears beside paper and tape, your colleague can check that you paid for delivery only once.

[![Try quote masking. Compare a buyer’s original quote with the coded copy a colleague sees.](Screenshots/demo-masking.png)](https://aymanazad600.github.io/Dynamic-Website-Scraper/masking/)

*The review copy still shows prices. Keep the list that connects codes to names with the buyer.*

## 3. Will the gloves arrive on time?

A warehouse needs gloves in less than three days. The supplier is nearby, but stock is low. **How often did similar orders arrive late?**

Follow one order through a file of 10,000 fictional deliveries. Lock a copy of the file, hide identifying details and try a longer deadline. Each dot in the result represents one delivery out of 100.

[![Try the data demo. Encrypt a copy of 10,000 fictional orders, mask records and estimate delivery delays locally.](Screenshots/demo-privacy.png)](https://aymanazad600.github.io/Dynamic-Website-Scraper/privacy/)

The estimate uses only the time available, travel distance and stock level. Your browser does the calculation without sending order data to an external AI service.

---

## Private trial for purchasing teams

**Do you compare supplier quotes by hand?** Bring one purchasing question to a private walkthrough. We’ll use sample prices to see which suppliers can fill your order on time and what you’d pay after delivery.

The private tool runs offline on your computer. It checks stock, minimum order sizes and delivery dates, then prepares a cost comparison you can review with your team.

**[Request a private trial with Ayman Azad on LinkedIn →](https://www.linkedin.com/in/ayman-azad-analytics/)**

Tell me what you buy and how you compare quotes today. Please leave supplier names, prices and files out of your message.

*The private trial covers quote comparison and masking. File encryption and delivery estimates are separate demonstrations using fictional records.*

---

## Related project · Choosing a dataset on Kaggle

Before comparing prices or building a report, I need to know whether the files contain the right information. I built a Python tool to check column names across datasets and list the results in Excel.

For my [bank customer churn analysis](https://github.com/aymanazad600/bank-customer-churn-risk-analysis), I needed four details about each customer. Did they leave the bank? What was their credit score? How many products did they use? How many complaints did they file?

**Only one of 20 search results listed all four column names.**

[Compare the 20 Kaggle datasets →](https://aymanazad600.github.io/Dynamic-Website-Scraper/#compare)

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

[Back to top ↑](#supplier-quotes-and-data-privacy) · [All projects](https://github.com/aymanazad600)
