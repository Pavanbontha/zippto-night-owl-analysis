import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Zippto Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl Analytics")
st.subheader("Midnight–4 AM Grocery Delivery Performance")
st.markdown("---")

st.markdown("""
This dashboard analyses Zippto's night delivery operations,
customer behaviour, unit economics, and free-delivery experiment
across four cities.
""")

st.header("📊 Key Business Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Unique Delivered Orders", "316,981")
col2.metric("Night Order Share", "9.26%")
col3.metric("Night Repeat Rate", "85.72%")
col4.metric("Night Refund Rate", "4.63%")

st.markdown("---")

st.header("☀️ Day vs 🌙 Night Performance")

performance = pd.DataFrame({
    "Metric": [
        "Gross AOV (₹)",
        "On-time Delivery (%)",
        "Contribution per Order (₹)",
        "Refund Rate (%)"
    ],
    "Day": [576.04, 66.55, 97.17, 2.77],
    "Night": [475.08, 80.31, -22.78, 4.63]
})

st.dataframe(performance, use_container_width=True, hide_index=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Average Order Value")
    st.bar_chart(
        performance.set_index("Metric")[["Day", "Night"]].iloc[[0]]
    )

with col2:
    st.subheader("On-time Delivery")
    st.bar_chart(
        performance.set_index("Metric")[["Day", "Night"]].iloc[[1]]
    )

st.markdown("---")

st.header("🏙️ City-wise Night Contribution")

city_data = pd.DataFrame({
    "City": ["Hyderabad", "Gurugram", "Mumbai", "Bengaluru"],
    "Night Orders": [5061, 5239, 8973, 10070],
    "Contribution per Order (₹)": [-53.96, -52.41, -10.43, -2.68]
})

st.bar_chart(
    city_data.set_index("City")[["Contribution per Order (₹)"]]
)

st.dataframe(city_data, use_container_width=True, hide_index=True)

st.markdown("---")

st.header("🧪 Free-Delivery Experiment")

experiment = pd.DataFrame({
    "Group": ["Control", "Free Delivery"],
    "Night Orders per Assigned User": [0.6501, 0.7467],
    "Contribution per Order (₹)": [61.99, 37.26],
    "Conversion Rate (%)": [21.18, 21.53]
})

col1, col2 = st.columns(2)

col1.metric(
    "Night Order Frequency Lift",
    "+14.85%"
)

col2.metric(
    "Statistical Significance",
    "p < 0.001"
)

st.dataframe(experiment, use_container_width=True, hide_index=True)

st.subheader("Weekly Night Order Frequency Lift")

weekly = pd.DataFrame({
    "Week": [
        "Sep 28", "Oct 5", "Oct 12", "Oct 19",
        "Oct 26", "Nov 2", "Nov 9", "Nov 16"
    ],
    "Frequency Lift (%)": [
        36.573, 27.188, 12.047, 14.423,
        10.191, 12.509, 7.467, -0.029
    ]
})

st.line_chart(
    weekly.set_index("Week")
)

st.markdown("---")

st.header("💡 Business Recommendations")

st.warning(
    "Night delivery currently has negative contribution per order. "
    "Avoid expanding blanket free delivery immediately."
)

st.markdown("""
1. Conduct targeted free-delivery experiments by city and customer segment.
2. Monitor contribution per assigned user.
3. Investigate the higher night refund rate.
4. Improve night delivery unit economics.
5. Review weekly experiment performance before scaling.
""")

st.markdown("---")

st.caption(
    "Zippto Night Owl | Data Analyst Project | "
    "Python • Pandas • Streamlit • Statistical Analysis"
)
