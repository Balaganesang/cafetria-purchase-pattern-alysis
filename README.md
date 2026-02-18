# Cafeteria Purchase Pattern Analysis

A Streamlit-based web application for analyzing and understanding customer purchasing patterns in cafeterias. This tool helps identify trends, associations between items, and customer segments to optimize inventory and marketing strategies.

## Features

### 📊 Overview Page
- **Dataset Management**: Upload your own transaction data or generate synthetic test data
- **Quick Statistics**: View total transactions, unique customers, and total revenue
- **Top Items Analysis**: Visualize best-selling items with customizable top-N filtering
- **Time Series**: Monitor daily revenue trends over time

### 🏪 Market Basket Analysis
- **Apriori Algorithm**: Discover frequently bought item combinations
- **Association Rules**: Identify strong product associations with confidence and lift metrics
- **Customizable Parameters**: Adjust minimum support and confidence thresholds
- **Export Results**: Download frequent itemsets and association rules as CSV

### 👥 RFM & Clustering Analysis
- **RFM Segmentation**: Recency, Frequency, Monetary analysis for customer segments
- **Customer Clustering**: K-means clustering to identify distinct customer groups
- **Behavioral Insights**: Understand customer loyalty and spending patterns

### 📤 Export Page
- **Multi-format Export**: Download analysis results as Excel or CSV files
- **Data Reports**: Generate comprehensive reports for sharing with stakeholders

## Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Balaganesang/cafetria-purchase-pattern-alysis.git
   cd cafetria-purchase-pattern-alysis
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`.

## Data Format

### Expected CSV Format
Upload your transaction data with the following columns:
- `invoice_id`: Unique transaction identifier
- `customer_id`: Unique customer identifier
- `date`: Transaction date (YYYY-MM-DD format)
- `items`: Items purchased, separated by pipes (e.g., `Tea|Sandwich|Juice`)
- `total`: Transaction total amount

**Example:**
```
invoice_id,customer_id,date,items,total
I001,C00001,2025-01-01,Tea|Sandwich,250.50
I002,C00002,2025-01-01,Coffee|Samosa,150.75
```

## Project Structure

```
cafeteria-purchase-pattern-analysis/
├── app.py                          # Main Streamlit app (home page)
├── pages/
│   ├── 1_Overview.py              # Overview and basic statistics
│   ├── 2_Market_Basket.py         # Market basket analysis
│   ├── 3_RFM_and_Clustering.py    # RFM & clustering analysis
│   └── 4_Export.py                # Export functionality
├── utils.py                        # Utility functions for data processing
├── requirements.txt               # Python dependencies
├── README.md                      # This file
└── smoke_test.py                  # Basic test suite
```

## Key Dependencies

| Package | Purpose |
|---------|---------|
| **streamlit** | Web application framework |
| **pandas** | Data manipulation and analysis |
| **numpy** | Numerical computing |
| **scikit-learn** | Machine learning algorithms |
| **mlxtend** | Market basket analysis (Apriori) |
| **matplotlib** | Data visualization |
| **openpyxl** | Excel export support |

## Usage Examples

### 1. Generate Sample Data
1. Open the app and go to **Home** page
2. Set parameters:
   - Number of customers: 1000
   - Days of history: 180
   - Avg transactions/day: 200
3. Click "Generate synthetic dataset"
4. Download the generated CSV if needed

### 2. Market Basket Analysis
1. Navigate to **Market Basket** page
2. Adjust minimum support (0.5% - 10%) and confidence (10% - 100%)
3. Click "Run Apriori"
4. Review frequent itemsets and association rules
5. Export results to CSV

### 3. Customer Segmentation
1. Go to **RFM and Clustering** page
2. View customer segments by purchasing behavior
3. Analyze cluster characteristics
4. Use insights for targeted strategies

### 4. Export Reports
1. Navigate to **Export** page
2. Select desired analysis results
3. Download as Excel or CSV

## Key Metrics

- **Support**: Percentage of transactions containing item(s)
- **Confidence**: Probability of Item B given Item A is purchased
- **Lift**: How much more (or less) likely Item B is purchased with Item A vs. independently
- **Recency**: Days since last purchase
- **Frequency**: Number of purchases in period
- **Monetary**: Total spending in period

## Testing

Run the smoke test to verify basic functionality:
```bash
python smoke_test.py
```

## Use Cases

- **Inventory Management**: Optimize stock levels based on item associations
- **Marketing Strategy**: Create targeted promotions for item combinations
- **Store Layout**: Place frequently bought items together
- **Customer Analysis**: Identify high-value customers and at-risk segments
- **Price Optimization**: Adjust pricing for frequently paired items

## Performance Tips

- **Large datasets** (>1M rows): Use streaming techniques or sampling
- **Slow analysis**: Increase minimum support threshold in Market Basket
- **Memory issues**: Filter data by date range first on Overview page

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Dataset not found" | Upload or generate data on Home page first |
| Apriori runs slowly | Increase minimum support threshold |
| Memory error | Reduce dataset size or filter by date |
| CSV upload fails | Verify correct column names and delimiter |

## Future Enhancements

- [ ] Time-based analysis (seasonal trends)
- [ ] Interactive network visualization for item relationships
- [ ] Real-time data integration
- [ ] Advanced segmentation using hierarchical clustering
- [ ] Predictive analytics for future purchases
- [ ] Mobile-friendly UI
- [ ] API for programmatic access

## Contributing

Contributions are welcome! Please feel free to fork the repository and submit pull requests.

## License

This project is open source and available under the MIT License.

## Author

**Balaganesang** - [GitHub Profile](https://github.com/Balaganesang)

## Support

For issues, questions, or suggestions, please open an issue on GitHub or contact the author.

---

**Last Updated**: February 2026

Made with ❤️ for data analysis enthusiasts
