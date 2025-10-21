# Travel Revenue Dashboard

A comprehensive Streamlit dashboard template for analyzing travel business revenue projections, market sizing, and growth modeling. **This is a demo/template repository with sanitized sample data.**

## 🚀 Features

- **Interactive CSV Upload**: Import your own travel projection data
- **Dynamic Visualizations**: Revenue growth, user funnel, market breakdown charts
- **Real-time Calculations**: Adjust key metrics and see instant updates
- **Comprehensive KPIs**: User metrics, revenue streams, performance indicators
- **Market Analysis**: TAM (Total Addressable Market) calculations and projections

## 📊 Dashboard Sections

### Key Performance Indicators
- Total Addressable Market (TAM)
- User conversion funnel metrics
- Revenue breakdown by stream
- Performance metrics (CAC, payback ratio, etc.)

### Visualizations
- 5-year revenue growth projection
- User growth over time
- Revenue stream composition
- TAM breakdown by component
- User conversion funnel

### Interactive Controls
- Annual growth rate adjustment
- Market capture percentage
- Commission rates
- User engagement metrics

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd travel-revenue-dashboard
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the dashboard**
   ```bash
   streamlit run app.py
   ```

## 📁 Project Structure

```
travel-revenue-dashboard/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── demo_data/
│   └── sample_travel_projections.csv  # Demo data
└── venv/                          # Virtual environment (not in repo)
```

## 📈 Usage

1. **Upload Your Data**: Use the file uploader in the sidebar to upload your CSV file
2. **Download Sample**: If you don't have data, download the sample CSV template
3. **Adjust Parameters**: Use the sidebar controls to modify key assumptions
4. **Analyze Results**: View charts, KPIs, and projections

## 📋 Expected CSV Format

The dashboard supports two CSV formats:

### Option 1: Single CSV File
Upload one CSV with columns:
- `metric` - Metric name (e.g., 'tam', 'avg_trips', 'revenue_year1')
- `value` - Numeric value
- `description` - Description of the metric

### Option 2: Multiple CSV Files (Recommended)
Use separate files for different data types:

**`business_metrics.csv`** - Core business parameters:
- `tam` - Total Addressable Market
- `avg_trips` - Average trips per user per year
- `avg_ticket` - Average ticket value (€)
- `reachable_market_pct` - Reachable market percentage
- `user_engagement_pct` - User engagement percentage
- `booking_conversion_pct` - Booking conversion percentage
- `transport_commission_pct` - Transport commission percentage
- `insurance_commission_pct` - Insurance commission percentage
- `annual_growth_rate_pct` - Annual growth rate percentage
- `cac_per_user` - Cost of acquisition per user (€)

**`user_funnel.csv`** - User conversion data:
- `tam` - Total Addressable Market
- `reachable_audience` - Reachable Audience
- `engaged_users` - Engaged Users
- `bookers` - Bookers
- `total_booking_users` - Total Booking Users

**`revenue_streams.csv`** - Revenue breakdown:
- `transport_commission` - Transport Commission Revenue (€)
- `insurance_commission` - Insurance Commission Revenue (€)
- `fintech_affiliate` - Fintech Affiliate Revenue (€)
- `total_revenue_year1` - Total Revenue Year 1 (€)
- `gross_profit` - Gross Profit (€)

**`year_projections.csv`** - 5-year projections:
- `year` - Year (1-5)
- `users` - Number of users
- `revenue` - Revenue in €
- `growth_rate` - Growth rate percentage
- `notes` - Description

## 🎯 Use Cases

- **Travel Platform Startups**: Model revenue for booking platforms
- **Market Research**: Analyze travel market opportunities
- **Investment Analysis**: Present business models to investors
- **Strategic Planning**: Plan growth and market expansion
- **Consulting**: Client presentations and market analysis

## 🔧 Customization

The dashboard is designed to be easily customizable:

- **Add new metrics**: Extend the parsing function in `app.py`
- **Custom visualizations**: Add new charts using Plotly
- **Different industries**: Adapt for other business models
- **Enhanced analytics**: Add more sophisticated calculations

## 📊 Demo Data

The repository includes **sanitized sample data** showing a travel platform business model with:
- 100M total addressable market
- 3% market capture
- 100% annual growth rate
- Multiple revenue streams (transport, insurance, fintech)
- 5-year projections from €1.2M to €19.2M revenue

**⚠️ Important**: This repository contains only demo/template data. Upload your own CSV files for real analysis.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

Built with:
- [Streamlit](https://streamlit.io/) - Web app framework
- [Plotly](https://plotly.com/) - Interactive visualizations
- [Pandas](https://pandas.pydata.org/) - Data manipulation

---
