import streamlit as st
import pandas as pd

# Header Metadata
# Code by: Vesselee G.Flomo from the IT department @ Apex University, June 10, 2026

# Set page layout to wide and add title
st.set_page_config(page_title="Apex University - Student Registration", layout="wide")

# Custom CSS for Apex University Theme (Blue & Orange accent layout)
st.markdown("""
    <style>
    .banner {
        background-color: #005088;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 25px;
        border-bottom: 5px solid orange;
    }
    .banner h1 {
        color: white !important;
        margin: 0;
        font-family: 'Arial', sans-serif;
    }
    .banner p {
        color: #f3f0df !important;
        margin: 5px 0 0 0;
    }
    </style>
    <div class="banner">
        <h1>Student Detail Form</h1>
        <p>Apex University IT Department | Student Records Administration</p>
    </div>
""", unsafe_allow_html=True)

# --- SESSION STATE INITIALIZATION ---
# Using Session State to preserve student data database across page reruns
if "saved_data" not in st.session_state:
    st.session_state.saved_data = {}

# List of input keys to track dynamically for search/populate functionality
fields = [
    "first_name", "last_name", "gender", "email", "student_id", "department", "address", "contact",
    "father_first", "father_last", "father_address", "father_contact",
    "mother_first", "mother_last", "mother_address", "mother_contact"
]

# Ensure every field key is safely initialized in session state
for field in fields:
    if field not in st.session_state:
        st.session_state[field] = ""


# --- SEARCH COMPONENT (SIDEBAR) ---
st.sidebar.header("🔍 Search Database")
search_id = st.sidebar.text_input("Enter Student ID to Search").strip()

if st.sidebar.button("Search Student"):
    if not search_id:
        st.sidebar.error("Please enter a Student ID.")
    elif search_id not in st.session_state.saved_data:
        st.sidebar.warning("No record found for this Student ID.")
    else:
        # Load the saved student data back into Session State
        record = st.session_state.saved_data[search_id]
        for key in fields:
            st.session_state[key] = record.get(key, "")
        st.sidebar.success("Record found and loaded successfully!")
        st.rerun()  # Forces interface updates to reflect populated fields


# --- FORM DESIGN COMPONENT ---
st.subheader("📋 Student Information")

col1, col2 = st.columns(2)

with col1:
    first_name = st.text_input("First Name *", key="first_name")
    
   
    # Streamlit natively handles 
    gender = st.selectbox(
        "Gender", 
        ["", "Male", "Female"], 
        key="gender"
    )
    
    student_id = st.text_input("Student ID * (Numbers Only)", key="student_id")
    # Live input validation for Student ID digits constraint
    if student_id and not student_id.isdigit():
        st.error("⚠️ Student ID must strictly contain digits only!")
        
    address = st.text_input("Address", key="address")

with col2:
    last_name = st.text_input("Last Name *", key="last_name")
    email = st.text_input("Email Address", key="email")
    
    departments = ["", "Civil Engineering", "Accountant", "Computer Science", "Nursing"]
    # the dynamic 'index' logic here 
    department = st.selectbox(
        "Department", 
        departments, 
        key="department"
    )
    
    contact = st.text_input("Contact", key="contact")


# --- PARENT INFO DESIGN (TABS FOR CLEAN SPACE MANAGEMENT) ---
st.write("---")
st.subheader("👪 Parent Information")
tab_father, tab_mother = st.tabs(["Father's Information", "Mother's Information"])

with tab_father:
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        father_first = st.text_input("Father's First Name *", key="father_first")
        father_address = st.text_input("Father's Address", key="father_address")
    with col_f2:
        father_last = st.text_input("Father's Last Name", key="father_last")
        father_contact = st.text_input("Father's Contact", key="father_contact")

with tab_mother:
    col_m1, col_m2 = st.columns(2)
    with col_m1:
        mother_first = st.text_input("Mother's First Name *", key="mother_first")
        mother_address = st.text_input("Mother's Address", key="mother_address")
    with col_m2:
        mother_last = st.text_input("Mother's Last Name", key="mother_last")
        mother_contact = st.text_input("Mother's Contact", key="mother_contact")


# --- SYSTEM ACTION BUTTONS ---
st.write("---")
btn_col1, btn_col2, btn_col3 = st.columns(3)

def clear_fields():
    """Helper method to clear all inputs to baseline empty state"""
    for key in fields:
        st.session_state[key] = ""
    st.rerun()

with btn_col1:
    if st.button("Submit Details", type="primary", use_container_width=True):
        # Validate Required Student Fields
        if not first_name or not last_name or not student_id:
            st.error("Submission Failed: Please fill in all required Student fields.")
        # Validate Parent Required fields
        elif not father_first or not mother_first:
            st.error("Submission Failed: Please provide required parent information.")
        # Validate ID rules
        elif not student_id.isdigit():
            st.error("Submission Failed: Student ID must contain only digits.")
        else:
            # Save data package
            st.session_state.saved_data[student_id] = {
                "first_name": first_name,
                "last_name": last_name,
                "gender": gender,
                "email": email,
                "student_id": student_id,
                "department": department,
                "address": address,
                "contact": contact,
                "father_first": father_first,
                "father_last": father_last,
                "father_address": father_address,
                "father_contact": father_contact,
                "mother_first": mother_first,
                "mother_last": mother_last,
                "mother_address": mother_address,
                "mother_contact": mother_contact
            }
            st.success(f"Details for Student ID '{student_id}' submitted successfully!")
            clear_fields()

with btn_col2:
    if st.button("Update Details", use_container_width=True):
        if not first_name or not last_name or not student_id:
            st.error("Update Failed: Please fill out first name, last name, and student ID fields.")
        elif student_id not in st.session_state.saved_data:
            st.error(f"Update Failed: Student ID '{student_id}' does not exist in the system. Submit a new entry first.")
        else:
            # Update Record
            st.session_state.saved_data[student_id].update({
                "first_name": first_name,
                "last_name": last_name,
                "gender": gender,
                "email": email,
                "student_id": student_id,
                "department": department,
                "address": address,
                "contact": contact,
                "father_first": father_first,
                "father_last": father_last,
                "father_address": father_address,
                "father_contact": father_contact,
                "mother_first": mother_first,
                "mother_last": mother_last,
                "mother_address": mother_address,
                "mother_contact": mother_contact
            })
            st.success(f"Details for Student ID '{student_id}' updated successfully!")
            clear_fields()

with btn_col3:
    if st.button("Clear / Cancel Form", use_container_width=True):
        clear_fields()


# --- DATABASE TABLE VIEWER ---
if st.session_state.saved_data:
    st.write("---")
    st.subheader("📊 Registered Students Database")
    
    # Format and present database list cleanly as a pandas DataFrame inside Streamlit
    records_list = list(st.session_state.saved_data.values())
    df = pd.DataFrame(records_list)
    
    # Capitalize column names for visual clarity inside table
    df.columns = [col.replace("_", " ").title() for col in df.columns]
    st.dataframe(df, use_container_width=True)
else:
    st.info("💡 The database is currently empty. Submit the form above to add your first student record.")