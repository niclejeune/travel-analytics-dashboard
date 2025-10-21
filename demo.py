#!/usr/bin/env python3
"""
Demo script for Travel Revenue Dashboard
Shows how to use the dashboard with sample data
"""

import subprocess
import sys
import os

def main():
    print("🎯 Travel Revenue Dashboard Demo")
    print("=" * 50)
    
    print("\n📊 This dashboard helps you analyze:")
    print("• Travel business revenue projections")
    print("• Market sizing and opportunity analysis")
    print("• User conversion funnels")
    print("• Growth modeling and scenarios")
    
    print("\n🚀 Features:")
    print("• Interactive CSV upload")
    print("• Real-time parameter adjustment")
    print("• Comprehensive visualizations")
    print("• Multiple revenue stream analysis")
    
    print("\n📈 Sample Data Includes:")
    print("• 100M Total Addressable Market")
    print("• 3% Market Capture Rate")
    print("• 100% Annual Growth Rate")
    print("• Multiple Revenue Streams:")
    print("  - Transport Commission (4%)")
    print("  - Insurance Commission (12%)")
    print("  - Fintech Affiliate Revenue")
    
    print("\n🎯 5-Year Projections:")
    print("• Year 1: €1.2M revenue, 59K users")
    print("• Year 2: €2.4M revenue, 119K users")
    print("• Year 3: €4.8M revenue, 238K users")
    print("• Year 4: €9.6M revenue, 475K users")
    print("• Year 5: €19.2M revenue, 950K users")
    
    print("\n🛠️ Getting Started:")
    print("1. Upload your own CSV file, or")
    print("2. Use the demo data to explore features")
    print("3. Adjust parameters in the sidebar")
    print("4. Analyze the interactive charts")
    
    print("\n📋 Expected CSV Format:")
    print("Option 1: Single CSV with columns:")
    print("• metric, value, description")
    print("Option 2: Multiple CSV files:")
    print("• business_metrics.csv - Core parameters")
    print("• user_funnel.csv - User conversion data")
    print("• revenue_streams.csv - Revenue breakdown")
    print("• year_projections.csv - 5-year projections")
    
    print("\n🌐 Use Cases:")
    print("• Travel platform startups")
    print("• Market research and analysis")
    print("• Investment presentations")
    print("• Strategic business planning")
    print("• Consulting and advisory services")
    
    print("\n" + "=" * 50)
    print("Ready to launch the dashboard!")
    
    # Ask if user wants to start the dashboard
    response = input("\n🚀 Start the dashboard now? (y/n): ").lower().strip()
    
    if response in ['y', 'yes']:
        print("\n🔄 Starting Streamlit dashboard...")
        try:
            subprocess.run(["streamlit", "run", "app.py"], check=True)
        except subprocess.CalledProcessError:
            print("❌ Failed to start dashboard. Make sure Streamlit is installed.")
            print("Run: pip install streamlit")
        except FileNotFoundError:
            print("❌ Streamlit not found. Please install it first:")
            print("pip install streamlit")
    else:
        print("\n📝 To start the dashboard later, run:")
        print("streamlit run app.py")

if __name__ == "__main__":
    main()
