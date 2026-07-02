import streamlit as st
from datetime import datetime

st.set_page_config(page_title="NARI GO Driver", page_icon="🚘", layout="wide")

if "requests" not in st.session_state:
    st.session_state.requests = [
        {"id": "RG101", "customer": "Asha", "phone": "9876543210", "pickup": "MG Road", "drop": "Airport", "status": "Pending"},
        {"id": "RG102", "customer": "Neha", "phone": "9123456780", "pickup": "Koramangala", "drop": "HSR Layout", "status": "Pending"},
    ]

st.title("NARI GO Driver App")
st.caption("Ride requests manage karne ke liye simple driver dashboard")

st.markdown("### Incoming Requests")

for idx, ride in enumerate(st.session_state.requests):
    cols = st.columns([1.2, 1.2, 1.5, 1.5, 1, 1, 1])
    cols[0].write(f"**{ride['id']}**")
    cols[1].write(ride["customer"])
    cols[2].write(ride["pickup"])
    cols[3].write(ride["drop"])
    cols[4].write(ride["status"])

    accept_key = f"accept_{idx}"
    reject_key = f"reject_{idx}"

    if cols[5].button("Accept", key=accept_key):
        st.session_state.requests[idx]["status"] = "Accepted"
        st.rerun()

    if cols[6].button("Reject", key=reject_key):
        st.session_state.requests[idx]["status"] = "Rejected"
        st.rerun()

st.markdown("---")
st.markdown("### Add New Request")

with st.form("add_request"):
    customer = st.text_input("Customer Name")
    phone = st.text_input("Phone No")
    pickup = st.text_input("Pickup Location")
    drop = st.text_input("Drop Location")
    add_btn = st.form_submit_button("Add Request")

if add_btn:
    if customer and phone and pickup and drop:
        new_id = f"RG{100 + len(st.session_state.requests) + 1}"
        st.session_state.requests.append({
            "id": new_id,
            "customer": customer,
            "phone": phone,
            "pickup": pickup,
            "drop": drop,
            "status": "Pending"
        })
        st.success("Request added successfully")
        st.rerun()
    else:
        st.error("Please fill all fields")

st.markdown("---")
st.markdown("### Summary")
pending = sum(1 for r in st.session_state.requests if r["status"] == "Pending")
accepted = sum(1 for r in st.session_state.requests if r["status"] == "Accepted")
rejected = sum(1 for r in st.session_state.requests if r["status"] == "Rejected")

c1, c2, c3 = st.columns(3)
c1.metric("Pending", pending)
c2.metric("Accepted", accepted)
c3.metric("Rejected", rejected)
