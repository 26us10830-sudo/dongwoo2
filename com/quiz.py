import streamlit as st
import random

from data import QUIZ_DATA


def make_quiz_questions():
    """문제 10개를 뽑고 선택지 순서를 섞는다."""

    selected_questions = random.sample(
        QUIZ_DATA,
        min(10, len(QUIZ_DATA))
    )

    questions = []

    for quiz in selected_questions:

        # 선택지를 복사해서 섞기
        shuffled_options = quiz["options"].copy()
        random.shuffle(shuffled_options)

        questions.append({
            "question": quiz["question"],
            "options": shuffled_options,
            "answer": quiz["answer"]
        })

    return questions


def show_quiz():

    st.title("🧠 프로그래머 퀴즈")
    st.write("프로그래머에 대해 얼마나 알고 있는지 확인해 보세요!")

    # ==========================================
    # 처음 퀴즈 문제 생성
    # ==========================================

    if "quiz_questions" not in st.session_state:

        st.session_state.quiz_questions = make_quiz_questions()

    # 정답 확인 여부
    if "quiz_checked" not in st.session_state:

        st.session_state.quiz_checked = False

    questions = st.session_state.quiz_questions

    st.divider()

    # ==========================================
    # 문제 출력
    # ==========================================

    for i, quiz in enumerate(questions):

        st.subheader(f"{i + 1}번 문제")

        st.write(quiz["question"])

        # 정답 확인 후에는 선택지를 변경할 수 없게 함
        st.radio(
            "정답을 선택하세요.",
            quiz["options"],
            key=f"quiz_{i}",
            disabled=st.session_state.quiz_checked
        )

        # ==========================================
        # 정답 확인 후 결과 표시
        # ==========================================

        if st.session_state.quiz_checked:

            selected = st.session_state.get(f"quiz_{i}")

            if selected == quiz["answer"]:

                st.success("✅ 정답입니다!")

            else:

                st.error(
                    f"❌ 틀렸습니다. 정답은 **{quiz['answer']}**입니다."
                )

        st.divider()

    # ==========================================
    # 정답 확인 전
    # ==========================================

    if not st.session_state.quiz_checked:

        with st.form("check_quiz_form"):

            check_button = st.form_submit_button(
                "📊 문제 확인",
                use_container_width=True,
                type="primary"
            )

        if check_button:

            st.session_state.quiz_checked = True

            st.rerun()

    # ==========================================
    # 정답 확인 후
    # ==========================================

    else:

        # 점수 계산
        score = 0

        for i, quiz in enumerate(questions):

            selected = st.session_state.get(f"quiz_{i}")

            if selected == quiz["answer"]:

                score += 1

        st.subheader("📊 퀴즈 결과")

        st.success(
            f"총 {len(questions)}문제 중 {score}문제를 맞혔습니다!"
        )

        if score == len(questions):

            st.balloons()
            st.write("🎉 모든 문제를 맞혔습니다!")

        elif score >= len(questions) // 2:

            st.write("👍 잘했습니다! 조금만 더 공부해 보세요.")

        else:

            st.write("📚 프로그래머에 대해 조금 더 알아봅시다.")

        st.divider()

        # ==========================================
        # 새 문제 풀기
        # ==========================================

        with st.form("new_quiz_form"):

            new_quiz_button = st.form_submit_button(
                "🔄 새 문제 풀기",
                use_container_width=True,
                type="primary"
            )

        if new_quiz_button:

            # 새로운 문제와 선택지 순서 생성
            st.session_state.quiz_questions = make_quiz_questions()

            # 다시 문제를 풀 수 있도록 초기화
            st.session_state.quiz_checked = False

            # 기존 선택 답안 삭제
            for i in range(10):

                key = f"quiz_{i}"

                if key in st.session_state:

                    del st.session_state[key]

            st.rerun()