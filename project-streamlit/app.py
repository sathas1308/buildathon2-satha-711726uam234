
import streamlit as st

# ---------- 1. Page Setup ----------
st.set_page_config(
    page_title="Student Task Manager",
    page_icon="📚",
    layout="wide"
)

# ---------- 2. Session State ----------
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# ---------- 3. Sidebar ----------
with st.sidebar:
    st.title("📚 Task Manager")
    st.write("Manage your daily student activities.")

    st.markdown("---")
    st.write("**Buildathon 2 Project**")
    st.write("Developed using Python and Streamlit.")

# ---------- 4. Title ----------
st.title("📚 Student Task Manager")
st.caption("Organize your tasks, manage priorities, and track your progress.")

st.markdown("---")

# ---------- 5. Inputs ----------
st.subheader("➕ Add a New Task")

with st.form("task_form"):
    task_name = st.text_input("Task Name", placeholder="Enter your task")
    priority = st.selectbox(
        "Select Priority",
        ["High", "Medium", "Low"]
    )

    submitted = st.form_submit_button("Add Task")

    # ---------- 6. Action + Logic ----------
    if submitted:
        if task_name.strip():
            st.session_state.tasks.append({
                "name": task_name.strip(),
                "priority": priority,
                "completed": False
            })
            st.success("Task added successfully!")
        else:
            st.warning("Please enter a task name.")

st.markdown("---")

# ---------- 7. Output ----------
st.subheader("📊 Task Statistics")

total = len(st.session_state.tasks)
completed = sum(
    task["completed"] for task in st.session_state.tasks
)
pending = total - completed

col1, col2, col3 = st.columns(3)

col1.metric("Total Tasks", total)
col2.metric("Completed", completed)
col3.metric("Pending", pending)

st.progress(completed / total if total else 0)

st.markdown("---")

st.subheader("📝 Your Tasks")

if st.session_state.tasks:

    for index, task in enumerate(st.session_state.tasks):

        with st.container(border=True):
            col1, col2, col3 = st.columns([3, 2, 1])

            with col1:
                st.write(f"**{index + 1}. {task['name']}**")

            with col2:
                st.write(f"Priority: {task['priority']}")

            with col3:
                if st.button("Delete", key=f"delete_{index}"):
                    st.session_state.tasks.pop(index)
                    st.rerun()

            completed_status = st.checkbox(
                "Mark as completed",
                value=task["completed"],
                key=f"complete_{index}"
            )

            task["completed"] = completed_status

else:
    st.info("No tasks available. Add your first task!")

# ---------- Footer ----------
st.markdown("---")
st.caption("© 2026 Student Task Manager | Buildathon 2")
