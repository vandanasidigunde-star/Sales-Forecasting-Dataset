# Sales Forecasting Analysis (SFA)

Sales Forecasting Analysis (SFA) uses historical sales data to identify trends, analyze business performance, and predict future sales using data analytics and visualization techniques. It helps businesses make informed decisions for inventory management, sales planning, and strategic growth.

## 📊 Dataset

`SFA.xlsx` contains order-level sales data with the following columns:

| Column | Description |
|---|---|
| Order Date | Date the order was placed |
| Ship Date | Date the order was shipped |
| Category | Product category (Furniture, Office Supplies, Technology) |
| Sub-Category | Product sub-category (e.g. Chairs, Binders, Phones) |
| Region | Sales region (East, West, Central, South) |
| State | US state |
| Segment | Customer segment (Consumer, Corporate, Home Office) |
| Quantity | Units sold |
| Discount | Discount applied (as a decimal, e.g. 0.2 = 20%) |
| Profit | Profit earned on the order |
| Sales | Total sale value |

## 🗂️ Repository Structure

```
.
├── SFA.xlsx                      # Raw dataset
├── sfa_eda.py                    # Main EDA script
├── EDA_Report.pdf                # Full written summary of findings
├── sfa_cleaned.csv               # Cleaned dataset (script output)
├── summary_by_category.csv       # Sales/profit summary by category
├── summary_by_region.csv         # Sales/profit summary by region
├── numeric_distributions.png/.pdf    # Distribution of Quantity, Discount, Profit, Sales
├── sales_by_category.png/.pdf        # Total sales per product category
├── profit_by_subcategory.png/.pdf    # Total profit per sub-category
├── sales_by_region.png/.pdf          # Total sales per region
├── discount_vs_profit.png/.pdf       # Discount vs. profit relationship
├── correlation_heatmap.png/.pdf      # Correlation between numeric fields
└── monthly_sales_trend.png/.pdf      # Sales trend over time
```

## ⚙️ Requirements

- Python 3.10+
- pandas
- numpy
- matplotlib
- seaborn
- openpyxl

## 🚀 Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/vandanasidigunde-star/Sales-Forecasting-Dataset.git
   cd Sales-Forecasting-Dataset
   ```

2. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate      # Mac/Linux
   venv\Scripts\activate         # Windows
   ```

3. Install dependencies:
   ```bash
   pip install pandas numpy matplotlib seaborn openpyxl
   ```

## ▶️ Usage

Run the EDA script:

```bash
python sfa_eda.py
```

This will:
- Load and clean `SFA.xlsx`
- Print summary statistics, missing values, and correlations to the terminal
- Generate charts (`.png` files) for sales/profit by category, region, and time trends
- Export cleaned data and summary tables as `.csv` files

## 📈 What the Analysis Covers

- Overview of dataset shape, types, and missing values
- Sales and profit breakdown by Category and Sub-Category
- Regional and state-level performance
- Customer segment analysis
- Discount vs. profit relationship (including loss-making orders)
- Monthly sales trends
- Top and bottom performing orders

See `EDA_Report.pdf` for the full write-up of insights and conclusions.

## 📄 License

This project is for personal/educational use. Add a license of your choice (e.g. MIT) if distributing publicly.
