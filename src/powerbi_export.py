"""
Power BI Export & Integration Module
Generate files and formats compatible with Power BI
"""

import pandas as pd
import logging
from pathlib import Path
import json
from datetime import datetime

logger = logging.getLogger(__name__)


class PowerBIExporter:
    """Generate Power BI compatible exports."""
    
    def __init__(self, output_dir='reports/powerbi'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def export_to_parquet(self, dataframe, filename):
        """Export DataFrame to Parquet format (efficient for Power BI)."""
        try:
            output_path = self.output_dir / f"{filename}.parquet"
            dataframe.to_parquet(output_path, index=False, compression='gzip')
            logger.info(f"Parquet file created: {output_path}")
            return output_path
        except Exception as e:
            logger.error(f"Parquet export failed: {e}")
            return None
    
    def export_to_excel_workbook(self, dataframes_dict, filename):
        """Export multiple DataFrames to Excel sheets."""
        try:
            output_path = self.output_dir / f"{filename}.xlsx"
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                for sheet_name, df in dataframes_dict.items():
                    df.to_excel(writer, sheet_name=sheet_name, index=False)
            logger.info(f"Excel workbook created: {output_path}")
            return output_path
        except Exception as e:
            logger.error(f"Excel export failed: {e}")
            return None
    
    def create_dataset_metadata(self, dataframe, dataset_name):
        """Create metadata JSON for Power BI dataset."""
        try:
            metadata = {
                "dataset_name": dataset_name,
                "created_date": datetime.now().isoformat(),
                "row_count": len(dataframe),
                "column_count": len(dataframe.columns),
                "columns": []
            }
            
            for col in dataframe.columns:
                col_info = {
                    "name": col,
                    "dtype": str(dataframe[col].dtype),
                    "non_null_count": int(dataframe[col].notna().sum()),
                    "null_count": int(dataframe[col].isna().sum())
                }
                metadata["columns"].append(col_info)
            
            metadata_path = self.output_dir / f"{dataset_name}_metadata.json"
            with open(metadata_path, 'w') as f:
                json.dump(metadata, f, indent=2)
            
            logger.info(f"Metadata created: {metadata_path}")
            return metadata_path
        except Exception as e:
            logger.error(f"Metadata creation failed: {e}")
            return None
    
    def export_for_powerbi(self, dataframe, dataset_name):
        """Complete export process for Power BI."""
        try:
            # Export to both formats
            parquet_path = self.export_to_parquet(dataframe, dataset_name)
            excel_path = self.export_to_excel_workbook({dataset_name: dataframe}, dataset_name)
            metadata_path = self.create_dataset_metadata(dataframe, dataset_name)
            
            summary = {
                "parquet": str(parquet_path),
                "excel": str(excel_path),
                "metadata": str(metadata_path)
            }
            
            logger.info(f"Power BI export completed for {dataset_name}")
            return summary
        except Exception as e:
            logger.error(f"Power BI export failed: {e}")
            return None


class PowerBIConnectionGuide:
    """Generate connection guide for Power BI."""
    
    @staticmethod
    def generate_guide():
        """Create Power BI connection documentation."""
        guide = """
# Power BI Connection Guide

## Method 1: Using CSV/Excel Files
1. Open Power BI Desktop
2. Select "Get Data" → "Excel" or "Text/CSV"
3. Navigate to `reports/` folder
4. Load the exported files
5. Transform data in Power Query if needed
6. Create visualizations

## Method 2: Using Parquet Files (Recommended)
1. In Power BI Desktop, click "Get Data"
2. Select "Parquet" or "Folder"
3. Point to `reports/powerbi/` directory
4. Parquet files load efficiently and preserve data types
5. Create your dashboard

## Method 3: Direct SQL Server Connection
1. Get Data → SQL Server
2. Enter server and database details
3. Use query editor to select tables
4. Reference queries in models

## Method 4: Using Python Script
1. Go to Settings → Options → Python scripting
2. Set Python installation path
3. Use `Get Data → Python Script`
4. Run analysis_to_powerbi.py script
5. Dataframes auto-load into Power BI

## File Locations
- CSV exports: `reports/`
- Parquet files: `reports/powerbi/`
- Excel workbooks: `reports/powerbi/`
- Metadata files: `reports/powerbi/*.json`

## Refresh Strategy
1. Schedule Python script to run daily
2. Export updated data to parquet/excel
3. Configure Power BI to refresh from files
4. Set automatic refresh schedule in Power BI Service

## Column Naming Best Practices
- Use clear, descriptive names
- Avoid special characters
- Use consistent formatting (e.g., Title Case)
- Include units in names when applicable
"""
        return guide


# Example usage
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    # Create sample data
    sample_data = pd.DataFrame({
        'Date': pd.date_range('2024-01-01', periods=100),
        'Sales': np.random.rand(100) * 10000,
        'Region': np.random.choice(['North', 'South', 'East', 'West'], 100)
    })
    
    # Export for Power BI
    exporter = PowerBIExporter()
    result = exporter.export_for_powerbi(sample_data, 'SalesData')
    print(f"Exported to: {result}")
    
    # Print connection guide
    print(PowerBIConnectionGuide.generate_guide())
