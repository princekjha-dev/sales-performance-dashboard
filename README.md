# Sales Performance & Customer Insights Dashboard

## Project Overview
Comprehensive end-to-end analysis of Superstore Sales data with Python, SQL, and Power BI integration. Includes automated analysis pipeline, database connectivity, and optimized Power BI exports.

##  Key Features
- **Python Analysis Pipeline**: Automated data cleaning, transformation, and insights generation
- **SQL Integration**: Direct database connectivity with pre-built query templates
- **Power BI Export**: Optimized Parquet and Excel exports for business intelligence
- **RFM Analysis**: Customer segmentation for targeted marketing
- **Automated Logging**: Comprehensive execution tracking and error reporting

## Repository Structure
\\\
 data/
    raw/                    # Original dataset
    processed/              # Cleaned data
 notebooks/
    01_sales_analysis.ipynb # Jupyter notebook for EDA
 reports/
    analysis_log.txt        # Execution logs
    powerbi_export_log.txt  # Power BI export logs
    *.csv                   # Analysis outputs
    *.png                   # Visualizations
    powerbi/                # Power BI exports (Parquet, Excel)
 src/
    analysis.py             # Core analysis script
    database.py             # SQL database connection module
    powerbi_export.py       # Power BI export utilities
    analysis_to_powerbi.py  # Complete pipeline
    sql_queries.sql         # SQL query templates
 requirements.txt
 .env.example                # Environment variables template
 .gitignore
 README.md
 POWERBI_SQL_SETUP.md        # Power BI & SQL integration guide
 UPGRADE_SUMMARY.md          # Changelog
\\\

## Quick Start

### 1. Setup Environment
\\\ash
# Create virtual environment (if not already created)
python -m venv .venv
.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
\\\

### 2. Basic Analysis
\\\ash
python src/analysis.py
\\\
Generates:
- \eports/analysis_log.txt\ - Detailed analysis output
- \eports/product_analysis.csv\ - Product metrics
- \eports/customer_rfm_analysis.csv\ - RFM segmentation
- \eports/regional_analysis.csv\ - Regional performance
- \eports/*.png\ - Visualizations

### 3. Power BI Pipeline
\\\ash
python src/analysis_to_powerbi.py
\\\
Generates optimized Power BI datasets:
- Parquet files (efficient, preserves data types)
- Excel workbooks (easy import)
- Metadata JSON (column information)

##  SQL & Database Integration

### Setup Database Connection
1. Copy \.env.example\ to \.env\
2. Fill in your database credentials
3. Use the database module:

\\\python
from src.database import SQLDatabase

db = SQLDatabase(db_type='mssql')
if db.connect():
    df = db.query_to_dataframe(\"SELECT * FROM Sales\")
    db.close()
\\\

### Use Pre-built SQL Queries
See \src/sql_queries.sql\ for templates:
- Sales analysis by region
- Top products by revenue
- Customer RFM segmentation
- Profitability analysis
- Shipping performance
- Data quality checks

##  Power BI Integration

### Method 1: Import Files (Recommended)
1. Open Power BI Desktop
2. **Get Data**  **Folder**
3. Select \eports/powerbi/\
4. Load Parquet or Excel files
5. Create visualizations

### Method 2: Direct SQL Connection
1. **Get Data**  **SQL Server**
2. Enter credentials from \.env\
3. Query database directly
4. Auto-refresh on schedule

### Method 3: Python Script (Advanced)
See \POWERBI_SQL_SETUP.md\ for detailed instructions

##  Analysis Outputs

### CSV Files
- \product_analysis.csv\ - Product sales, profit, profit margin
- \customer_rfm_analysis.csv\ - RFM metrics for segmentation
- \egional_analysis.csv\ - Regional performance metrics

### Visualizations
- \yearly_sales_trend.png\ - Sales by year
- \egional_sales.png\ - Sales by region

### Power BI Datasets
- \Sales_Summary\ - Regional performance
- \Top_20_Products\ - Product performance
- \Customer_RFM\ - Customer segmentation
- \Monthly_Trends\ - Time series analysis
- \Category_Performance\ - Category metrics

##  Key Insights
- **Best Region**: West (Highest Sales)
- **Top Product**: Canon imageCLASS Copier
- **Profit Warning**: Some 3D printers and large furniture sold at a loss
- **Customer Strategy**: Top ~10% of customers drive significant volume

##  Documentation
- **POWERBI_SQL_SETUP.md** - Complete Power BI & SQL integration guide
- **UPGRADE_SUMMARY.md** - Recent enhancements and improvements
- **reports/dashboard_design.md** - Dashboard specification
- **reports/executive_summary.md** - Business insights report

##  Advanced Usage

### Custom SQL Query
\\\python
from src.database import SQLDatabase

db = SQLDatabase()
db.connect()
query = \"\"\"
SELECT Region, SUM(Sales) as TotalSales
FROM Sales
GROUP BY Region
\"\"\"
df = db.query_to_dataframe(query)
db.close()
\\\

### Export Custom Dataset to Power BI
\\\python
from src.powerbi_export import PowerBIExporter

exporter = PowerBIExporter()
exporter.export_for_powerbi(my_dataframe, 'CustomDataset')
\\\

##  Environment Variables
Create \.env\ file:
\\\
DB_SERVER=your_server
DB_NAME=your_database
DB_USER=your_username
DB_PASSWORD=your_password
DB_TYPE=mssql
LOG_LEVEL=INFO
\\\

##  Troubleshooting

**Database Connection Error**: Check server name, credentials, firewall settings
**Module Import Error**: Run \pip install -r requirements.txt\
**Power BI Encoding Issue**: Use Parquet files for best compatibility
**Performance Slow**: Add database indexes on common query columns

##  Support
For issues, see \POWERBI_SQL_SETUP.md\ troubleshooting section
