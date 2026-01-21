-- SQL Query Templates for Superstore Sales Analysis
-- Use these as templates to extract data from your database

-- ============================================================
-- SALES ANALYSIS QUERIES
-- ============================================================

-- 1. Total Sales by Region
SELECT 
    Region,
    SUM(Sales) AS TotalSales,
    COUNT(DISTINCT [Order ID]) AS OrderCount,
    AVG(Sales) AS AvgOrderValue
FROM Sales
GROUP BY Region
ORDER BY TotalSales DESC;


-- 2. Top 10 Products by Revenue
SELECT TOP 10
    [Product Name],
    SUM(Sales) AS TotalSales,
    SUM(Profit) AS TotalProfit,
    AVG([Profit Margin %]) AS AvgProfitMargin
FROM Sales
GROUP BY [Product Name]
ORDER BY TotalSales DESC;


-- 3. Sales Trend by Month
SELECT 
    DATEFROMPARTS(YEAR([Order Date]), MONTH([Order Date]), 1) AS Month,
    SUM(Sales) AS MonthlySales,
    SUM(Profit) AS MonthlyProfit,
    COUNT(DISTINCT [Order ID]) AS OrderCount
FROM Sales
GROUP BY YEAR([Order Date]), MONTH([Order Date])
ORDER BY Month DESC;


-- 4. Customer Segmentation (RFM Analysis)
SELECT 
    [Customer ID],
    [Customer Name],
    COUNT(DISTINCT [Order ID]) AS Frequency,
    SUM(Sales) AS Monetary,
    MAX([Order Date]) AS LastOrderDate,
    DATEDIFF(DAY, MAX([Order Date]), GETDATE()) AS Recency,
    COUNT(DISTINCT [Order ID]) * SUM(Sales) / COUNT(*) AS CLV
FROM Sales
GROUP BY [Customer ID], [Customer Name]
ORDER BY Monetary DESC;


-- 5. Product Profitability Analysis
SELECT 
    [Category],
    [Sub-Category],
    [Product Name],
    SUM(Sales) AS Revenue,
    SUM(Profit) AS Profit,
    SUM(Quantity) AS UnitsSold,
    ROUND(SUM(Profit) / SUM(Sales) * 100, 2) AS ProfitMargin
FROM Sales
GROUP BY [Category], [Sub-Category], [Product Name]
HAVING SUM(Profit) < 0
ORDER BY Profit ASC;


-- 6. Regional Performance Dashboard Data
SELECT 
    Region,
    [Category],
    SUM(Sales) AS Sales,
    SUM(Profit) AS Profit,
    COUNT(DISTINCT [Customer ID]) AS CustomerCount,
    AVG([Discount]) AS AvgDiscount
FROM Sales
GROUP BY Region, [Category]
ORDER BY Region, Sales DESC;


-- ============================================================
-- CUSTOMER ANALYTICS QUERIES
-- ============================================================

-- 7. Customer Lifetime Value by Segment
SELECT 
    Segment,
    COUNT(DISTINCT [Customer ID]) AS CustomerCount,
    SUM(Sales) AS TotalSales,
    AVG(Sales) AS AvgCustomerValue,
    SUM(Profit) AS TotalProfit,
    MAX(Sales) AS MaxOrderValue
FROM Sales
GROUP BY Segment
ORDER BY TotalSales DESC;


-- 8. Orders with High Discounts (Risk Analysis)
SELECT 
    [Order ID],
    [Customer ID],
    [Customer Name],
    [Product Name],
    Sales,
    [Discount],
    Profit,
    CASE 
        WHEN Profit < 0 THEN 'Loss'
        WHEN [Discount] > 0.2 THEN 'High Discount'
        ELSE 'Normal'
    END AS RiskFlag
FROM Sales
WHERE [Discount] > 0.1 OR Profit < 0
ORDER BY [Discount] DESC;


-- ============================================================
-- OPERATIONAL QUERIES
-- ============================================================

-- 9. Shipping Performance
SELECT 
    [Ship Mode],
    COUNT([Order ID]) AS OrderCount,
    AVG(DATEDIFF(DAY, [Order Date], [Ship Date])) AS AvgShippingDays,
    SUM(Sales) AS TotalSales
FROM Sales
GROUP BY [Ship Mode]
ORDER BY AvgShippingDays ASC;


-- 10. Year-over-Year Growth
SELECT 
    YEAR([Order Date]) AS Year,
    MONTH([Order Date]) AS Month,
    SUM(Sales) AS MonthlySales
FROM Sales
WHERE YEAR([Order Date]) IN (2016, 2017)
GROUP BY YEAR([Order Date]), MONTH([Order Date])
ORDER BY Year, Month;


-- ============================================================
-- DATA QUALITY CHECKS
-- ============================================================

-- 11. Missing or Null Data Check
SELECT 
    COUNT(*) AS TotalRecords,
    SUM(CASE WHEN [Customer ID] IS NULL THEN 1 ELSE 0 END) AS NullCustomerID,
    SUM(CASE WHEN Sales IS NULL THEN 1 ELSE 0 END) AS NullSales,
    SUM(CASE WHEN Profit IS NULL THEN 1 ELSE 0 END) AS NullProfit
FROM Sales;


-- 12. Duplicate Orders Check
SELECT 
    [Order ID],
    COUNT(*) AS DuplicateCount
FROM Sales
GROUP BY [Order ID]
HAVING COUNT(*) > 1;


-- ============================================================
-- EXPORT QUERIES FOR POWER BI
-- ============================================================

-- 13. Complete Dataset with Calculated Fields (For Power BI Import)
SELECT 
    [Order ID],
    [Order Date],
    [Ship Date],
    [Ship Mode],
    [Customer ID],
    [Customer Name],
    Segment,
    Region,
    [Category],
    [Sub-Category],
    [Product Name],
    Sales,
    Quantity,
    [Discount],
    Profit,
    ROUND((Profit / Sales * 100), 2) AS [Profit Margin %],
    DATEDIFF(DAY, [Order Date], [Ship Date]) AS [Shipping Days],
    CASE 
        WHEN Region = 'West' THEN 'Primary'
        WHEN Region IN ('East', 'Central') THEN 'Secondary'
        ELSE 'Tertiary'
    END AS [Region Priority]
FROM Sales
ORDER BY [Order Date] DESC;
