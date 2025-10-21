import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ------------------------------
# PAGE CONFIG
# ------------------------------
st.set_page_config(
    page_title="Travel Revenue Model Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ------------------------------
# LOAD CSV
# ------------------------------
@st.cache_data
def load_csv(file_input):
    """Load CSV from either uploaded file or file path"""
    if hasattr(file_input, 'read'):  # It's an uploaded file
        df = pd.read_csv(file_input)
    else:  # It's a file path
        df = pd.read_csv(file_input)
    return df

@st.cache_data
def load_demo_data():
    """Load all demo CSV files and combine into metrics"""
    metrics = {}
    
    # Load business metrics
    try:
        business_df = pd.read_csv('demo_data/business_metrics.csv')
        for _, row in business_df.iterrows():
            metrics[row['metric']] = row['value']
    except:
        pass
    
    # Load user funnel
    try:
        funnel_df = pd.read_csv('demo_data/user_funnel.csv')
        for _, row in funnel_df.iterrows():
            metrics[row['stage']] = row['users']
    except:
        pass
    
    # Load revenue streams
    try:
        revenue_df = pd.read_csv('demo_data/revenue_streams.csv')
        for _, row in revenue_df.iterrows():
            metrics[row['revenue_stream']] = row['amount']
    except:
        pass
    
    # Load year projections
    try:
        projections_df = pd.read_csv('demo_data/year_projections.csv')
        year_data = []
        for _, row in projections_df.iterrows():
            year_data.append({
                'Year': int(row['year']),
                'Users': int(row['users']),
                'Revenue': float(row['revenue']),
                'Growth_Rate': str(row['growth_rate']) + '%' if row['growth_rate'] > 0 else '—'
            })
        metrics['year_projections'] = year_data
    except:
        metrics['year_projections'] = []
    
    return metrics

@st.cache_data
def parse_csv_data(df):
    """Parse uploaded CSV data - simplified for single file uploads"""
    metrics = {}
    
    # For uploaded files, try to extract basic metrics
    # This is a simplified parser for user-uploaded files
    for col in df.columns:
        if 'revenue' in col.lower() or 'tam' in col.lower():
            # Try to extract numeric values
            for _, row in df.iterrows():
                for val in row:
                    if pd.notna(val) and isinstance(val, (int, float)):
                        if val > 1000:  # Likely a meaningful metric
                            metrics[f'uploaded_{col}'] = val
                            break
    
    return metrics

# ------------------------------
# CSV UPLOAD
# ------------------------------
st.sidebar.header("📂 Data Import")

# File uploader
uploaded_file = st.sidebar.file_uploader(
    "Upload your CSV file", 
    type=["csv"],
    help="Upload your travel projections CSV file. Expected format: metric,value,description columns"
)

# Show expected format
with st.sidebar.expander("📋 Expected CSV Format"):
    st.markdown("""
    **Option 1: Single CSV with columns:**
    - `metric` - Metric name (e.g., 'tam', 'avg_trips')
    - `value` - Numeric value
    - `description` - Description of the metric
    
    **Option 2: Multiple CSV files:**
    - `business_metrics.csv` - Core business parameters
    - `user_funnel.csv` - User conversion data
    - `revenue_streams.csv` - Revenue breakdown
    - `year_projections.csv` - 5-year projections
    
    **Download sample files below to see the exact format.**
    """)

# Load CSV data
if uploaded_file is not None:
    try:
        df = load_csv(uploaded_file)
        metrics = parse_csv_data(df)
        st.sidebar.success("✅ CSV file loaded successfully!")
    except Exception as e:
        st.error(f"Error loading CSV file: {str(e)}")
        st.stop()
else:
    # Try to load demo data as fallback
    try:
        metrics = load_demo_data()
        st.sidebar.info("📄 Using demo data - upload your own CSV to customize")
    except FileNotFoundError:
        st.warning("""
        📋 **Please upload a CSV file**
        
        Use the file uploader above to upload your travel projections CSV file.
        """)
        
        # Provide sample CSV downloads
        st.sidebar.markdown("---")
        st.sidebar.subheader("📥 Download Sample Files")
        
        # Business metrics sample
        business_sample = pd.read_csv('demo_data/business_metrics.csv')
        business_csv = business_sample.to_csv(index=False)
        
        st.sidebar.download_button(
            label="📊 Business Metrics CSV",
            data=business_csv,
            file_name="business_metrics.csv",
            mime="text/csv",
            help="Download business metrics template"
        )
        
        # Year projections sample
        projections_sample = pd.read_csv('demo_data/year_projections.csv')
        projections_csv = projections_sample.to_csv(index=False)
        
        st.sidebar.download_button(
            label="📈 Year Projections CSV",
            data=projections_csv,
            file_name="year_projections.csv",
            mime="text/csv",
            help="Download year projections template"
        )
        
        st.stop()

# ------------------------------
# SIDEBAR CONTROLS
# ------------------------------
st.sidebar.header("⚙️ Model Controls")

# Use values from CSV as defaults
growth_rate = st.sidebar.slider(
    "Annual Growth Rate (%)", 
    0, 200, 
    int(metrics.get('annual_growth_rate_pct', 150)), 
    step=10
)
market_capture = st.sidebar.slider(
    "Market Capture (%)", 
    0.1, 10.0, 
    metrics.get('market_capture_pct', 3.0), 
    step=0.1
)
commission = st.sidebar.slider(
    "Transport Commission (%)", 
    1.0, 10.0, 
    metrics.get('transport_commission_pct', 3.0), 
    step=0.5
)
insurance_comm = st.sidebar.slider(
    "Insurance Commission (%)", 
    5.0, 20.0, 
    metrics.get('insurance_commission_pct', 10.0), 
    step=1.0
)
avg_ticket = st.sidebar.number_input(
    "Average Ticket Value (€)", 
    50, 500, 
    int(metrics.get('avg_ticket', 158)), 
    step=10
)
avg_trips = st.sidebar.number_input(
    "Average Trips per User per Year", 
    1, 10, 
    int(metrics.get('avg_trips', 2)), 
    step=1
)
tam_users = st.sidebar.number_input(
    "Total Addressable Audience", 
    1_000_000, 100_000_000, 
    metrics.get('tam', 81_800_000), 
    step=1_000_000
)

# ------------------------------
# HEADER
# ------------------------------
st.title("💼 Travel Revenue Dashboard")
st.markdown("""
Visualize **Backpacker + Digital Nomad** travel revenues and growth.
Use the sidebar to tweak key assumptions dynamically.
""")

# ------------------------------
# CALCULATIONS
# ------------------------------
# Use CSV data for calculations - but don't use TAM for projections
tam_gross = metrics.get('tam', tam_users) * metrics.get('avg_trips', avg_trips) * metrics.get('avg_ticket', avg_ticket)
tam_revenue = tam_gross * (metrics.get('transport_commission_pct', commission) / 100 + metrics.get('insurance_commission_pct', insurance_comm) / 100)
captured_revenue = tam_revenue * (metrics.get('market_capture_pct', market_capture) / 100)

# Always use CSV year projections if available
if 'year_projections' in metrics and metrics['year_projections']:
    # Use actual CSV projections - this is the correct data
    proj_df = pd.DataFrame(metrics['year_projections'])
    proj_df = proj_df.rename(columns={'Revenue': 'Revenue (€)'})
    # Use Year 1 revenue from CSV for calculations
    year1_revenue = metrics.get('total_revenue_year1', 0)
    if year1_revenue == 0 and len(proj_df) > 0:
        year1_revenue = proj_df.iloc[0]['Revenue (€)']
else:
    # Fallback to calculated projections (shouldn't happen with demo data)
    years = np.arange(1, 6)
    revenues = [captured_revenue * ((1 + growth_rate / 100) ** (year - 1)) for year in years]
    proj_df = pd.DataFrame({"Year": years, "Revenue (€)": revenues})
    year1_revenue = captured_revenue

# Get key metrics from CSV - use actual CSV values, not calculated TAM values
total_revenue_year1 = metrics.get('total_revenue_year1', year1_revenue)
gross_profit = metrics.get('gross_profit', total_revenue_year1 * 0.2)
revenue_per_user = metrics.get('revenue_per_user', total_revenue_year1 / metrics.get('total_booking_users', 1000))
payback_ratio = metrics.get('payback_ratio', 1.26)

# ------------------------------
# KPI CARDS
# ------------------------------
col1, col2, col3, col4 = st.columns(4)

# TAM and Revenue metrics
col1.metric("🌍 Total Addressable Market (TAM)", f"€{tam_gross/1e9:.2f}B")
col2.metric("💰 TAM Revenue Potential", f"€{tam_revenue/1e6:.1f}M")
col3.metric("🎯 Year 1 Revenue", f"€{total_revenue_year1/1e6:.2f}M")
col4.metric("💵 Gross Profit", f"€{gross_profit/1e6:.2f}M")

# Additional metrics row
st.subheader("📊 Key Performance Indicators")
col1, col2, col3, col4 = st.columns(4)

# User metrics from CSV
total_booking_users = metrics.get('total_booking_users', 0)
engaged_users = metrics.get('engaged_users', 0)
bookers = metrics.get('bookers', 0)
gtv = metrics.get('gtv', 0)

col1.metric("👥 Total Booking Users", f"{total_booking_users:,}")
col2.metric("🎯 Engaged Users", f"{engaged_users:,}")
col3.metric("💳 Bookers", f"{bookers:,}")
col4.metric("💎 Gross Transaction Volume", f"€{gtv/1e6:.2f}M")

# Revenue breakdown
st.subheader("💰 Revenue Breakdown")
col1, col2, col3, col4 = st.columns(4)

transport_revenue = metrics.get('transport_commission_revenue', 0)
insurance_revenue = metrics.get('insurance_commission_revenue', 0)
fintech_revenue = metrics.get('fintech_affiliate_revenue', 0)
cac_total = metrics.get('acquisition_cost_total', 0)

col1.metric("🚗 Transport Commission", f"€{transport_revenue/1e3:.1f}K")
col2.metric("🛡️ Insurance Commission", f"€{insurance_revenue/1e3:.1f}K")
col3.metric("💳 Fintech Affiliate", f"€{fintech_revenue/1e3:.1f}K")
col4.metric("📈 CAC Total", f"€{cac_total/1e3:.1f}K")

# Performance metrics
st.subheader("📈 Performance Metrics")
col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Revenue per User", f"€{revenue_per_user:.2f}")
col2.metric("🔄 Payback Ratio", f"{payback_ratio:.2f}")
col3.metric("📊 Gross Profit Margin", f"{(gross_profit/total_revenue_year1*100):.1f}%")
col4.metric("🎯 CAC per User", f"€{metrics.get('cac_per_user', 15):.2f}")

# ------------------------------
# CHARTS
# ------------------------------
st.subheader("📈 5-Year Projected Revenue Growth")

# Revenue growth chart
fig = px.area(
    proj_df,
    x="Year",
    y="Revenue (€)",
    title="Projected Revenue Growth (5-Year)",
    template="plotly_white",
    color_discrete_sequence=["#4CAF50"],
)
fig.update_traces(mode="lines+markers", line=dict(width=3))
fig.update_layout(
    yaxis_title="Revenue (€)",
    xaxis_title="Year",
    hovermode='x unified'
)
st.plotly_chart(fig, use_container_width=True)

# User growth chart if data available
if 'Users' in proj_df.columns:
    st.subheader("👥 User Growth Projection")
    fig_users = px.line(
        proj_df,
        x="Year",
        y="Users",
        title="Projected User Growth (5-Year)",
        template="plotly_white",
        color_discrete_sequence=["#2196F3"],
    )
    fig_users.update_traces(mode="lines+markers", line=dict(width=3))
    fig_users.update_layout(
        yaxis_title="Number of Users",
        xaxis_title="Year",
        hovermode='x unified'
    )
    st.plotly_chart(fig_users, use_container_width=True)

# Revenue breakdown pie chart
st.subheader("💰 Revenue Stream Breakdown")
revenue_breakdown = pd.DataFrame({
    "Revenue Stream": ["Transport Commission", "Insurance Commission", "Fintech Affiliate"],
    "Revenue (€)": [
        transport_revenue,
        insurance_revenue,
        fintech_revenue
    ]
})

fig2 = px.pie(
    revenue_breakdown,
    values="Revenue (€)",
    names="Revenue Stream",
    title="Year 1 Revenue Composition",
    color_discrete_sequence=px.colors.qualitative.Pastel
)
st.plotly_chart(fig2, use_container_width=True)

# TAM Composition
st.subheader("🌐 TAM Breakdown by Component")
tam_breakdown = pd.DataFrame({
    "Component": ["Transport Commissions", "Insurance Markup"],
    "Revenue (€)": [
        tam_gross * (metrics.get('transport_commission_pct', commission) / 100),
        tam_gross * (metrics.get('insurance_commission_pct', insurance_comm) / 100)
    ]
})
fig3 = px.pie(
    tam_breakdown,
    values="Revenue (€)",
    names="Component",
    title="TAM Revenue Composition",
    color_discrete_sequence=px.colors.qualitative.Set2
)
st.plotly_chart(fig3, use_container_width=True)

# User funnel visualization
st.subheader("🎯 User Conversion Funnel")
funnel_data = pd.DataFrame({
    "Stage": ["TAM", "Reachable Audience", "Engaged Users", "Bookers", "Total Booking Users"],
    "Users": [
        metrics.get('tam', 0),
        metrics.get('reachable_audience', 0),
        metrics.get('engaged_users', 0),
        metrics.get('bookers', 0),
        metrics.get('total_booking_users', 0)
    ]
})

fig4 = px.funnel(
    funnel_data,
    x="Users",
    y="Stage",
    title="User Conversion Funnel",
    template="plotly_white",
    color_discrete_sequence=["#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4", "#FFEAA7"]
)
fig4.update_layout(
    xaxis_title="Number of Users",
    yaxis_title="Conversion Stage"
)
st.plotly_chart(fig4, use_container_width=True)

# ------------------------------
# DATA EXPLORER
# ------------------------------
st.subheader("📄 CSV Data Summary")

# Show key variables and their values
st.subheader("🔧 Model Variables")
variables_df = pd.DataFrame([
    {"Variable": "Total Addressable Audience (TAM)", "Value": f"{metrics.get('tam', 0):,}", "Unit": "users"},
    {"Variable": "Average Trips per User per Year", "Value": f"{metrics.get('avg_trips', 0):.1f}", "Unit": "trips"},
    {"Variable": "Average Ticket Value", "Value": f"€{metrics.get('avg_ticket', 0):.2f}", "Unit": "per trip"},
    {"Variable": "Reachable Market %", "Value": f"{metrics.get('reachable_market_pct', 0):.1f}%", "Unit": "of TAM"},
    {"Variable": "User Engagement %", "Value": f"{metrics.get('user_engagement_pct', 0):.1f}%", "Unit": "of reachable"},
    {"Variable": "Booking Conversion %", "Value": f"{metrics.get('booking_conversion_pct', 0):.1f}%", "Unit": "of engaged"},
    {"Variable": "Transport Commission %", "Value": f"{metrics.get('transport_commission_pct', 0):.1f}%", "Unit": "of booking"},
    {"Variable": "Insurance Commission %", "Value": f"{metrics.get('insurance_commission_pct', 0):.1f}%", "Unit": "of insurance"},
    {"Variable": "Annual Growth Rate %", "Value": f"{metrics.get('annual_growth_rate_pct', 0):.1f}%", "Unit": "YoY"},
    {"Variable": "CAC per User", "Value": f"€{metrics.get('cac_per_user', 0):.2f}", "Unit": "per user"}
])

st.dataframe(variables_df, use_container_width=True)

# Show year projections table
if 'year_projections' in metrics and metrics['year_projections']:
    st.subheader("📈 5-Year Projections")
    projections_df = pd.DataFrame(metrics['year_projections'])
    projections_df['Revenue (€)'] = projections_df['Revenue'].apply(lambda x: f"€{x:,.2f}")
    projections_df['Users'] = projections_df['Users'].apply(lambda x: f"{x:,}")
    st.dataframe(projections_df[['Year', 'Users', 'Revenue (€)', 'Growth_Rate']], use_container_width=True)

# Show raw CSV data
with st.expander("📋 View Raw CSV Data"):
    if uploaded_file is not None:
        st.dataframe(load_csv(uploaded_file), use_container_width=True)
    else:
        st.info("Upload a CSV file to view raw data here")

st.markdown("---")
st.caption("© 2025 Nomad Travel Intelligence — Streamlit Dashboard Prototype")

