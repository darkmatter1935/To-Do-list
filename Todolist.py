import streamlit as st

# App title
st.title("To-Do List")

# Initialize task list in session state
# Each task is stored as a dictionary
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Input box for new task
task_text = st.text_input("Enter a new task")

# Button to add task
if st.button("Add Task"):
    if task_text != "":
        st.session_state.tasks.append(
            {"task": task_text, "done": False}
        )

st.subheader("Your Tasks")

# Loop through tasks
for i in range(len(st.session_state.tasks)):
    col1, col2 = st.columns([4, 1])

    # Checkbox to mark task as done
    with col1:
        st.session_state.tasks[i]["done"] = st.checkbox(
            st.session_state.tasks[i]["task"],
            value=st.session_state.tasks[i]["done"],
            key=f"check_{i}"
        )

    # Delete button for each task
    with col2:
        if st.button("❌", key=f"delete_{i}"):
            st.session_state.tasks.pop(i)
            st.rerun()

# Button to clear all tasks
if st.button("Clear All Tasks"):
    st.session_state.tasks = []

