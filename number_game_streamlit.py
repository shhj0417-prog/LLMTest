import random
import streamlit as st


def main():
    st.title("숫자 맞추기 게임")
    st.write("1부터 100 사이의 숫자를 맞춰보세요.")

    if "target" not in st.session_state:
        st.session_state.target = random.randint(1, 100)
        st.session_state.attempts = 0
        st.session_state.message = ""

    guess = st.number_input("숫자를 입력하세요:", min_value=1, max_value=100, step=1)

    if st.button("제출"):
        st.session_state.attempts += 1
        if guess < st.session_state.target:
            st.session_state.message = "너무 낮습니다. 다시 시도해보세요."
        elif guess > st.session_state.target:
            st.session_state.message = "너무 높습니다. 다시 시도해보세요."
        else:
            st.session_state.message = f"정답입니다! 시도 횟수: {st.session_state.attempts}"

    st.write(st.session_state.message)

    if st.session_state.message.startswith("정답입니다"):
        if st.button("다시 시작"):
            st.session_state.target = random.randint(1, 100)
            st.session_state.attempts = 0
            st.session_state.message = ""


if __name__ == "__main__":
    main()
