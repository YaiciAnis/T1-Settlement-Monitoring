# T+1 Settlement Monitoring

**Post-trade analytics | Python · Alteryx · Power BI · Interactive web dashboard**

A data analytics portfolio project designed to monitor securities settlement performance, identify operational delays, and assess readiness for a shorter settlement cycle (T+1).

> This is an independent educational project based exclusively on synthetic transactions. It does not represent the performance of a real bank or market participant.

## Dashboard

**[🚀 Launch the Live Interactive Dashboard](https://yaicianis.github.io/T1-Settlement-Monitoring/)**

[![Power BI dashboard design preview](assets/dashboard.png)](https://yaicianis.github.io/T1-Settlement-Monitoring/)

- **Power BI report:** [Download the .pbix file](T1_Settlement_Monitoring_Modern.pbix) and open it in Power BI Desktop.
- **Interactive web dashboard:** [Explore the live report](https://yaicianis.github.io/T1-Settlement-Monitoring/) directly in your browser via GitHub Pages. No Microsoft account, installation or backend is required.

Both versions display the same key indicators and allow filtering by market and asset type.

## Business context

T+1 refers to settlement by the first business day after the trade date; T+2 refers to settlement by the second business day. Shorter settlement cycles require efficient trade confirmation, instruction processing and exception management.

The project answers four business questions:

1. What proportion of settled trades meets the T+1 and T+2 deadlines?
2. How does settlement performance evolve over time?
3. Which markets and asset types show weaker readiness?
4. What operational causes contribute most to missed T+1 deadlines?

## Data and methodology

- Observation period: September–November 2026.
- Markets: EU, UK and Switzerland (CH).
- Asset types: bonds, equities and ETFs.
- Original dataset: 304 transaction records; 4 exact duplicate rows removed, leaving 300 transactions.
- Data preparation: deduplication, datetime conversion, missing-value handling, and processing-delay calculations.
- Feature engineering: confirmation time, instruction time, end-to-end processing time, settlement readiness flags and monthly grouping.
- KPI analysis: Python/pandas, Power BI DAX measures and an interactive web implementation using the same settlement rules.

### KPI definitions

| Metric | Definition |
|---|---|
| Total transactions | Count of unique transaction records |
| Pending transactions | Transactions not yet settled |
| T+1 settlement rate | Settled transactions with settlement date on or before the T+1 target date / all settled transactions |
| T+2 settlement rate | Settled transactions with settlement date on or before the T+2 target date / all settled transactions |
| T+1 late transactions | Settled transactions with settlement date after the T+1 target date |

Pending transactions are excluded from both settlement-rate denominators and reported separately. Missing delay reasons are displayed as **Not reported**. Target dates are supplied by the synthetic dataset.

## Key findings

| KPI | Result |
|---|---:|
| Total transactions | 300 |
| Settled transactions | 287 |
| Pending transactions | 13 |
| T+1 settlement rate | 55.40% |
| T+2 settlement rate | 82.93% |
| T+1 late transactions | 128 |

### Monthly settlement performance

| Month | T+1 | T+2 |
|---|---:|---:|
| September | 63.83% | 85.11% |
| October | 58.00% | 81.00% |
| November | 44.09% | 82.80% |

T+1 performance declined by 19.74 percentage points between September and November. T+2 performance remained comparatively stable.

### Main causes of T+1 delays

| Delay reason | Transactions |
|---|---:|
| Late confirmation | 36 |
| Not reported | 28 |
| Late instruction | 27 |
| Insufficient securities | 13 |
| Counterparty delay | 12 |
| Technical issue | 12 |

The largest identified cause was late trade confirmation (36 of 128 late transactions); incomplete reason reporting also limits root-cause analysis.

## Recommendations

- Monitor confirmation and instruction processing deadlines.
- Automate alerts for trades at risk of missing their T+1 target.
- Improve exception reporting and investigate unclassified delays.
- Use market and asset-type filters to prioritise follow-up actions.

These recommendations are derived from the synthetic scenario, not from an evaluation of an actual financial institution.

## Technologies

- **Python / pandas** — data cleaning, feature engineering and KPI analysis.
- **Alteryx Designer** — data preparation and transformation workflow.
- **Power BI / DAX** — interactive business intelligence reporting.
- **HTML, CSS, JavaScript and SVG** — standalone interactive web dashboard.
- **Git and GitHub** — version control and portfolio documentation.

## Run the dashboard

### Power BI Desktop

Download the PBIX file and open it in Power BI Desktop. The imported data can be explored immediately. Refreshing the original data source may require adjusting its local path.

### Web version

- **Online:** [Open the live dashboard](https://yaicianis.github.io/T1-Settlement-Monitoring/).
- **Offline:** download the repository and open `docs/index.html` in a browser.

The web version is a self-contained implementation with embedded synthetic analysis records, no third-party JavaScript dependencies and no server requirements. It is deployed on GitHub Pages from the `main` branch and the `/docs` directory.

## Author

**Mohamed Anis YAICI** — Master's student in Data Science (DATASCALE), Université Paris-Saclay.

[GitHub](https://github.com/YaiciAnis) · [LinkedIn](https://www.linkedin.com/in/anis-y-301555252)
