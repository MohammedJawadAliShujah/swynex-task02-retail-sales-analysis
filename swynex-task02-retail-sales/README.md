# Swynex Technologies — Task 02: Retail Sales & Margins Analysis

## 1. Overview & Purpose
This submission completes **Curriculum V2 / Task 02: Analyze sales and margins** for the Swynex Technologies Data Analyst Internship. All inputs are synthetic practice records (`retail-sales-raw.csv`, 525 records across 8 fields covering January–May 2026) containing zero real customer or production credentials.

## 2. Package Contents
- `retail-sales-raw.csv` — Original supplied practice input (525 rows).
- `data-dictionary.csv` — Field definitions and synthetic data notes.
- `retail-sales-cleaned.csv` — Deduplicated, normalized, and validated dataset (483 rows).
- `analysis-template.xlsx` — Original blank Excel template supplied for the task.
- `analysis-completed.xlsx` — Completed Excel workbook containing:
  - `Template`: All 79 `month × region × category` slices matching `analysis-template.xlsx`.
  - `Month_Category`: Complete 20-row `month × category` profitability summary and portfolio total.
  - `Summary_KPIs`: Executive portfolio totals, monthly/regional/category breakdowns, and embedded chart.
  - `Audit_Exclusions`: Line-by-line audit log of all 25 duplicate rows and 17 invalid unique orders removed.
- `validation-template.csv` — Original validation template.
- `validation-completed.csv` — Completed `T01`–`T03` validation matrix with expected outcomes, observed metrics, `PASS` statuses, and audit evidence.
- `analyze_sales.py` — Standalone Python script to reproduce the cleaning and KPI calculations from `retail-sales-raw.csv`.
- `README.md` — Documentation of workflow, KPI formulas, findings, validation results, assumptions, and limitations.

## 3. Original-to-Output Workflow & KPI Definitions
1. **Deduplication (`525 → 500` rows):** Removed 25 exact duplicate `order_id` rows (`ORD-0001` through `ORD-0025`).
2. **Text Normalization:** Trimmed whitespace and standardized `category` and `region` to Title Case (fixing 8 irregular category values: `home `, `office `, `electronics `, `accessories `).
3. **Validation Filtering (`500 → 483` rows):** Excluded 17 unique invalid records:
   - **10 malformed dates (`invalid-date`):** `ORD-0001`, `ORD-0018`, `ORD-0035`, `ORD-0052`, `ORD-0069`, `ORD-0086`, `ORD-0103`, `ORD-0120`, `ORD-0137`, `ORD-0154`.
   - **8 missing `unit_price` (`NaN`):** `ORD-0002`, `ORD-0023`, `ORD-0044`, `ORD-0065`, `ORD-0086`, `ORD-0107`, `ORD-0128`, `ORD-0149` (`ORD-0086` failed both rules).
4. **KPI Formulas & Portfolio Totals:**
   - **Net Sales:** `sum(quantity * unit_price)` for valid non-returned orders (`returned = 0`, 444 orders) = **699,180.00**.
   - **COGS:** `sum(quantity * unit_cost)` for valid non-returned orders = **454,517.12**.
   - **Gross Profit:** `Net Sales - COGS` = **244,662.88**.
   - **Gross Margin %:** `Gross Profit / Net Sales` = **34.99%** (`N/A` when `Net Sales = 0`, verified in `2026-02 | East | Accessories`).
   - **Return Rate:** `count(returned = 1) / count(valid orders)` = `39 / 483` = **8.07%**.

## 4. Key Analytical Findings
1. **Home Leads Category Profitability:** `Home` generated the highest Net Sales (**190,450.00**), Gross Profit (**68,606.18**), and Gross Margin (**36.02%**), led by `2026-04 Home` (**47,780.00** Net Sales, **18,673.93** Gross Profit).
2. **West Leads Regional Profitability:** `West` led all regions in Net Sales (**195,320.00**) and Gross Profit (**67,471.98**) with the lowest regional Return Rate (**6.54%**), whereas `South` had the lowest Gross Margin (**33.57%**) and highest Return Rate (**9.73%**).
3. **Return Concentration in Electronics & Accessories:** Return rates spiked in `2026-02 Accessories` (**22.73%**, 5/22 orders), `2026-02 Electronics` (**17.39%**, 4/23 orders), and `2026-04 Electronics` (**17.24%**, 5/29 orders).

## 5. Assumptions & Limitations
- **Returned Orders:** `returned = 1` transactions are excluded from Net Sales and COGS and counted in Return Rate per the Swynex Learning Guide.
- **Currency & Taxes:** Currency unit is unspecified in `data-dictionary.csv`; all monetary metrics are reported in raw numeric units excluding tax, shipping, and restocking fees.
- **Date Window:** May 2026 records run through `2026-05-30` (1 day short of a full 31-day calendar month).
