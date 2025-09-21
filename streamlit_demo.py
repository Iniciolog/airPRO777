import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Streamlit Demo",
    page_icon="🎨",
    layout="wide"
)

# Main title
st.title("🎨 Streamlit Interactive Demo")
st.markdown("**Welcome to the Streamlit preview test application!**")

# Sidebar
st.sidebar.title("📊 Controls")
st.sidebar.markdown("Use these controls to interact with the demo:")

# Interactive widgets
chart_type = st.sidebar.selectbox(
    "Choose chart type:",
    ["Line Chart", "Bar Chart", "Scatter Plot"]
)

num_points = st.sidebar.slider("Number of data points:", 10, 100, 50)

# Generate sample data
np.random.seed(42)
data = pd.DataFrame({
    'x': range(num_points),
    'y': np.random.randn(num_points).cumsum(),
    'category': np.random.choice(['A', 'B', 'C'], num_points)
})

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader(f"📈 {chart_type}")
    
    if chart_type == "Line Chart":
        fig = px.line(data, x='x', y='y', color='category', title="Interactive Line Chart")
    elif chart_type == "Bar Chart":
        fig = px.bar(data.groupby('category')['y'].sum().reset_index(), 
                     x='category', y='y', title="Category Bar Chart")
    else:  # Scatter Plot
        fig = px.scatter(data, x='x', y='y', color='category', title="Scatter Plot")
    
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("📊 Data Summary")
    st.metric("Total Points", num_points)
    st.metric("Mean Value", f"{data['y'].mean():.2f}")
    st.metric("Std Deviation", f"{data['y'].std():.2f}")
    
    st.subheader("🔍 Raw Data")
    st.dataframe(data.head(10), use_container_width=True)

# Feature showcase
st.markdown("---")
st.subheader("✨ Streamlit Features Demonstrated")

feature_cols = st.columns(3)

with feature_cols[0]:
    st.markdown("""
    **🎛️ Interactive Widgets**
    - Selectbox
    - Slider
    - Dynamic updates
    """)

with feature_cols[1]:
    st.markdown("""
    **📊 Data Visualization** 
    - Plotly charts
    - Real-time updates
    - Multiple chart types
    """)

with feature_cols[2]:
    st.markdown("""
    **🎨 Layout Control**
    - Columns
    - Sidebar
    - Responsive design
    """)

# Success message
st.success("🎉 Streamlit web preview is working correctly!")