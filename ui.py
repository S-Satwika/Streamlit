import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title("📌 Mini Task Scheduler")

# Add Task
task = st.text_input("Enter Task")

if st.button("Add Task"):
    requests.post(
        f"{API_URL}/tasks",
        json={"title": task}
    )
    st.rerun()

# Show Tasks
response = requests.get(f"{API_URL}/tasks")

if response.status_code == 200:
    tasks = response.json()

    for task in tasks:

        col1, col2, col3 = st.columns([5,2,2])

        with col1:
            if task["completed"]:
                st.write(f"✅ {task['title']}")
            else:
                st.write(f"❌ {task['title']}")

        with col2:
            if st.button("Done", key=f"done_{task['id']}"):
                requests.put(f"{API_URL}/tasks/{task['id']}")
                st.rerun()

        with col3:
            if st.button("Delete", key=f"delete_{task['id']}"):
                requests.delete(f"{API_URL}/tasks/{task['id']}")
                st.rerun()