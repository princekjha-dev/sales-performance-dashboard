import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
import logging
from pathlib import Path

warnings.filterwarnings('ignore')

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def load_and_clean_data(filepath):
    """Load and clean data with enhanced error handling."""
    logger.info("Loading data...")
    try:
        df = pd.read_csv(filepath, encoding='latin1')
    except Exception as e:
        logger.warning(f"Latin1 encoding failed: {e}. Trying UTF-8...")
        df = pd.read_csv(filepath, encoding='utf-8')
        
    # Remove BOM characters from column names
    df.columns = df.columns.str.replace('∩╗┐', '', regex=False)
    
    logger.info(f"Data shape: {df.shape}")
    logger.info(f"Columns: {df.columns.tolist()}")
    
    # Date conversion
    date_cols = [col for col in df.columns if 'Date' in col]
    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors='coerce')
        
    # Cleaning - Drop duplicates
    dupes = df.duplicated().sum()
    if dupes > 0:
        df = df.drop_duplicates()
        logger.info(f"Dropped {dupes} duplicates.")
    
    # Check for null values
    null_counts = df.isnull().sum()
    if null_counts.sum() > 0:
        logger.warning(f"Null values found:\n{null_counts[null_counts > 0]}")
        
    return df

def analyze_sales_trends(df):
    """Analyze sales trends by month and year."""
    logger.info("\n--- Sales Trends ---")
    df['Month'] = df['Order Date'].dt.to_period('M')
    monthly_sales = df.groupby('Month')['Sales'].sum()
    
    logger.info("Top 5 Months by Sales:")
    logger.info(f"\n{monthly_sales.sort_values(ascending=False).head()}")
    
    logger.info("\nYearly Sales:")
    df['Year'] = df['Order Date'].dt.year
    yearly_sales = df.groupby('Year')['Sales'].sum()
    logger.info(f"\n{yearly_sales}")
    
    # Generate visualization
    fig, ax = plt.subplots(figsize=(10, 6))
    yearly_sales.plot(kind='bar', ax=ax, color='steelblue')
    ax.set_title('Yearly Sales Trend')
    ax.set_ylabel('Sales ($)')
    ax.set_xlabel('Year')
    plt.tight_layout()
    plt.savefig('reports/yearly_sales_trend.png', dpi=300)
    plt.close()

def analyze_product_performance(df):
    """Analyze product performance metrics."""
    logger.info("\n--- Product Performance ---")
    product_profile = df.groupby('Product Name').agg({'Sales': 'sum', 'Profit': 'sum', 'Quantity': 'sum'}).reset_index()
    product_profile['Profit Margin %'] = (product_profile['Profit'] / product_profile['Sales'] * 100).round(2)
    
    logger.info("\nTop 5 Products by Sales:")
    logger.info(f"\n{product_profile.sort_values('Sales', ascending=False).head()}")
    
    logger.info("\nBottom 5 Products by Profit:")
    logger.info(f"\n{product_profile.sort_values('Profit', ascending=True).head()}")
    """Analyze customer behavior and segmentation."""
    logger.info("\n--- Customer Segmentation ---")
    customer_group = df.groupby('Customer ID').agg({
        'Order ID': 'nunique',
        'Sales': 'sum',
        'Order Date': 'max'
    })
    customer_group.columns = ['Frequency', 'Monetary', 'LastOrderDate']
    
    # Recency
    max_date = df['Order Date'].max()
    customer_group['Recency'] = (max_date - customer_group['LastOrderDate']).dt.days
    
    logger.info("\nCustomer Summary:")
    logger.info(f"\n{customer_group.describe()}")
    
    logger.info("\nTop 5 Customers by CLV (Monetary):")
    logger.info(f"\n{customer_group.sort_values('Monetary', ascending=False).head()}")
    
    # RFM Segmentation
    customer_group.to_csv('reports/customer_rfm_analysis.csv')
    logger.info("Customer RFM data saved to reports/customer_rfm_analysis.csv"e']).dt.days
    
    print("Customer Summary (Desc):")
    print(customer_group.describe())
    """Analyze regional performance."""
    logger.info("\n--- Regional Performance ---")
    region_perf = df.groupby('Region').agg({'Sales': 'sum', 'Profit': 'sum', 'Order ID': 'nunique'})
    region_perf.columns = ['Sales', 'Profit', 'Orders']
    region_perf['Profit Margin %'] = (region_perf['Profit'] / region_perf['Sales'] * 100).round(2)
    try:
        # Ensure reports directory exists
        Path('reports').mkdir(exist_ok=True)
        
        # Setup file logging
        file_handler = logging.FileHandler('reports/analysis_log.txt', encoding='utf-8')
        file_handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
        logger.addHandler(file_handler)
        
        logger.info("=" * 60)
        logger.info("SUPERSTORE SALES ANALYSIS - STARTING")
        logger.info("=" * 60)
        
        df = load_and_clean_data('data/raw/superstore_sales.csv')
        analyze_sales_trends(df)
        analyze_product_performance(df)
        analyze_customers(df)
        analyze_regions(df)
        
        logger.info("\n" + "=" * 60)
        logger.info("ANALYSIS COMPLETE")
        logger.info("=" * 60)
        logger.info("Reports and visualizations saved to reports/")
        print("✓ Analysis complete. Check reports/analysis_log.txt for details.")
        
    except Exception as e:
        logger.error(f"Error during analysis: {e}", exc_info=True)
        print(f"✗ Analysis failed: {e}
def analyze_regions(df):
    print("\n--- Regional Performance ---")
    region_perf = df.groupby('Region').agg({'Sales': 'sum', 'Profit': 'sum', 'Order ID': 'nunique'})
    print(region_perf.sort_values('Sales', ascending=False))

if __name__ == "__main__":
    import sys
    
    # Redirect stdout to a file
    with open('reports/analysis_log.txt', 'w', encoding='utf-8') as f:
        sys.stdout = f
        
        df = load_and_clean_data('data/raw/superstore_sales.csv')
        analyze_sales_trends(df)
        analyze_product_performance(df)
        analyze_customers(df)
        analyze_regions(df)
        
    # Reset stdout
    sys.stdout = sys.__stdout__
    print("Analysis complete. Check reports/analysis_log.txt")
