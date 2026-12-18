# ☕ Coffee Shop Sales Dashboard

> **A complete data analysis project** — Python data pipeline + interactive HTML dashboard + AI assistant, built for the dataset *Coffee Shop Sales: Hours, Drinks & Payment*.

---

## 👩‍🎓 Student Details

| Field | Value |
|---|---|
| **Name** | Bhagyashree Nilugalla |
| **Roll Number** | 26250124 |
| **Branch** | MCA |
| **Year** | 1st Year |
| **College** | St. Aloysious |
| **Date** | 19/12/2026 |

---

## 📌 Project Overview

This project analyses **3,636 coffee shop transactions** recorded between **March 2024 and March 2025**, covering peak hours, drink revenue performance, customer payment behaviour, and statistical significance testing.

**Project Question:** When are the busiest hours, which drinks earn the most, and does it change by weekday?

**Answer (3 sentences):**
The busiest hours are **8 AM – 11 AM**, peaking at **10 AM with 349 orders**. **Latte generates the most revenue (₹27,866)** despite not being the most-ordered drink — its higher average price (₹35.63) drives a ₹2,597 gap over Americano with Milk. Drink preferences are **essentially the same on weekdays and weekends** — only footfall drops on weekends, not drink choice.

---

## 📂 Project Structure

```
myfinalproject/
│
├── dashboard.html          # ← Main interactive dashboard (open this in browser)
├── analysis.py             # ← Python data pipeline (cleans data + injects into HTML)
├── index_1 (1).csv         # ← Raw dataset (Kaggle)
├── results.json            # ← Aggregated analysis output (auto-generated)
├── corr_data.json          # ← Correlation matrix data (auto-generated)
├── dist_data.json          # ← Distribution histogram data (auto-generated)
└── README.md               # ← This file
```

---

## 🗂️ Dataset

| Property | Value |
|---|---|
| **Source** | [Kaggle — ihelon/coffee-sales](https://www.kaggle.com/datasets/ihelon/coffee-sales) |
| **Rows** | 3,636 transactions |
| **Columns** | 6 (`date`, `datetime`, `cash_type`, `card`, `money`, `coffee_name`) |
| **Period** | March 2024 – March 2025 |

---

## 🚀 How to Run

### Option 1 — View the dashboard directly (no Python needed)
Just **double-click `dashboard.html`** — it opens in any browser. The data is already embedded.

### Option 2 — Re-run the Python analysis (if you update the CSV)

**Prerequisites:**
```bash
pip install pandas
```

**Run:**
```bash
python analysis.py
```

This will:
1. Read and clean `index_1 (1).csv`
2. Calculate all statistics and aggregations
3. Save `results.json`
4. Inject the fresh data directly into `dashboard.html`

Then open `dashboard.html` in your browser.

---

## 📊 Dashboard Sections

The dashboard has a **3-panel layout** (left nav · main content · right info panel) with the following sections:

| Section | Contents |
|---|---|
| **About Data** | Dataset overview, columns, data types, sample rows, missing value audit |
| **Data Cleaning** | Before/after row counts, duplicate removal, type conversions, cleaning log |
| **Distribution** | Histograms of money and order counts per drink |
| **Correlation** | Correlation matrix, scatter plots |
| **Charts** | Heatmap (weekday × hour), revenue bar chart, interactive drink filter, time trend, small multiples |
| **Statistics** | Descriptive stats, CV, sampling distributions (n=30 & n=300), 95% CI, bootstrap CI, chi-square, t-test, permutation test, regression, forecast |
| **Conclusion** | 5 ranked insights, 2 recommendations, limitations table, next steps, plain-English summary |
| **Executive Summary** | High-level KPI overview |
| **Monthly Trend** | Revenue by month with rolling mean |
| **Payment Split** | Card vs cash breakdown |
| **Coffee Performance** | Revenue and orders per drink |
| **Peak Hours** | Hourly order distribution |
| **Day of Week** | Order patterns Mon–Sun |
| **Top Customers** | Top 10 card-paying customers by visits |
| **KPI Tracker** | Key performance indicator cards |

---

## 🤖 AI Assistant

An **in-browser AI chat assistant** is built into the dashboard (bottom-right corner ☕ button). It can answer 30+ questions about the data including:

- Revenue and drink rankings
- Peak hours and busy days
- Statistical test results (chi-square, t-test, ANOVA, bootstrap)
- Confidence intervals and p-values
- Recommendations and limitations

> No API key or internet connection required — all answers are drawn from the pre-computed analysis.

---

## 📈 Key Findings

| # | Insight | Number | Confidence |
|---|---------|--------|-----------|
| 1 | **Latte earns the most revenue** | ₹27,866 (ANOVA F = 3,106, p < 0.0001) | Very High |
| 2 | **10 AM is the peak hour** | 349 orders — 20% above next slot | Very High |
| 3 | **Oct 2024 & Feb 2025 spiked** | ₹13,891 & ₹13,215 (45% above avg) | Medium |
| 4 | **97.6% of payments are card** | 3,547 of 3,636 orders | Very High |
| 5 | **Tuesday busiest, Sunday quietest** | 585 vs 434 orders (26% gap) | High |

**Single most important factor:** Coffee type (ANOVA F = 3,106, R² ≈ 73%) — which drink is ordered matters far more than when.

---

## 💡 Recommendations

1. **Launch a Latte upsell programme** — Converting 10% of Americano orders to Latte = **+₹2,890/year** (price gap confirmed, p < 0.0001).
2. **Introduce a digital loyalty card** — 97.6% of customers already pay by card; all 409 customers are trackable today.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| **Python 3** | Data cleaning and analysis |
| **pandas** | Data manipulation and aggregation |
| **Chart.js 4** | All interactive charts in the browser |
| **HTML5 / CSS3 / Vanilla JS** | Dashboard UI — no frameworks needed |
| **JSON** | Data bridge between Python and HTML |

---

## ⚠️ Limitations

- Single location — results may not generalise to other shops
- No customer demographics (age, gender, reason for visit)
- No weather or events data to explain seasonal spikes
- Single year of data (Mar 2024 – Mar 2025)
- Each row = 1 drink only — no full basket value
- Card IDs are anonymised — cannot link to named customers

---

## 📄 License

This project is submitted as an academic assignment for **MCA 1st Year, St. Aloysious College**.
Dataset is sourced from [Kaggle](https://www.kaggle.com/datasets/ihelon/coffee-sales) under its original license.
