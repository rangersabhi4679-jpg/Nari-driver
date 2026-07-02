import streamlit as st

st.set_page_config(page_title="NARI GO", page_icon="🚗", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
.main {
    background: linear-gradient(135deg, #fff0f6 0%, #f7fbff 100%);
}
.hero {
    padding: 24px;
    border-radius: 24px;
    background: linear-gradient(135deg, #ff4d94 0%, #7b2ff7 100%);
    color: white;
    box-shadow: 0 10px 30px rgba(123, 47, 247, 0.25);
    margin-bottom: 20px;
}
.hero h1 {
    font-size: 42px;
    margin-bottom: 6px;
}
.hero p {
    font-size: 18px;
    margin: 0;
    opacity: 0.95;
}
.card {
    background: white;
    border-radius: 20px;
    padding: 20px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.08);
    border: 1px solid #f0e6ff;
}
.stButton > button {
    background: linear-gradient(90deg, #ff4d94, #7b2ff7);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 0.6rem 1.2rem;
    font-weight: 700;
}
.stTextInput > div > div > input {
    border-radius: 12px;
}
.badge {
    display: inline-block;
    background: #ffe3ec;
    color: #c2185b;
    padding: 6px 12px;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <span class="badge">Safe Women Ride</span>
    <h1>NARI GO</h1>
    <p>Fast, simple, and elegant ride booking for customers.</p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1.2, 0.8])

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Request Ride")
    with st.form("ride_form"):
        customer_name = st.text_input("Customer Name")
        phone_no = st.text_input("Phone No")
        pickup_location = st.text_input("Pickup Location")
        drop_location = st.text_input("Drop Location")
        submit = st.form_submit_button("Request Ride")

    if submit:
        if customer_name and phone_no and pickup_location and drop_location:
            st.success("Ride requested successfully!")
            st.write("**Customer Name:**", customer_name)
            st.write("**Phone No:**", phone_no)
            st.write("**Pickup Location:**", pickup_location)
            st.write("**Drop Location:**", drop_location)
        else:
            st.error("Please fill all fields.")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Why NARI GO")
    st.write("✅ Women-only verified drivers")
    st.write("✅ Clean and modern UI")
    st.write("✅ Easy mobile-friendly booking")
    st.write("✅ Safe and trusted rides")
    st.info("You can add logo.png in assets folder and show it here.")
    st.markdown('</div>', unsafe_allow_html=True)
