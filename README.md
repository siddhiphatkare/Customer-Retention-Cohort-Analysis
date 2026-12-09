   # [Customer Retention & Cohort Analysis](https://public.tableau.com/app/profile/siddhi.phatkare2455/viz/CustomerRetentionCohortAnalysis_17967952762550/CustomerRetentionDashboard)

   **SQL Server | Python | Excel | Tableau Public**

   An analysis of repeat purchases, monthly customer retention, and how much different customer groups spend.

   The project uses **1,067,371 invoice lines from December 2009 to December 2011** from UCI Online Retail II. SQL Server and Python were used for analysis, Excel PivotTables for validation, and Tableau Public for the interactive dashboard.

   **[View Interactive Tableau Dashboard](https://public.tableau.com/app/profile/siddhi.phatkare2455/viz/CustomerRetentionCohortAnalysis_17967952762550/CustomerRetentionDashboard)**

   ## Project Objective

   - How many customers buy again, and how long do they take to place a second order?
   - How do new and returning customer counts change over time, and how many customers return in later months?
   - Which customer groups account for the most spending, and which frequent buyers might be worth contacting again?

   Customer metrics use eligible orders with a customer ID. First purchase means the first eligible purchase seen in the data. Spending is gross eligible invoiced value in GBP. The results help choose follow-up tests, such as when to send a second-purchase message or whom to include in a win-back test.

   ## Tools & Technologies

   | Tool | Usage |
   |---|---|
   | SQL Server | Order and customer analysis, cohort calculations, and RFM scoring |
   | Python (Pandas, NumPy) | Data cleaning, cohort analysis, RFM scoring, and checks against SQL |
   | Matplotlib, Seaborn | Retention heatmap and segment charts |
   | Excel | PivotTables for checking customer, order, spending, and retention totals |
   | Tableau Public | Interactive dashboard with cohort and segment filters |
   | Git | Version control |

   ## Data Preparation

   Each source row is one line on an invoice. An invoice can contain several lines, so the analysis groups lines by invoice before counting orders.

   The checks covered missing customer IDs, exact duplicates, cancellations, returns, and invalid quantities or prices. The cleaning audit records one reason for each excluded line. After cleaning, **776,621 lines** remained across **36,905 orders** and **5,875 customers**. The original and processed transaction files stay local.

The [cleaning audit](reports/tables/cleaning_audit.csv) shows how many lines were excluded for each reason.

   ## Key Metrics

   | Metric | Value |
   |---|---:|
   | Original invoice lines | 1,067,371 |
   | Eligible invoice lines | 776,621 |
   | Eligible orders | 36,905 |
   | Customers | 5,875 |
   | Customers who bought again | 4,252 |
   | Repeat purchase rate | 72.37% |
   | Repeat purchase rate within 90 days | 47.2% |
   | Median time to second purchase among repeat buyers | 56 days |
   | Gross eligible spending | GBP 17,337,724.75 |

   The overall repeat purchase rate uses all **5,875 eligible customers**. The 90-day rate includes only the **5,277 customers** with at least 90 days of observation, so everyone in that group is measured over the same 90-day window. See the [KPI Dictionary](docs/KPI_Dictionary.md) for the definitions.

   ## Key Findings

   ### Second Purchases

   Of the customers with a full 90 days of follow-up, **1,216** bought again within 30 days, **791** on days 31 to 60, and **486** on days 61 to 90. A follow-up message during days 31 to 60 could be tested against a group that receives no message.

   ### Monthly Cohort Retention

   Across all 12 cohorts in 2010, **19.9%** of customers bought in the next calendar month. The rate was **24.0%** across the 10 cohorts in 2011 with full month-one data. Comparing the same months across years would help account for seasonal buying.

   ### Customer Segments

   | Segment | Customers | Share of spending |
   |---|---:|---:|
   | Champions | 1,300 | 68.3% |
   | Other | 3,781 | 23.2% |
   | At Risk | 352 | 6.3% |
   | Recent | 442 | 2.1% |

   Champions made up **22.1% of customers** and accounted for **68.3% of gross eligible spending**. The rules for that group already favor frequent buyers and higher spenders. Of the 352 customers in the At Risk group, **193** last bought 90 to 365 days before the dataset ended. That group could be used for a small win-back test.

   See [Analysis and Findings](docs/Analysis_and_Findings.md) for the supporting results, limitations, and recommendations.

   ## Data Validation

   - SQL and Python matched on **325 cohort rows**, **4,252 second-purchase gaps**, and **5,875 RFM assignments**.
   - Three Excel PivotTables built from aggregated data were used to validate customer counts, order totals, gross eligible spending, and **100% month-zero retention**. Customer-level validation workbooks are retained locally.

   **[Download the Excel Validation Workbook](excel/Retention_Excel_Portfolio.xlsx)**

   ## Tableau Dashboard

   **[Open the Tableau Public Dashboard](https://public.tableau.com/app/profile/siddhi.phatkare2455/viz/CustomerRetentionCohortAnalysis_17967952762550/CustomerRetentionDashboard)**

   ### 1. Customer Overview

   Shows the customer and order totals, repeat purchase rate, median time to second purchase, and monthly counts of new and returning customers.

   ### 2. Cohort Retention

   Shows retention and spending by month since first purchase. Select a cohort to filter the revenue chart, or use **Maximum Cohort Age** to change the number of months shown.

   ![Monthly cohort retention heatmap](reports/figures/retention_heatmap.png)

   ### 3. RFM Customer Segmentation

   Compares customer counts and spending by segment. Selecting a segment in the spending chart filters the customer count chart.

   ![Gross eligible spending by RFM segment](reports/figures/rfm_revenue_share.png)

   ## Project Structure

   | File or folder | Description |
   |---|---|
   | `analysis/` | Python profiling, cleaning, analysis, and validation scripts |
   | `sql/` | SQL Server setup and analysis queries |
   | `excel/` | Portfolio workbook and Excel validation script |
   | `tableau/` | Aggregate data used by the dashboard |
   | `reports/figures/` | Charts generated in Python |
   | `reports/tables/` | Aggregate results and validation reports |
| `docs/` | KPI definitions and findings |

   ## Running the Analysis

   Use Windows, Python 3.12, SQL Server, and Microsoft ODBC Driver 18 for SQL Server. Download the [source ZIP](https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip) and save it as `data/raw/online_retail_ii.zip`. Then run these commands from the project folder:

   ```powershell
   powershell -ExecutionPolicy Bypass -File .\setup.ps1
   powershell -ExecutionPolicy Bypass -File .\run_analysis.ps1
   .\.venv\Scripts\python.exe analysis/sql_server.py
   .\.venv\Scripts\python.exe analysis/reconcile_sql.py
   .\.venv\Scripts\python.exe analysis/validate_outputs.py
   ```

   The SQL loader defaults to `.\SQLEXPRESS` with Windows Authentication. Use `--server` to choose a different instance.

To run an analysis query in VS Code, open a file such as `sql/06_overview.sql`. In the MSSQL database selector, switch from `master` to `CustomerRetentionCohorts`, then click **Execute Query**. The files numbered 06 to 23 can be run one at a time after loading the data. Files 03 and 04 use temporary tables on the loader's connection, so run the loader for that part.

   ## Dataset Source & License

   - **Dataset:** [Online Retail II](https://doi.org/10.24432/C5CG6D), UCI Machine Learning Repository
   - **Creator:** Daqing Chen (2012)
   - **License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)

   The shared results are derived from cleaned and aggregated source data.

   ## Limitations

   - The dataset covers one UK retailer, including wholesale buyers, from 2009 to 2011.
   - A customer's first recorded order may have followed purchases made before the dataset starts.
   - Later cohorts have less follow-up time. Future months and follow-up in the incomplete final month are left blank in the retention matrix.
   - Gross eligible spending excludes returns and cancellations and may include fees.
   - A customer who has gone 90 days without ordering may still buy again. The proposed follow-up and win-back tests have yet to be run.
