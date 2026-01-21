"""
Complete Analysis to Power BI Pipeline
Runs analysis and exports directly to Power BI formats
"""

import sys
import logging
from pathlib import Path

from src.analysis import (
    load_and_clean_data,
    analyze_sales_trends,
    analyze_product_performance,
    analyze_customers,
    analyze_regions
)
from src.powerbi_export import PowerBIExporter
import pandas as pd
import numpy as np

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Setup file logging
Path('reports').mkdir(exist_ok=True)
file_handler = logging.FileHandler('reports/powerbi_export_log.txt', encoding='utf-8')
file_handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
logger.addHandler(file_handler)


def create_powerbi_datasets(df):
    """Create optimized datasets for Power BI."""
    logger.info("Creating Power BI optimized datasets...")
    
    datasets = {}
    
    # 1. Sales Summary Dataset
    sales_summary = df.groupby('Region').agg({
        'Sales': 'sum',
        'Profit': 'sum',
        'Order ID': 'nunique',
        'Customer ID': 'nunique'
    }).reset_index()
    sales_summary.columns = ['Region', 'TotalSales', 'TotalProfit', 'OrderCount', 'CustomerCount']
    datasets['Sales_Summary'] = sales_summary
    
    # 2. Product Performance Dataset
    product_perf = df.groupby('Product Name').agg({
        'Sales': 'sum',
        'Profit': 'sum',
        'Quantity': 'sum'
    }).reset_index()
    product_perf['ProfitMargin'] = (product_perf['Profit'] / product_perf['Sales'] * 100).round(2)
    product_perf = product_perf.sort_values('Sales', ascending=False).head(20)
    datasets['Top_20_Products'] = product_perf
    
    # 3. Customer Segmentation Dataset
    customer_rfm = df.groupby('Customer ID').agg({
        'Order ID': 'nunique',
        'Sales': 'sum',
        'Order Date': 'max'
    }).reset_index()
    customer_rfm.columns = ['CustomerID', 'Frequency', 'Monetary', 'LastOrderDate']
    max_date = df['Order Date'].max()
    customer_rfm['Recency'] = (max_date - customer_rfm['LastOrderDate']).dt.days
    datasets['Customer_RFM'] = customer_rfm
    
    # 4. Time Series Dataset
    time_series = df.copy()
    time_series['Month'] = time_series['Order Date'].dt.to_period('M').astype(str)
    time_series = time_series.groupby('Month').agg({
        'Sales': 'sum',
        'Profit': 'sum',
        'Order ID': 'nunique'
    }).reset_index()
    time_series.columns = ['Month', 'Sales', 'Profit', 'OrderCount']
    datasets['Monthly_Trends'] = time_series
    
    # 5. Category Performance Dataset
    category_perf = df.groupby(['Category', 'Sub-Category']).agg({
        'Sales': 'sum',
        'Profit': 'sum',
        'Quantity': 'sum'
    }).reset_index()
    category_perf['ProfitMargin'] = (category_perf['Profit'] / category_perf['Sales'] * 100).round(2)
    datasets['Category_Performance'] = category_perf
    
    logger.info(f"Created {len(datasets)} datasets for Power BI")
    return datasets


def export_to_powerbi(datasets):
    """Export all datasets to Power BI formats."""
    logger.info("Exporting datasets to Power BI formats...")
    
    exporter = PowerBIExporter()
    export_summary = {}
    
    for dataset_name, df in datasets.items():
        try:
            result = exporter.export_for_powerbi(df, dataset_name)
            export_summary[dataset_name] = result
            logger.info(f"✓ Exported: {dataset_name}")
        except Exception as e:
            logger.error(f"✗ Failed to export {dataset_name}: {e}")
    
    return export_summary


def main():
    """Main execution pipeline."""
    try:
        logger.info("=" * 70)
        logger.info("ANALYSIS TO POWER BI PIPELINE - STARTING")
        logger.info("=" * 70)
        
        # Load and clean data
        logger.info("\nStep 1: Loading data...")
        df = load_and_clean_data('data/raw/superstore_sales.csv')
        
        # Run standard analysis
        logger.info("\nStep 2: Running analysis...")
        analyze_sales_trends(df)
        analyze_product_performance(df)
        analyze_customers(df)
        analyze_regions(df)
        
        # Create Power BI datasets
        logger.info("\nStep 3: Creating Power BI datasets...")
        datasets = create_powerbi_datasets(df)
        
        # Export to Power BI formats
        logger.info("\nStep 4: Exporting to Power BI formats...")
        export_summary = export_to_powerbi(datasets)
        
        # Summary
        logger.info("\n" + "=" * 70)
        logger.info("PIPELINE COMPLETE")
        logger.info("=" * 70)
        logger.info(f"\nExported {len(export_summary)} datasets:")
        for name, files in export_summary.items():
            logger.info(f"  • {name}")
            if files:
                logger.info(f"    - Parquet: {Path(files.get('parquet', '')).name}")
                logger.info(f"    - Excel: {Path(files.get('excel', '')).name}")
        
        logger.info("\n📊 Power BI Integration Complete!")
        logger.info("✓ Next steps:")
        logger.info("  1. Open Power BI Desktop")
        logger.info("  2. Get Data → Folder → Select 'reports/powerbi/'")
        logger.info("  3. Load parquet files or Excel workbooks")
        logger.info("  4. Create your dashboard!")
        logger.info("\n📖 See POWERBI_SQL_SETUP.md for detailed instructions")
        
        print("\n✅ Analysis and Power BI export complete!")
        print("📂 Check reports/powerbi/ for exported files")
        
        return True
        
    except Exception as e:
        logger.error(f"Pipeline failed: {e}", exc_info=True)
        print(f"\n❌ Pipeline failed: {e}")
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
