<p align="center">
  <img src="images/01_market_overview.png" alt="EV Market Analysis" width="800"/>
</p>

<h1 align="center">Electric Vehicle Market Analysis</h1>

<p align="center">
  <strong>Analyzing 150K+ EV Registrations to Uncover Market Trends, Tesla's Dominance, and the Future of Electric Mobility</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?style=flat-square&logo=python" alt="Python"/>
  <img src="https://img.shields.io/badge/SQL-Analytics-green?style=flat-square&logo=sqlite" alt="SQL"/>
  <img src="https://img.shields.io/badge/Power%20BI-Dashboard-yellow?style=flat-square&logo=powerbi" alt="Power BI"/>
  <img src="https://img.shields.io/badge/Records-150K+-purple?style=flat-square" alt="Records"/>
  <img src="https://img.shields.io/badge/Status-Completed-success?style=flat-square" alt="Status"/>
</p>

---

## Business Problem

> **The EV industry is growing exponentially, but stakeholders â€” from policymakers to automotive investors â€” need data-driven clarity on:**
> 1. *Which manufacturers are winning the EV race, and by how much?*
> 2. *Is battery technology (range) actually improving year over year?*
> 3. *Where are EVs concentrated geographically, and what drives adoption?*
> 4. *How many vehicles actually qualify for clean fuel incentives?*

This project analyzes **150,482 real vehicle registrations** from the Washington State Department of Licensing to answer these questions with hard data.

---

## Key Findings

| Metric | Value |
|--------|-------|
| Total Vehicles Analyzed | **150,482** |
| Battery Electric (BEV) | **77.6%** of all registrations |
| Top Manufacturer | **Tesla** â€” 68,983 vehicles (45.8% market share) |
| Unique Manufacturers | **37** |
| Average BEV Range | **195 miles** |
| CAFV Eligible | **41.8%** â€” significant gap for policy improvement |

---

## Analysis Deep-Dive

### 1. Market Overview & BEV Dominance

<p align="center"><img src="images/01_market_overview.png" alt="Market Overview" width="800"/></p>

- **BEVs outnumber PHEVs 3:1** â€” pure electric is the clear consumer preference
- Registrations **exploded post-2019**, with 2023 models being the peak cohort
- Tesla, Chevrolet, and Nissan form the "Big 3" of EV registrations
- Only **41.8%** of vehicles qualify as CAFV-eligible â€” a major gap for sustainability targets

### 2. Tesla's Market Dominance

<p align="center"><img src="images/02_manufacturer_analysis.png" alt="Manufacturer Analysis" width="800"/></p>

- Tesla commands **45.8% total market share** â€” nearly equal to the next 9 manufacturers *combined*
- Tesla's growth curve has been steeper year-over-year than all competitors combined
- **Strategic Insight:** Any EV infrastructure or policy analysis MUST account for Tesla's outsized influence

### 3. Battery Range â€” Technology Progress

<p align="center"><img src="images/03_range_analysis.png" alt="Range Analysis" width="800"/></p>

- BEV median range is **195 miles** vs PHEV at just **25 miles** â€” fundamentally different use cases
- Average BEV range has improved from ~80 miles (2012) to ~195 miles (2023) â€” a **144% improvement** in 11 years
- Range anxiety is becoming less of a barrier as technology matures

### 4. Geographic Concentration

<p align="center"><img src="images/04_geographic_distribution.png" alt="Geography" width="800"/></p>

- **Seattle** dominates with the highest EV density, followed by Bellevue and Redmond
- **King County** alone accounts for a disproportionate share of all registrations
- EV adoption correlates strongly with urban, high-income, tech-hub areas

### 5. Top Models & Pricing

<p align="center"><img src="images/05_models_pricing.png" alt="Models & Pricing" width="800"/></p>

- **Tesla Model Y and Model 3** are the #1 and #2 most registered EVs by a wide margin
- Price distribution shows concentration in the $30K-$50K range for reported MSRPs

