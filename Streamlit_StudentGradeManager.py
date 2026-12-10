import streamlit as st
def get_grade(mark):
    """Same grading scale as Day 2 (adjust if your Day 2 scale differs)."""
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"


st.title("Student Grade Manager")

# Streamlit reruns this whole script on every interaction, so a plain
# `students = []` would be reset to empty each time. session_state persists
# across reruns, so we create the list only once.
if "students" not in st.session_state:
    st.session_state.students = []

# ---- Form to add a student ----
with st.form("add", clear_on_submit=True):
    name = st.text_input("Name")
    mark = st.number_input("Mark", min_value=0, max_value=100, step=1, value=0)
    submitted = st.form_submit_button("Add")

    if submitted:
        name = name.strip()
        if not name:
            st.error("Please enter a name.")
        elif not (0 <= mark <= 100):  # extra safety check
            st.error("Mark must be between 0 and 100.")
        else:
            st.session_state.students.append(
                {"Name": name, "Mark": int(mark), "Grade": get_grade(mark)}
            )
            st.success(f"Added {name}.")

# ---- Results ----
students = st.session_state.students

if students:
    st.subheader("Results")
    st.table(students)

    marks = [s["Mark"] for s in students]
    average = sum(marks) / len(marks)

    col1, col2, col3 = st.columns(3)
    col1.metric("Class Average", f"{average:.1f}")
    col2.metric("Highest", max(marks))
    col3.metric("Lowest", min(marks))

    if st.button("Clear all students"):
        st.session_state.students = []
        st.rerun()
else:
    st.info("No students yet. Add one using the form above.")