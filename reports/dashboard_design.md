# Sales Performance & Customer Insights - Dashboard Design Document

## 1. Overview
**Purpose**: To provide a high-level view of sales performance, profitability, and customer behavior to executive stakeholders.
**Tools**: Power BI or Tableau
**Data Source**: `superstore_sales.csv` (Processed)

## 2. Layout & Structure
The dashboard will consist of 3 main pages (or tabs):
1.  **Executive Overview**
2.  **Product & Regional Deep Dive**
3.  **Customer Insights**

### Page 1: Executive Overview
**Goal**: Quick health check of the business.

*   **KPI Cards (Top Row)**:
    *   **Total Revenue**: $2.3M (approx)
    *   **Total Profit**: Sum of Profit
    *   **Total Orders**: Count of Distinct Order IDs
    *   **Profit Margin**: (Total Profit / Total Revenue) %

*   **Charts**:
    *   **Revenue Trend (Line Chart)**: Monthly Sales over time. Highlight Seasonality.
    *   **Sales by Region (Donut/Bar Chart)**: West (30%), East (28%), etc.
    *   **Top 5 Sub-Categories by Sales (Bar Chart)**: Phones, Chairs, etc.

*   **Filters (Sidebar)**:
    *   Date Range (Year/Month)
    *   Region
    *   Segment (Consumer, Corporate, Home Office)

### Page 2: Product & Regional Deep Dive
**Goal**: Identify what's selling and where.

*   **Charts**:
    *   **Profitability Map (Filled Map)**: Profit by State/City. Red for loss-making areas.
    *   **Product Scatter Plot**: Sales vs. Profit. Identify high volume but low margin items (Bottom Right quadrant).
    *   **Top 10 Products Table**: Sorted by Sales, with Profit bars.
    *   **Category Performance**: Stacked Bar Chart (Sales breakdown by Category & Sub-Category).

### Page 3: Customer Insights
**Goal**: Understand customer value.

*   **Charts**:
    *   **Customer Scatter (CLV)**: Frequency (Order Count) vs. Monetary (Total Spend).
    *   **Recency Distribution (Histogram)**: Days since last purchase.
    *   **Top Customers Table**: List of top 10 customers by revenue for loyalty programs.

## 3. Color Palette & Style
*   **Primary**: Navy Blue (#1f77b4) for Sales.
*   **Secondary**: Teal (#008080) for Profit.
*   **Alert**: Red/Orange for Negative Profit.
*   **Background**: Light Grey or White for cleanliness.
*   **Font**: Segoe UI or Roboto (Clean sans-serif).

## 4. Calculated Fields (DAX/Tableau Calc)
*   `Profit Margin %` = `SUM(Profit) / SUM(Sales)`
*   `Average Order Value (AOV)` = `SUM(Sales) / DISTINCTCOUNT(Order ID)`
*   `CLV` = proxy via `SUM(Sales)` per Customer ID.
