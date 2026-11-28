
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Employee Management System",
    page_icon="👥",
    layout="wide"
)

# Colors and design
st.markdown("""
<style>
.stApp {
    background-color: #183153;
}
.login-card {
    background-color: #EAE6D8;
    padding: 35px;
    border-radius: 15px;
    text-align: center;
}
h1, h2, h3, p, label {
    color: #183153;
}
div.stButton > button {
    background-color: #183153;
    color: white;
    border-radius: 8px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# Session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "employees" not in st.session_state:
    st.session_state.employees = []

# LOGIN PAGE
if not st.session_state.logged_in:

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="login-card">
        <h1>WELCOME</h1>
        <p>EMPLOYEE MANAGEMENT SYSTEM</p>
        <p>Secure Employee Access</p>
    </div>
    """, unsafe_allow_html=True)

    with st.form("login_form"):
        email = st.text_input("Email Address")
        password = st.text_input("Password", type="password")
        login_button = st.form_submit_button("LOGIN")

        if login_button:
            if email.strip() and password:
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Enter email and password")

# EMPLOYEE PAGE
else:

    st.title("واجهة منظومة إدارة الموظفين")
    st.markdown("---")

    st.subheader("بيانات الموظف")

    with st.form("employee_form", clear_on_submit=True):

        col1, col2 = st.columns(2)

        with col1:
            emp_id = st.text_input("الرقم الوظيفي")
            department = st.text_input("القسم")

        with col2:
            name = st.text_input("اسم الموظف")
            salary = st.text_input("الراتب")

        add_button = st.form_submit_button("إضافة موظف")

        if add_button:
            if all([emp_id.strip(), name.strip(),
                    department.strip(), salary.strip()]):

                st.session_state.employees.append({
                    "الرقم الوظيفي": emp_id,
                    "اسم الموظف": name,
                    "القسم": department,
                    "الراتب": salary
                })

                st.success("تمت إضافة الموظف بنجاح")
            else:
                st.error("Please fill all fields")

    st.markdown("---")
    st.subheader("قائمة الموظفين")

    if st.session_state.employees:
        df = pd.DataFrame(st.session_state.employees)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("لا يوجد موظفون حتى الآن")

    if st.button("تسجيل الخروج"):
        st.session_state.logged_in = False
        st.rerun()