### 6. BEV vs PHEV â€” Head-to-Head

<p align="center"><img src="images/06_bev_vs_phev.png" alt="BEV vs PHEV" width="800"/></p>

- BEV registrations have surged while PHEV growth has plateaued â€” confirming the market is moving toward full-electric
- BEVs have significantly higher CAFV eligibility rates than PHEVs

---

## Business Recommendations

1. **For Policymakers:** Only 41.8% of EVs qualify as CAFV-eligible. Updating eligibility criteria and incentives could accelerate the transition to cleaner vehicles.
2. **For Investors:** Tesla's 46% market share is dominant but competitors (Chevrolet, Nissan, BMW) are growing. Watch for market share shifts as new models enter.
3. **For Infrastructure Planners:** Charging infrastructure should prioritize King County and urban tech hubs where EV density is highest, while expanding to underserved counties.
4. **For Consumers:** BEV range has nearly tripled since 2012. The "range anxiety" argument is increasingly outdated for daily commutes.

---

## Technical Stack

| Category | Tools |
|----------|-------|
| **Language** | Python 3.13 |
| **Data Analysis** | Pandas, NumPy |
| **Visualization** | Matplotlib, Seaborn |
| **Dashboard** | Power BI Desktop |
| **Database** | SQL (SQLite) |

---

## Project Structure

```
EV-Market-Analysis/
â”œâ”€â”€ data/
â”‚   â””â”€â”€ Electric_Vehicle_Population_Data.csv   # 150K+ records
â”œâ”€â”€ notebooks/
â”‚   â””â”€â”€ ev_analysis.py                         # Complete EDA (generates all charts)
â”œâ”€â”€ sql/
â”‚   â””â”€â”€ ev_analysis.sql                        # 8 analytical queries
â”œâ”€â”€ images/
â”‚   â”œâ”€â”€ 01_market_overview.png
â”‚   â”œâ”€â”€ 02_manufacturer_analysis.png
â”‚   â”œâ”€â”€ 03_range_analysis.png
â”‚   â”œâ”€â”€ 04_geographic_distribution.png
â”‚   â”œâ”€â”€ 05_models_pricing.png
â”‚   â””â”€â”€ 06_bev_vs_phev.png
â”œâ”€â”€ reports/                                    # Power BI dashboard
â”œâ”€â”€ .gitignore
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ LICENSE
â””â”€â”€ README.md
```

---

## SQL Highlights

```sql
-- YoY Growth Rate using Window Functions
WITH YearlyCounts AS (
    SELECT "Model Year" AS year, COUNT(*) AS registrations
    FROM ev_data WHERE "Model Year" BETWEEN 2015 AND 2024
    GROUP BY "Model Year"
)
SELECT year, registrations,
    ROUND((registrations - LAG(registrations) OVER (ORDER BY year)) * 100.0 
          / LAG(registrations) OVER (ORDER BY year), 1) AS yoy_growth_pct
FROM YearlyCounts;
```

---

## Getting Started

```bash
git clone https://github.com/AnkushGit14/EV-Market-Analysis.git
cd EV-Market-Analysis
pip install -r requirements.txt
cd notebooks && python ev_analysis.py
```

---

## Data Source

- **Source:** [Kaggle â€” Electric Vehicle Population Data](https://www.kaggle.com/datasets/willianoliveiragibin/electric-vehicle-population)
- **Origin:** Washington State Department of Licensing (DOL)
- **Records:** 150,482 vehicles | 17 features
- **Coverage:** All registered BEVs and PHEVs in Washington State

---

## Author

**Ankush Kumar Jaiswal** â€” NIT Raipur | Data Analyst

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/ankush-jaiswal-nitrr/)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?style=flat-square&logo=github)](https://github.com/AnkushGit14)
[![Email](https://img.shields.io/badge/Email-Contact-red?style=flat-square&logo=gmail)](mailto:thisisankushjaiswal@gmail.com)

---

## License
This project is licensed under the MIT License.
