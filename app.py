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
    
    # The CSV has unnamed columns, so we need to set proper column names
    if 'Unnamed: 0' in df.columns:
        df.columns = ['Variable', 'Description', 'Example (you can edit)', 'Unnamed_3', 'Unnamed_4', 'Stage', 'Result']
    return df

@st.cache_data
def parse_csv_data(df):
    """Parse the CSV data to extract key metrics and variables"""
    # Create a dictionary to store parsed values
    metrics = {}
    
    # Extract key variables from the CSV
    for _, row in df.iterrows():
        if pd.notna(row['Variable']) and pd.notna(row['Example (you can edit)']):
            var_name = row['Variable']
            var_value = row['Example (you can edit)']
            
            # Clean and convert values
            if var_name == 'Total Addressable Audience (TAM)':
                # Remove commas and convert to int
                metrics['tam'] = int(var_value.replace(',', ''))
            elif var_name == 'Average Trips per User per Year':
                metrics['avg_trips'] = float(var_value)
            elif var_name == 'Average Ticket Value (€)':
                # Remove € symbol and convert to float
                metrics['avg_ticket'] = float(var_value.replace('€', '').replace(',', ''))
            elif var_name == 'Reachable Market %':
                metrics['reachable_market_pct'] = float(var_value.replace('%', ''))
            elif var_name == 'User Engagement %':
                metrics['user_engagement_pct'] = float(var_value.replace('%', ''))
            elif var_name == 'Booking Conversion %':
                metrics['booking_conversion_pct'] = float(var_value.replace('%', ''))
            elif var_name == 'Repeat Users %':
                metrics['repeat_users_pct'] = float(var_value.replace('%', ''))
            elif var_name == 'Insurance Attach Rate %':
                metrics['insurance_attach_rate_pct'] = float(var_value.replace('%', ''))
            elif var_name == 'Avg. Insurance Value (€)':
                metrics['avg_insurance_value'] = float(var_value.replace('€', '').replace(',', ''))
            elif var_name == 'Insurance Commission %':
                metrics['insurance_commission_pct'] = float(var_value.replace('%', ''))
            elif var_name == 'Revolut Adoption %':
                metrics['revolut_adoption_pct'] = float(var_value.replace('%', ''))
            elif var_name == 'Revolut Payout (€)':
                metrics['revolut_payout'] = float(var_value.replace('€', '').replace(',', ''))
            elif var_name == 'Transport Commission %':
                metrics['transport_commission_pct'] = float(var_value.replace('%', ''))
            elif var_name == 'Market Capture %':
                metrics['market_capture_pct'] = float(var_value.replace('%', ''))
            elif var_name == 'Annual Growth Rate %':
                metrics['annual_growth_rate_pct'] = float(var_value.replace('%', ''))
            elif var_name == 'CAC per User (€)':
                metrics['cac_per_user'] = float(var_value.replace('€', '').replace(',', ''))
    
    # Extract calculated results
    for _, row in df.iterrows():
        if pd.notna(row['Stage']) and pd.notna(row['Result']):
            stage = row['Stage']
            result = row['Result']
            
            if stage == 'Reachable Audience':
                metrics['reachable_audience'] = int(result.replace(',', ''))
            elif stage == 'Engaged Users':
                metrics['engaged_users'] = int(result.replace(',', ''))
            elif stage == 'Bookers':
                metrics['bookers'] = int(result.replace(',', ''))
            elif stage == 'Repeat Users':
                metrics['repeat_users'] = int(result.replace(',', ''))
            elif stage == 'Total Booking Users':
                metrics['total_booking_users'] = int(result.replace(',', ''))
            elif stage == 'Total Bookings per Year':
                metrics['total_bookings_per_year'] = int(result.replace(',', ''))
            elif stage == 'Gross Transaction Volume (GTV)':
                metrics['gtv'] = float(result.replace('€', '').replace(',', ''))
    
    # Extract revenue data - look for rows where Variable column contains revenue info
    for _, row in df.iterrows():
        if pd.notna(row['Variable']) and pd.notna(row['Description']):
            var_name = row['Variable']
            var_value = row['Description']
            
            # Check if this is a revenue stream row
            if var_name == 'Revenue Stream':
                # The next rows will contain the revenue data
                continue
            elif var_name == 'Transport Commission':
                # Revenue data is in the 'Description' column for these rows
                if '€' in str(var_value):
                    metrics['transport_commission_revenue'] = float(str(var_value).replace('€', '').replace(',', '').replace('"', ''))
            elif var_name == 'Insurance Commission':
                if '€' in str(var_value):
                    metrics['insurance_commission_revenue'] = float(str(var_value).replace('€', '').replace(',', '').replace('"', ''))
            elif var_name == 'Fintech Affiliate Revenue':
                if '€' in str(var_value):
                    metrics['fintech_affiliate_revenue'] = float(str(var_value).replace('€', '').replace(',', '').replace('"', ''))
            elif var_name == 'Total Revenue (Year 1)':
                if '€' in str(var_value):
                    metrics['total_revenue_year1'] = float(str(var_value).replace('€', '').replace(',', '').replace('"', ''))
            elif var_name == 'Acquisition Cost (CAC Total)':
                if '€' in str(var_value):
                    metrics['acquisition_cost_total'] = float(str(var_value).replace('€', '').replace(',', '').replace('"', ''))
            elif var_name == 'Gross Profit':
                if '€' in str(var_value):
                    metrics['gross_profit'] = float(str(var_value).replace('€', '').replace(',', '').replace('"', ''))
            elif var_name == 'Revenue per User (€)':
                if '€' in str(var_value):
                    metrics['revenue_per_user'] = float(str(var_value).replace('€', '').replace(',', '').replace('"', ''))
            elif var_name == 'Payback Ratio':
                metrics['payback_ratio'] = float(var_value)
    
    # Extract year-by-year projections
    year_data = []
    for _, row in df.iterrows():
        # Check if this row has year data in the Variable column
        if pd.notna(row['Variable']) and 'Year' in str(row['Variable']):
            try:
                year_str = str(row['Variable'])
                if 'Year' in year_str and year_str != 'Year':  # Skip the header row
                    year = int(year_str.replace('Year ', ''))
                    # Get the corresponding values from the correct columns
                    users = row['Description'] if pd.notna(row['Description']) else 0
                    revenue = row['Example (you can edit)'] if pd.notna(row['Example (you can edit)']) else 0
                    growth_rate = row['Unnamed_3'] if pd.notna(row['Unnamed_3']) else '—'
                    
                    # Clean the data
                    if isinstance(users, str):
                        users = int(users.replace(',', '').replace('"', ''))
                    if isinstance(revenue, str):
                        revenue = float(revenue.replace('€', '').replace(',', '').replace('"', ''))
                    
                    year_data.append({
                        'Year': year,
                        'Users': users,
                        'Revenue': revenue,
                        'Growth_Rate': growth_rate
                    })
            except Exception as e:
                continue
    
    metrics['year_projections'] = year_data
    
    return metrics

