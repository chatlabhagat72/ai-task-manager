import streamlit as st
import pandas as pd
import os
from model import train_model

model = train_model()

st.title("🧠 AI Task Manager")
st.write("AI-based task prioritization system")

# User inputs
task_name = st.text_input("Task Name")
days_left = st.slider("Days left until deadline", 0, 30)
task_type = st.selectbox("Task Type", ["Exam", "Assignment", "Personal"])

# Mappings
type_mapping = {
    "Exam": 0,
    "Assignment": 1,
    "Personal": 2
}

priority_mapping = {
    2: "High",
    1: "Medium",
    0: "Low"
}

if st.button("Predict & Save Task"):
    input_data = pd.DataFrame(
        [[days_left, type_mapping[task_type]]],
        columns=["days_left", "task_type"]
    )

    prediction = model.predict(input_data)[0]
    priority_text = priority_mapping[prediction]

    # Show priority
    if prediction == 2:
        st.error("🔥 High Priority")
    elif prediction == 1:
        st.warning("⚠️ Medium Priority")
    else:
        st.success("✅ Low Priority")

    # Save task
    new_task = pd.DataFrame(
        [[task_name, days_left, task_type, priority_text]],
        columns=["task_name", "days_left", "task_type", "priority"]
    )

    if os.path.exists("tasks.csv"):
        new_task.to_csv("tasks.csv", mode="a", header=False, index=False)
    else:
        new_task.to_csv("tasks.csv", index=False)

    st.success("Task saved successfully!")

# Show saved tasks
st.subheader("📋 Saved Tasks")

if os.path.exists("tasks.csv"):
    tasks_df = pd.read_csv("tasks.csv")
    st.dataframe(tasks_df)
else:
    st.info("No tasks saved yet.")
