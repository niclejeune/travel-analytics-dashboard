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

Your CSV should contain these key sections:

### Variables & Values
- Total Addressable Audience (TAM)
- Average Trips per User per Year
- Average Ticket Value (€)
- Reachable Market %
- User Engagement %
- Booking Conversion %
- Transport Commission %
- Insurance Commission %
- Annual Growth Rate %
- CAC per User (€)

### Calculated Results
- Reachable Audience
- Engaged Users
- Bookers
- Total Booking Users
- Gross Transaction Volume (GTV)

### Revenue Streams
- Transport Commission
- Insurance Commission
- Fintech Affiliate Revenue
- Total Revenue (Year 1)
- Gross Profit

### Year Projections
- Year-by-year user growth
- Revenue projections
- Growth rates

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
