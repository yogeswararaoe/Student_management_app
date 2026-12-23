import streamlit as st
import requests
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="student amanagemet system",
    page_icon="🎓",
    layout="wide"
)

API_URL = "https://student-management-3-hjwc.onrender.com"

# Sidebar
st.sidebar.title("🎓 Student Management")

menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "Dashboard",
        "Add Student",
        "View Students",
        "Search Student",
        "Update Student",
        "Delete Student"
    ]
)

# Dashboard
if menu == "Dashboard":

    st.title("🎓 Student Management System")
    st.subheader("Welcome to Student Dashboard")

    try:
        response = requests.get(f"{API_URL}/students")

        students = response.json()

        col1, col2 = st.columns(2)

        col1.metric("Total Students", len(students))
        col2.metric("Available Courses", len(set(
            student["course"] for student in students.values()
        )))

        st.success("Backend Connected Successfully")

    except requests.exceptions.RequestException:
        st.error("FastAPI backend is not running")

# Add Student
elif menu == "Add Student":

    st.title("➕ Add New Student")

    student_id = st.number_input(
        "Student ID", min_value=1, step=1
    )

    name = st.text_input("Student Name")

    age = st.number_input(
        "Student Age", min_value=1, max_value=100
    )

    course = st.selectbox(
        "Select Course",
        ["Python", "Data Science", "Machine Learning"]
    )

    if st.button("Add Student"):

        if name.strip():

            try:
                response = requests.post(
                    f"{API_URL}/students/{int(student_id)}",
                    params={
                        "name": name,
                        "age": int(age),
                        "course": course
                    }
                )

                result = response.json()

                if result["message"] == "Student added successfully":
                    st.success(result["message"])
                else:
                    st.warning(result["message"])

            except requests.exceptions.RequestException:
                st.error("Backend connection failed")

        else:
            st.warning("Please enter student name")

# View Students
elif menu == "View Students":

    st.title("📋 All Students")

    if st.button("Load Students"):

        try:
            response = requests.get(f"{API_URL}/students")

            students = response.json()

            if students:

                df = pd.DataFrame.from_dict(
                    students,
                    orient="index"
                )

                df.index.name = "Student ID"

                st.dataframe(
                    df,
                    use_container_width=True
                )

            else:
                st.info("No students found")

        except requests.exceptions.RequestException:
            st.error("Backend connection failed")

# Search Student
elif menu == "Search Student":

    st.title("🔍 Search Student")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1
    )

    if st.button("Search"):

        try:
            response = requests.get(
                f"{API_URL}/students/{int(student_id)}"
            )

            result = response.json()

            if "message" in result:
                st.warning(result["message"])

            else:
                st.success("Student Found!")

                st.write("Name:", result["name"])
                st.write("Age:", result["age"])
                st.write("Course:", result["course"])

        except requests.exceptions.RequestException:
            st.error("Backend connection failed")

# Update Student
elif menu == "Update Student":

    st.title("✏️ Update Student")

    student_id = st.number_input(
        "Student ID",
        min_value=1,
        step=1
    )

    name = st.text_input("Updated Name")

    age = st.number_input(
        "Updated Age",
        min_value=1,
        max_value=100
    )

    course = st.selectbox(
        "Updated Course",
        ["Python", "Data Science", "Machine Learning"]
    )

    if st.button("Update Student"):

        if name.strip():

            try:
                response = requests.put(
                    f"{API_URL}/students/{int(student_id)}",
                    params={
                        "name": name,
                        "age": int(age),
                        "course": course
                    }
                )

                result = response.json()

                if result["message"] == "Student updated successfully":
                    st.success(result["message"])
                else:
                    st.warning(result["message"])

            except requests.exceptions.RequestException:
                st.error("Backend connection failed")

        else:
            st.warning("Please enter student name")

# Delete Student
elif menu == "Delete Student":

    st.title("🗑️ Delete Student")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1
    )

    confirm = st.checkbox("Confirm deletion")

    if st.button("Delete Student"):

        if confirm:

            try:
                response = requests.delete(
                    f"{API_URL}/students/{int(student_id)}"
                )

                result = response.json()

                if result["message"] == "Student deleted successfully":
                    st.success(result["message"])
                else:
                    st.warning(result["message"])

            except requests.exceptions.RequestException:
                st.error("Backend connection failed")

        else:
            st.warning("Please confirm deletion")