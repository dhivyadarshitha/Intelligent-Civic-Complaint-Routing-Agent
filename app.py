
import streamlit as st
from agent import analyze_complaint
from database import (
    create_table,
    save_complaint,
    get_complaints,
    get_complaint_stats
)

create_table()

st.set_page_config(
    page_title="Civic Complaint Routing Agent",
    page_icon="🏙️",
    layout="wide"
)

st.title("🏙️ Intelligent Civic Complaint Routing Agent")

st.write(
    "AI-powered system to classify civic complaints "
    "and route them to the correct department."
)

# Complaint Submission
st.subheader("Submit a Civic Complaint")

name = st.text_input("Citizen Name")
location = st.text_input("Complaint Location")

complaint = st.text_area(
    "Describe your Complaint",
    placeholder="Example: Street light is not working near my college."
)

if st.button("Analyze Complaint"):

    if not complaint.strip():
        st.warning("Please enter a complaint.")

    elif not name.strip():
        st.warning("Please enter the citizen name.")

    elif not location.strip():
        st.warning("Please enter the complaint location.")

    else:
        category, department = analyze_complaint(complaint)

        ticket_id = save_complaint(
            name.strip(),
            location.strip(),
            complaint.strip(),
            category,
            department
        )

        st.success("Complaint Analyzed Successfully!")

        st.write("### Complaint Details")
        st.write("Ticket ID:", ticket_id)
        st.write("Citizen Name:", name.strip())
        st.write("Location:", location.strip())
        st.write("Category:", category)
        st.write("Assigned Department:", department)

# Complaint History
st.subheader("📋 Complaint History")

complaints = get_complaints()

if complaints:
    st.dataframe(
        complaints,
        column_config={
            0: "Ticket ID",
            1: "Citizen Name",
            2: "Location",
            3: "Complaint",
            4: "Category",
            5: "Assigned Department"
        },
        use_container_width=True
    )
else:
    st.info("No complaints found.")

# Reports and Analytics
st.subheader("📊 Reports & Analytics")

total, category_stats = get_complaint_stats()

st.metric("Total Complaints", total)

if category_stats:
    chart_data = {
        "Category": [item[0] for item in category_stats],
        "Count": [item[1] for item in category_stats]
    }

    st.bar_chart(
        chart_data,
        x="Category",
        y="Count"
    )
else:
    st.info("No analytics data available.")
