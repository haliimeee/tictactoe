import streamlit as st

st.set_page_config(page_title="To-Do App", page_icon="📝", layout="centered")

st.title("📝 Meine To-Do App")

# Aufgabenliste im Session-State speichern
if "todos" not in st.session_state:
    st.session_state.todos = []

# Eingabefeld
new_task = st.text_input("Neue Aufgabe hinzufügen:")

if st.button("Hinzufügen"):
    if new_task.strip():
        st.session_state.todos.append(new_task.strip())
        st.success(f"Aufgabe '{new_task}' wurde hinzugefügt!")
    else:
        st.warning("Bitte gib eine Aufgabe ein.")

st.divider()
st.subheader("📋 Meine Aufgaben")

if not st.session_state.todos:
    st.info("Noch keine Aufgaben hinzugefügt.")
else:
    remove_indexes = []
    for i, task in enumerate(st.session_state.todos):
        cols = st.columns([0.8, 0.2])
        cols[0].write(f"- {task}")
        if cols[1].button("🗑️", key=f"remove_{i}"):
            remove_indexes.append(i)

    # Markierte Aufgaben löschen
    for i in sorted(remove_indexes, reverse=True):
        st.session_state.todos.pop(i)
        st.toast("Aufgabe gelöscht!")

if st.button("🧹 Alle löschen"):
    st.session_state.todos.clear()
    st.info("Alle Aufgaben wurden gelöscht.")