# ------------------------------
# CSV UPLOAD
# ------------------------------
st.sidebar.header("📂 Data Import")

# File uploader
uploaded_file = st.sidebar.file_uploader(
    "Upload your CSV file", 
    type=["csv"],
    help="Upload your travel projections CSV file with columns: Variable, Description, Example (you can edit), Stage, Result"
)

# Show expected format
with st.sidebar.expander("📋 Expected CSV Format"):
    st.markdown("""
    Your CSV should contain these key sections:
    
    **Variables & Values:**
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
    
    **Calculated Results:**
    - Reachable Audience
    - Engaged Users
    - Bookers
    - Total Booking Users
    - Gross Transaction Volume (GTV)
    
    **Revenue Streams:**
    - Transport Commission
    - Insurance Commission
    - Fintech Affiliate Revenue
    - Total Revenue (Year 1)
    - Gross Profit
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
        df = load_csv('demo_data/sample_travel_projections.csv')
        metrics = parse_csv_data(df)
        st.sidebar.info("📄 Using demo data - upload your own CSV to customize")
    except FileNotFoundError:
        st.warning("""
        📋 **Please upload a CSV file**
        
        Use the file uploader above to upload your travel projections CSV file.
        """)
        
        # Provide sample CSV download
        st.sidebar.markdown("---")
        st.sidebar.subheader("📥 Download Sample CSV")
        
        # Create a sample CSV structure
        sample_data = {
            'Variable': [
                'Total Addressable Audience (TAM)',
                'Average Trips per User per Year', 
                'Average Ticket Value (€)',
                'Reachable Market %',
                'User Engagement %',
                'Booking Conversion %',
                'Transport Commission %',
                'Insurance Commission %',
                'Annual Growth Rate %',
                'CAC per User (€)'
            ],
            'Description': [
                'Backpackers + digital nomads worldwide',
                'How many trips a user takes per year',
                'Avg value per trip (flights, trains, etc.)',
                '% of TAM you can actually reach',
                '% of reachable who use the tool',
                '% of engaged users who book via platform',
                'Avg. partner commission on trips',
                'Your cut per policy',
                'Expected YoY user growth',
                'Acquisition cost per active user'
            ],
            'Example (you can edit)': [
                '81,800,000',
                '2.1',
                '€158.00',
                '3.00%',
                '15.00%',
                '8.00%',
                '3.00%',
                '10.00%',
                '150.00%',
                '€15.00'
            ],
            'Stage': [
                'Reachable Audience',
                'Engaged Users',
                'Bookers',
                'Repeat Users',
                'Total Booking Users',
                'Total Bookings per Year',
                'Gross Transaction Volume (GTV)',
                '',
                '',
                ''
            ],
            'Result': [
                '2,454,000',
                '368,100',
                '29,448',
                '19,141',
                '48,589',
                '102,037',
                '€16,121,896.56',
                '',
                '',
                ''
            ]
        }
        
        sample_df = pd.DataFrame(sample_data)
        csv_sample = sample_df.to_csv(index=False)
        
        st.sidebar.download_button(
            label="📥 Download Sample CSV",
            data=csv_sample,
            file_name="sample_travel_projections.csv",
            mime="text/csv",
            help="Download this sample CSV to see the expected format"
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
# Use CSV data for calculations
tam_gross = metrics.get('tam', tam_users) * metrics.get('avg_trips', avg_trips) * metrics.get('avg_ticket', avg_ticket)
tam_revenue = tam_gross * (metrics.get('transport_commission_pct', commission) / 100 + metrics.get('insurance_commission_pct', insurance_comm) / 100)
captured_revenue = tam_revenue * (metrics.get('market_capture_pct', market_capture) / 100)

# Use CSV year projections if available, otherwise calculate
if 'year_projections' in metrics and metrics['year_projections']:
    # Use actual CSV projections
    proj_df = pd.DataFrame(metrics['year_projections'])
    proj_df = proj_df.rename(columns={'Revenue': 'Revenue (€)'})
else:
    # Fallback to calculated projections
    years = np.arange(1, 6)
    revenues = [captured_revenue * ((1 + growth_rate / 100) ** (year - 1)) for year in years]
    proj_df = pd.DataFrame({"Year": years, "Revenue (€)": revenues})

# Get key metrics from CSV
total_revenue_year1 = metrics.get('total_revenue_year1', captured_revenue)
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
    st.dataframe(df, use_container_width=True)

st.markdown("---")
st.caption("© 2025 Nomad Travel Intelligence — Streamlit Dashboard Prototype")

