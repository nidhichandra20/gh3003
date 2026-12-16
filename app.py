import streamlit as st

from main import create_board, get_computer_move, get_winner


st.set_page_config(page_title="Tic-Tac-Toe", page_icon="🎮", layout="centered")


def cell_styles() -> str:
    styles = []
    for index, value in enumerate(st.session_state.get("board", create_board())):
        if value == "X":
            styles.append(
                f".st-key-cell-{index} button {{ color: #ff5c78; "
                "background: #fff0f3; border-color: #ff9aab; }"
            )
        elif value == "O":
            styles.append(
                f".st-key-cell-{index} button {{ color: #168f91; "
                "background: #e7fbf8; border-color: #72d9ce; }"
            )
    return "\n".join(styles)


st.markdown(
    f"""
    <style>
    .stApp {{
        background:
            radial-gradient(ellipse at 10% 5%, #fff0c8 0, transparent 34%),
            radial-gradient(ellipse at 90% 30%, #e9dcff 0, transparent 34%),
            linear-gradient(160deg, #fffaf0 0%, #f5f0ff 52%, #e9faff 100%);
    }}
    [data-testid="stHeader"] {{ background: transparent; }}
    [data-testid="stMainBlockContainer"] {{
        max-width: 720px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }}
    .game-title {{
        text-align: center;
        color: #39305f;
        font-size: clamp(2.4rem, 8vw, 3.8rem);
        font-weight: 900;
        letter-spacing: -2px;
        margin: 0;
    }}
    .game-subtitle {{
        text-align: center;
        color: #70698b;
        font-size: 1.15rem;
        margin: 0.2rem 0 1.4rem;
    }}
    [data-testid="stMetric"] {{
        background: rgba(255, 255, 255, 0.82);
        border: 2px solid #ffffff;
        border-radius: 20px;
        padding: 14px 18px;
        box-shadow: 0 8px 22px rgba(67, 55, 112, 0.09);
        text-align: center;
    }}
    [data-testid="stMetricLabel"] {{
        justify-content: center;
        color: #716989;
        font-weight: 700;
    }}
    [data-testid="stMetricValue"] {{
        justify-content: center;
        color: #39305f;
        font-weight: 900;
    }}
    div[data-testid="stHorizontalBlock"] {{
        flex-wrap: nowrap !important;
    }}
    div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {{
        flex: 1 1 0% !important;
        width: 0 !important;
        min-width: 0 !important;
    }}
    div[data-testid="stButton"] button {{
        transition: transform 120ms ease, box-shadow 120ms ease;
    }}
    div[class*="st-key-cell-"] button {{
        width: 100%;
        height: auto;
        aspect-ratio: 1 / 1;
        padding: 0;
        border: 3px solid #d9cef8;
        border-radius: 22px;
        background: rgba(255, 255, 255, 0.9);
        color: #d3c9e8;
        font-size: clamp(2rem, 8vw, 3.2rem);
        font-weight: 900;
        box-shadow: 0 7px 0 #d9cef8, 0 12px 20px rgba(67, 55, 112, 0.08);
    }}
    div[class*="st-key-cell-"] button:hover:enabled {{
        transform: translateY(-3px);
        box-shadow: 0 10px 0 #d9cef8, 0 16px 22px rgba(67, 55, 112, 0.12);
        border-color: #aa96e8;
        color: #9281c4;
    }}
    {cell_styles()}
    .st-key-new-round button {{
        width: 100%;
        min-height: 52px;
        border: 0;
        border-radius: 16px;
        background: linear-gradient(90deg, #7858e8, #a15de0);
        color: white;
        font-size: 1.1rem;
        font-weight: 800;
        box-shadow: 0 6px 0 #6543c7;
    }}
    .st-key-new-round button:hover {{
        border: 0;
        color: white;
        filter: brightness(1.06);
        transform: translateY(-2px);
    }}
    .st-key-reset-scores button {{
        display: block;
        margin: 0 auto;
        border: 0;
        color: #716989;
        background: transparent;
        font-weight: 700;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


def reset_game() -> None:
    st.session_state.board = create_board()
    st.session_state.game_over = False
    st.session_state.message = "Your turn! Pick a square."
    st.session_state.result = ""


def initialize_state() -> None:
    if "board" not in st.session_state:
        reset_game()
    else:
        if "game_over" not in st.session_state:
            st.session_state.game_over = False
        if "message" not in st.session_state:
            st.session_state.message = "Your turn! Pick a square."
        if "result" not in st.session_state:
            st.session_state.result = ""
    if "scores" not in st.session_state:
        st.session_state.scores = {"You": 0, "Computer": 0, "Draws": 0}


def finish_game(result: str, message: str) -> None:
    st.session_state.game_over = True
    st.session_state.result = result
    st.session_state.message = message
    st.session_state.scores[result] += 1


def play_move(index: int) -> None:
    board = st.session_state.board
    if st.session_state.game_over or board[index] != " ":
        return

    board[index] = "X"
    if get_winner(board) == "X":
        finish_game("You", "🎉 You win! Great job!")
        return
    if " " not in board:
        finish_game("Draws", "🤝 It's a draw! Nice game!")
        return

    board[get_computer_move(board)] = "O"
    if get_winner(board) == "O":
        finish_game("Computer", "🤖 The computer got this one. Play again?")
    elif " " not in board:
        finish_game("Draws", "🤝 It's a draw! Nice game!")
    else:
        st.session_state.message = "Your turn! Pick a square."


def reset_scores() -> None:
    st.session_state.scores = {"You": 0, "Computer": 0, "Draws": 0}


initialize_state()

st.markdown('<p class="game-title">🎮 Tic-Tac-Toe</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="game-subtitle">You are ✖️ &nbsp;·&nbsp; Computer is 🟢</p>',
    unsafe_allow_html=True,
)

score_columns = st.columns(3)
for column, (label, score) in zip(score_columns, st.session_state.scores.items()):
    column.metric(label, score)

st.write("")
for row in range(3):
    columns = st.columns(3, gap="small")
    for column in range(3):
        index = row * 3 + column
        value = st.session_state.board[index]
        label = value if value != " " else str(index + 1)
        columns[column].button(
            label,
            key=f"cell-{index}",
            disabled=st.session_state.game_over or value != " ",
            on_click=play_move,
            args=(index,),
            use_container_width=True,
        )

if st.session_state.result == "You":
    st.success(st.session_state.message)
elif st.session_state.result == "Computer":
    st.warning(st.session_state.message)
elif st.session_state.result == "Draws":
    st.info(st.session_state.message)
else:
    st.info(f"✨ {st.session_state.message}")

st.button(
    "🔄  New Round",
    key="new-round",
    type="primary",
    on_click=reset_game,
    use_container_width=True,
)
st.button(
    "Reset scores",
    key="reset-scores",
    on_click=reset_scores,
)
