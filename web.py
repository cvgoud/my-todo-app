"""
streamlit: library to create web apps

1)Add todo:
Display the todos, input a new todo, append to todos and  display the updated todos
"""

import streamlit as st
import functions

todos = functions.get_todos()

st.set_page_config(page_title="My To-Do Web App")

# ---------- HEADING ----------
st.title("📝 My To-Do App")
st.subheader("Manage your tasks easily with checkboxes and buttons")

# ---------- ADD NEW TODO (Using a form) ----------
with st.form(key="add_form", clear_on_submit=True):
    new_todo = st.text_input("Add a new todo", placeholder="Type your task here...", key="new_todo_input")
    submit = st.form_submit_button("Add")

    if submit:
        new_todo = new_todo.strip()
        if not new_todo:
            st.warning("Please enter a todo.")
        elif new_todo + "\n" in todos:
            st.warning("Todo already exists!")
        else:
            todos.append(new_todo + "\n")
            functions.write_todos(todos)
            st.rerun()

# ---------- DISPLAY TODOs with CHECKBOXES ----------
st.write("### Your Todos:")
completed_indexes = []

# DISPLAY section (guarantee unique keys)
for index, todo in enumerate(todos):
    todo_clean = todo.strip()
    checkbox = st.checkbox(todo_clean, key=f"todo_{index}_{todo_clean}")
    if checkbox:
        completed_indexes.append(index)

# ---------- COMPLETE SELECTED TODOs ----------
if st.button("Complete"):
    if completed_indexes:
        for index in sorted(completed_indexes, reverse=True):
            todos.pop(index)
        functions.write_todos(todos)
        st.success("Selected todos completed.")
        st.rerun()
    else:
        st.warning("Please select at least one todo to complete.")

print(st.session_state)
