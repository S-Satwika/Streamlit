import streamlit as st
import json
import os

FILE_NAME = "tasks.json"

# Create JSON file if not exists
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as f:
        json.dump([], f)

# Load tasks
def load_tasks():
    with open(FILE_NAME, "r") as f:
        return json.load(f)

# Save tasks
def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)

st.title("📌 Mini Task Scheduler")

# Add Task
task_input = st.text_input("Enter Task")

if st.button("Add Task"):

    tasks = load_tasks()

    new_task = {
        "id": len(tasks) + 1,
        "title": task_input,
        "completed": False
    }

    tasks.append(new_task)

    save_tasks(tasks)

    st.success("Task Added!")
    st.rerun()

# Display Tasks
tasks = load_tasks()

st.subheader("Tasks")

for task in tasks:

    col1, col2, col3 = st.columns([5,2,2])

    with col1:
        if task["completed"]:
            st.write(f"✅ {task['title']}")
        else:
            st.write(f"❌ {task['title']}")

    with col2:
        if st.button("Done", key=f"done_{task['id']}"):

            for t in tasks:
                if t["id"] == task["id"]:
                    t["completed"] = True

            save_tasks(tasks)
            st.rerun()

    with col3:
        if st.button("Delete", key=f"delete_{task['id']}"):

            tasks = [t for t in tasks if t["id"] != task["id"]]

            save_tasks(tasks)
            st.rerun()