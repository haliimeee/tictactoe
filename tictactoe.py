import streamlit as st

st.set_page_config(page_title="Tic-Tac-Toe", page_icon="❌", layout="centered")

st.title("🎮 Tic-Tac-Toe")
st.caption("Spiele X gegen O – funktioniert auch auf dem Handy!")

# --- Spielzustand ---
if "board" not in st.session_state:
    st.session_state.board = [""] * 9
    st.session_state.current = "❌"
    st.session_state.winner = None

# --- Spiellogik ---
def check_winner(board):
    combos = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Reihen
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Spalten
        [0, 4, 8], [2, 4, 6]              # Diagonalen
    ]
    for a, b, c in combos:
        if board[a] == board[b] == board[c] and board[a] != "":
            return board[a]
    if "" not in board:
        return "Unentschieden"
    return None

# --- Spielfeld zeichnen ---
cols = st.columns(3)
for i in range(9):
    with cols[i % 3]:
        if st.button(st.session_state.board[i] or " ", key=f"cell_{i}", use_container_width=True):
            if st.session_state.board[i] == "" and not st.session_state.winner:
                st.session_state.board[i] = st.session_state.current
                st.session_state.winner = check_winner(st.session_state.board)
                if not st.session_state.winner:
                    st.session_state.current = "⭕" if st.session_state.current == "❌" else "❌"

# --- Anzeige ---
if st.session_state.winner:
    if st.session_state.winner == "Unentschieden":
        st.success("🤝 Unentschieden!")
    else:
        st.success(f"🎉 {st.session_state.winner} gewinnt!")
else:
    st.info(f"Zug: {st.session_state.current}")

if st.button("🔁 Neues Spiel starten"):
    st.session_state.board = [""] * 9
    st.session_state.current = "❌"
    st.session_state.winner = None
