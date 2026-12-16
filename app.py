import streamlit as st

from main import create_board, get_computer_move, get_winner


st.set_page_config(page_title="Tic-Tac-Toe", page_icon="X", layout="centered")

st.markdown(
    """
    <style>
    div[data-testid="stButton"] button {
        width: 100%;
        height: 96px;
        font-size: 40px;
        font-weight: 700;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Tic-Tac-Toe")
st.caption("You are X. The computer is O.")


def reset_game() -> None:
    st.session_state.board = create_board()
    st.session_state.game_over = False
    st.session_state.message = "Your turn"


if "board" not in st.session_state:
    reset_game()


def play_move(index: int) -> None:
    board = st.session_state.board

    if st.session_state.game_over or board[index] != " ":
        return

    board[index] = "X"
    winner = get_winner(board)

    if winner == "X":
        st.session_state.game_over = True
        st.session_state.message = "You win!"
        return

    if " " not in board:
        st.session_state.game_over = True
        st.session_state.message = "It's a draw!"
        return

    computer_move = get_computer_move(board)
    board[computer_move] = "O"
    winner = get_winner(board)

    if winner == "O":
        st.session_state.game_over = True
        st.session_state.message = "The computer wins!"
    elif " " not in board:
        st.session_state.game_over = True
        st.session_state.message = "It's a draw!"
    else:
        st.session_state.message = "Your turn"


for row in range(3):
    columns = st.columns(3)
    for column in range(3):
        index = row * 3 + column
        value = st.session_state.board[index]
        label = value if value != " " else "\u00a0"
        columns[column].button(
            label,
            key=f"cell-{index}",
            disabled=st.session_state.game_over or value != " ",
            on_click=play_move,
            args=(index,),
        )

st.markdown(
    f"### {st.session_state.message}",
)

st.button("New Game", type="primary", on_click=reset_game)
