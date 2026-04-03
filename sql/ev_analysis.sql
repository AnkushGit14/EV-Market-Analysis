-- ============================================================
-- ELECTRIC VEHICLE MARKET ANALYSIS — SQL Queries
-- Author: Ankush Kumar Jaiswal
-- Dataset: 150K+ EV registrations (Washington State DOL)
-- ============================================================

-- 1. Market Share: Top 10 Manufacturers by Registration Count
SELECT 
    Make,
    COUNT(*) AS total_registrations,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM ev_data), 2) AS market_share_pct,
    SUM(CASE WHEN "Electric Vehicle Type" LIKE '%BEV%' THEN 1 ELSE 0 END) AS bev_count,
    SUM(CASE WHEN "Electric Vehicle Type" LIKE '%PHEV%' THEN 1 ELSE 0 END) AS phev_count
FROM ev_data
GROUP BY Make
ORDER BY total_registrations DESC
LIMIT 10;

-- 2. YoY Growth Rate for EV Registrations
WITH YearlyCounts AS (
    SELECT 
        "Model Year" AS year,
        COUNT(*) AS registrations
    FROM ev_data
    WHERE "Model Year" BETWEEN 2015 AND 2024
    GROUP BY "Model Year"
)
SELECT 
    year,
    registrations,
    LAG(registrations) OVER (ORDER BY year) AS prev_year,
    ROUND((registrations - LAG(registrations) OVER (ORDER BY year)) * 100.0 
          / LAG(registrations) OVER (ORDER BY year), 1) AS yoy_growth_pct
FROM YearlyCounts
ORDER BY year;

-- 3. Electric Range Progress Over Time (BEV Only)
SELECT 
    "Model Year",
    COUNT(*) AS vehicles,
    ROUND(AVG("Electric Range"), 1) AS avg_range_miles,
    MAX("Electric Range") AS max_range_miles,
    MIN(CASE WHEN "Electric Range" > 0 THEN "Electric Range" END) AS min_range_miles
FROM ev_data
WHERE "Electric Vehicle Type" LIKE '%BEV%' 
  AND "Model Year" BETWEEN 2012 AND 2024
  AND "Electric Range" > 0
GROUP BY "Model Year"
ORDER BY "Model Year";

-- 4. Top 10 Cities — EV Density & Preferred Type
SELECT 
    City,
    County,
    COUNT(*) AS total_evs,
    SUM(CASE WHEN "Electric Vehicle Type" LIKE '%BEV%' THEN 1 ELSE 0 END) AS bev_count,
    ROUND(SUM(CASE WHEN "Electric Vehicle Type" LIKE '%BEV%' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS bev_pct,
    ROUND(AVG("Electric Range"), 1) AS avg_range
FROM ev_data
WHERE City IS NOT NULL
GROUP BY City, County
ORDER BY total_evs DESC
LIMIT 10;

-- 5. Tesla Model Breakdown — Which Tesla Sells Most?
SELECT 
    Model,
    COUNT(*) AS registrations,
    ROUND(AVG("Electric Range"), 0) AS avg_range,
    ROUND(AVG(CASE WHEN "Base MSRP" > 0 THEN "Base MSRP" END), 0) AS avg_price
FROM ev_data
WHERE Make = 'TESLA'
GROUP BY Model
ORDER BY registrations DESC;

-- 6. CAFV Eligibility Analysis by Manufacturer
SELECT 
    Make,
    COUNT(*) AS total_vehicles,
    SUM(CASE WHEN "Clean Alternative Fuel Vehicle (CAFV) Eligibility" LIKE '%Eligible%' 
             AND "Clean Alternative Fuel Vehicle (CAFV) Eligibility" NOT LIKE '%Not%' THEN 1 ELSE 0 END) AS cafv_eligible,
    ROUND(SUM(CASE WHEN "Clean Alternative Fuel Vehicle (CAFV) Eligibility" LIKE '%Eligible%' 
             AND "Clean Alternative Fuel Vehicle (CAFV) Eligibility" NOT LIKE '%Not%' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS eligibility_pct
FROM ev_data
GROUP BY Make
HAVING COUNT(*) >= 500
ORDER BY eligibility_pct DESC;

-- 7. Price Segment Analysis
SELECT 
    CASE 
        WHEN "Base MSRP" = 0 THEN 'Not Reported'
        WHEN "Base MSRP" < 30000 THEN 'Budget (<$30K)'
        WHEN "Base MSRP" BETWEEN 30000 AND 50000 THEN 'Mid-Range ($30-50K)'
        WHEN "Base MSRP" BETWEEN 50001 AND 80000 THEN 'Premium ($50-80K)'
        ELSE 'Luxury ($80K+)'
    END AS price_segment,
    COUNT(*) AS vehicle_count,
    ROUND(AVG("Electric Range"), 1) AS avg_range
FROM ev_data
GROUP BY price_segment
ORDER BY vehicle_count DESC;

-- 8. Electric Utility Provider Market
SELECT 
    "Electric Utility",
    COUNT(*) AS ev_customers,
    ROUND(AVG("Electric Range"), 1) AS avg_range,
    SUM(CASE WHEN "Electric Vehicle Type" LIKE '%BEV%' THEN 1 ELSE 0 END) AS bev_count
FROM ev_data
WHERE "Electric Utility" IS NOT NULL
GROUP BY "Electric Utility"
ORDER BY ev_customers DESC
LIMIT 10;
