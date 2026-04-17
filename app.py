import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="P2P System", layout="wide")

# ---------------- CUSTOM STYLING ----------------
st.markdown("""
<style>
    /* Global App Background */
    .stApp {
        background: linear-gradient(135deg, #0f172a, #1e1b4b);
        color: #f8fafc;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: rgba(15, 23, 42, 0.9) !important;
    }
    
    /* Style columns to look like glassmorphism cards */
    [data-testid="column"] {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        transition: transform 0.3s ease, box-shadow 0.3s ease, background 0.3s ease;
    }
    
    [data-testid="column"]:hover {
        transform: translateY(-4px);
        box-shadow: 0 10px 20px rgba(0, 0, 0, 0.5);
        background: rgba(255, 255, 255, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.15);
    }
    
    /* Enhance the Primary Button */
    .stButton > button {
        background: linear-gradient(90deg, #8b5cf6, #ec4899);
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: bold;
        font-size: 1.1rem;
        padding: 0.6rem 2rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(236, 72, 153, 0.4);
        border: 1px solid rgba(255, 255, 255, 0.1);
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stButton > button:hover {
        background: linear-gradient(90deg, #7c3aed, #db2777);
        transform: translateY(-2px) scale(1.02);
        box-shadow: 0 8px 20px rgba(236, 72, 153, 0.6);
        color: white;
        border: 1px solid rgba(255, 255, 255, 0.3);
    }
    
    .stButton > button:active {
        transform: translateY(1px) scale(0.98);
    }

    /* DataFrame styling overrides */
    [data-testid="stDataFrame"] {
        border-radius: 12px;
        overflow: hidden;
        border: 1px solid rgba(255,255,255,0.1);
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
    }
    
    /* Metric styling */
    [data-testid="stMetricValue"] {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(90deg, #10b981, #3b82f6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0px 5px 10px rgba(0,0,0,0.1);
    }
    
    [data-testid="stMetricLabel"] {
        font-size: 1.1rem;
        color: #94a3b8;
    }
    
    /* Header typography */
    h1 {
        font-weight: 900 !important;
        background: linear-gradient(90deg, #f8fafc, #94a3b8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 30px !important;
    }
    
    h2, h3 {
        font-weight: 700 !important;
        color: #f1f5f9 !important;
    }
    
    /* Alert / Box styling */
    .stAlert {
        border-radius: 12px;
        border: 1px solid rgba(255,255,255,0.05);
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        backdrop-filter: blur(5px);
    }
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("📊 System Info")
st.sidebar.write("Module: SAP P2P Simulation")
st.sidebar.write("✔ Vendor Selection")
st.sidebar.write("✔ Risk Analysis")
st.sidebar.write("✔ Data Visualization")

# ---------------- TITLE ----------------
st.title("📦 Intelligent Procure-to-Pay System")

# ---------------- VENDOR CLASS ----------------
class Vendor:
    def __init__(self, name, price, delivery_days, rating):
        self.name = name
        self.price = price
        self.delivery_days = delivery_days
        self.rating = rating

# ---------------- NORMALIZATION ----------------
def normalize(values):
    min_v = min(values)
    max_v = max(values)
    return [(v - min_v) / (max_v - min_v + 1e-9) for v in values]

# ---------------- VENDOR SELECTION ----------------
def select_best_vendor(vendors):
    prices = [v.price for v in vendors]
    delivery = [v.delivery_days for v in vendors]
    ratings = [v.rating for v in vendors]

    norm_price = normalize(prices)
    norm_delivery = normalize(delivery)
    norm_rating = normalize(ratings)

    scores = []
    best_score = float('inf')
    best_vendor = None

    for i, v in enumerate(vendors):
        score = 0.5*norm_price[i] + 0.3*norm_delivery[i] - 0.2*norm_rating[i]
        scores.append(round(score, 3))

        if score < best_score:
            best_score = score
            best_vendor = v

    return best_vendor, scores

# ---------------- INPUT UI ----------------
st.header("🔧 Enter Vendor Details")

col1, col2, col3 = st.columns(3)

with col1:
    v1_price = st.number_input("ABC Price", value=500)
    v1_delivery = st.number_input("ABC Delivery Days", value=5)
    v1_rating = st.slider("ABC Rating", 1.0, 5.0, 4.5)

with col2:
    v2_price = st.number_input("XYZ Price", value=450)
    v2_delivery = st.number_input("XYZ Delivery Days", value=7)
    v2_rating = st.slider("XYZ Rating", 1.0, 5.0, 4.0)

with col3:
    v3_price = st.number_input("FastSupply Price", value=550)
    v3_delivery = st.number_input("FastSupply Delivery Days", value=3)
    v3_rating = st.slider("FastSupply Rating", 1.0, 5.0, 4.8)

# ---------------- RUN SYSTEM ----------------
if st.button("🚀 Run P2P System"):

    # Create vendors
    v1 = Vendor("ABC Suppliers", v1_price, v1_delivery, v1_rating)
    v2 = Vendor("XYZ Traders", v2_price, v2_delivery, v2_rating)
    v3 = Vendor("FastSupply", v3_price, v3_delivery, v3_rating)

    vendors = [v1, v2, v3]

    # Select best vendor
    best, scores = select_best_vendor(vendors)

    # ---------------- KPI ----------------
    k1, k2, k3 = st.columns(3)
    k1.metric("🏆 Best Vendor", best.name)
    k2.metric("💰 Price", best.price)
    k3.metric("⭐ Rating", best.rating)

    # ---------------- TABLE ----------------
    st.subheader("📊 Vendor Comparison")

    df = pd.DataFrame({
        "Vendor": [v.name for v in vendors],
        "Price": [v.price for v in vendors],
        "Delivery": [v.delivery_days for v in vendors],
        "Rating": [v.rating for v in vendors],
        "Score": scores
    })

    # Add Rank
    df["Rank"] = df["Score"].rank(method="min")
    df = df.sort_values("Rank")

    # Highlight best vendor
    best_index = df[df["Vendor"] == best.name].index[0]

    st.dataframe(
        df.style.apply(
            lambda x: ['background-color: #2ecc71' if x.name == best_index else '' for _ in x],
            axis=1
        )
    )

    # ---------------- EXPLANATION ----------------
    st.info(f"""
📌 Vendor **{best.name}** selected based on:
- Optimized scoring algorithm
- Balanced price, delivery, and rating
""")

    # ---------------- WHY OTHERS ----------------
    st.subheader("📉 Comparison Insight")

    for v, score in zip(vendors, scores):
        if v.name != best.name:
            st.write(f"{v.name} → Score: {score}")

    # ---------------- FLOW ----------------
    st.subheader("🔄 P2P Flow")
    st.write("📄 PR Created")
    st.write("📦 PO Created")
    st.write("📦 Goods Received")
    st.write("🔍 Invoice Verified")

    # ---------------- RISK ANALYSIS ----------------
    st.subheader("🚨 Risk Analysis")

    if best.price > 1000:
        st.error("🚨 High Cost Risk Detected")
    elif best.rating < 3:
        st.warning("⚠️ Low Vendor Reliability")
    elif best.delivery_days > 7:
        st.warning("⚠️ Slow Delivery Risk")
    else:
        st.success("✅ Vendor is Safe and Reliable")

    # ---------------- PAYMENT ----------------
    st.success("💰 Payment Completed Successfully")

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("Developed by Piyush Agrawal | Intelligent P2P System Project")