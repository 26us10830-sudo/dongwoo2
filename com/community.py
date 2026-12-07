import streamlit as st


# 게시글 추가 함수
def add_post():

    nickname = st.session_state.get("nickname_input", "")
    message = st.session_state.get("message_input", "")

    if nickname.strip() and message.strip():

        st.session_state.posts.append({
            "nickname": nickname,
            "message": message,
            "replies": []
        })

        # 입력칸 초기화
        st.session_state.nickname_input = ""
        st.session_state.message_input = ""

        st.session_state.post_success = True

    else:

        st.session_state.post_success = False
        st.session_state.post_error = True


# 답글 추가 함수
def add_reply(post_index):

    nickname = st.session_state.get(
        f"reply_nickname_{post_index}", ""
    )

    message = st.session_state.get(
        f"reply_message_{post_index}", ""
    )

    if nickname.strip() and message.strip():

        st.session_state.posts[post_index]["replies"].append({
            "nickname": nickname,
            "message": message
        })

        # 답글 입력칸 초기화
        st.session_state[
            f"reply_nickname_{post_index}"
        ] = ""

        st.session_state[
            f"reply_message_{post_index}"
        ] = ""

        st.session_state.reply_success = True

    else:

        st.session_state.reply_success = False


def show_community():

    st.title("💬 프로그래머 소통방")

    st.write(
        "프로그래밍에 대해 궁금한 점이나 "
        "자신이 만든 것을 자유롭게 공유해 보세요!"
    )

    # 게시글 저장
    if "posts" not in st.session_state:
        st.session_state.posts = []

    if "post_error" not in st.session_state:
        st.session_state.post_error = False

    st.divider()

    # ==================================
    # 글 작성
    # ==================================

    st.subheader("✏️ 글 작성")

    st.text_input(
        "닉네임",
        key="nickname_input"
    )

    st.text_area(
        "내용을 입력하세요.",
        key="message_input"
    )

    st.button(
        "📤 게시하기",
        on_click=add_post
    )

    # 게시 결과
    if st.session_state.get("post_success", False):

        st.success("게시글이 등록되었습니다!")

        st.session_state.post_success = False

    if st.session_state.get("post_error", False):

        st.warning(
            "닉네임과 내용을 모두 입력해주세요."
        )

        st.session_state.post_error = False

    st.divider()

    # ==================================
    # 게시글
    # ==================================

    st.subheader("📋 게시글")

    if len(st.session_state.posts) == 0:

        st.info(
            "아직 게시글이 없습니다. "
            "첫 번째 글을 작성해 보세요!"
        )

    else:

        for i, post in enumerate(
            st.session_state.posts
        ):

            st.markdown(
                f"### 📝 게시글 {i + 1}"
            )

            st.write(
                f"**👤 {post['nickname']}**"
            )

            st.write(post["message"])

            # ==================================
            # 답글
            # ==================================

            with st.expander(
                "💬 답글 보기 / 작성"
            ):

                if len(post["replies"]) > 0:

                    st.write("**답글**")

                    for reply in post["replies"]:

                        st.write(
                            f"↳ **{reply['nickname']}**: "
                            f"{reply['message']}"
                        )

                else:

                    st.write(
                        "아직 답글이 없습니다."
                    )

                st.write("")

                st.text_input(
                    "답글 닉네임",
                    key=f"reply_nickname_{i}"
                )

                st.text_area(
                    "답글 내용",
                    key=f"reply_message_{i}"
                )

                st.button(
                    "💬 답글 작성",
                    key=f"reply_button_{i}",
                    on_click=add_reply,
                    args=(i,)
                )

            st.divider()

    # ==================================
    # 신고
    # ==================================

    st.subheader("🚨 게시글 신고")

    if len(st.session_state.posts) == 0:

        st.info("신고할 게시글이 없습니다.")

    else:

        post_options = []

        for i, post in enumerate(
            st.session_state.posts
        ):

            # 게시글 내용이 너무 길면 앞부분만 표시
            preview = post["message"][:30]

            if len(post["message"]) > 30:
                preview += "..."

            post_options.append(
                f"게시글 {i + 1} - "
                f"{post['nickname']}: {preview}"
            )

        selected_post = st.selectbox(
            "신고할 게시글을 선택하세요.",
            post_options
        )

        report_reason = st.text_area(
            "신고 사유",
            placeholder="신고하려는 이유를 작성해주세요."
        )

        if st.button("🚨 신고하기"):

            if report_reason.strip():

                st.success(
                    f"{selected_post}에 대한 "
                    "신고가 접수되었습니다."
                )

            else:

                st.warning(
                    "신고 사유를 입력해주세요."
                )