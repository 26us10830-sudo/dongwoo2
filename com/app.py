import streamlit as st

from data import PROGRAMMER_INFO
from quiz import show_quiz
from community import show_community
from style import apply_style


# =========================================
# 기본 설정
# =========================================

st.set_page_config(
    page_title="프로그래머 정보포털",
    page_icon="💻",
    layout="wide"
)

apply_style()


# =========================================
# 사이드바
# =========================================

st.sidebar.markdown(
    """
    <div style="
        text-align:center;
        color:#1595cf;
        font-size:27px;
        font-weight:900;
        margin-bottom:5px;
    ">
        💻 PROGRAMMER
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown(
    """
    <div style="
        text-align:center;
        color:#555555;
        font-size:13px;
        margin-bottom:25px;
    ">
        프로그래머 정보포털
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown("### 메뉴")

menu = st.sidebar.radio(
    "",
    [
        "메인",
        "퀴즈",
        "소통방"
    ]
)

st.sidebar.divider()

st.sidebar.write(
    "💻 프로그래머의 직업과\n"
    "진로 정보를 알아보세요."
)


# =========================================
# 메인 화면
# =========================================

if menu == "메인":

    # -----------------------------------------
    # PROGRAMMER
    # -----------------------------------------

    st.html("""
    <div class="programmer-logo">
        💻 PROGRAMMER
    </div>

    <div class="programmer-subtitle">
        프로그래머 진로정보포털
    </div>
    """)


    # -----------------------------------------
    # 유튜브 영상
    # -----------------------------------------

    st.html("""
    <div class="section-title">
        🎬 프로그래머 관련 영상
    </div>

    <div class="section-description">
        프로그래머와 프로그래밍에 관한 영상을 시청해 보세요.
    </div>
    """)

    videos = [
        {
            "title": "프로그래밍 기초 강의",
            "url": "https://www.youtube.com/watch?v=P3CasrExlmE"
        },
        {
            "title": "Python프로그래밍 입문 강의",
            "url": "https://www.youtube.com/watch?v=b093aqAZiPU"
        },
        {
            "title": "컴퓨터공학과 체험 영상",
            "url": "https://www.youtube.com/watch?v=-k_Q9Svr7j4"
        }
    ]

    video_cols = st.columns(3)

    for col, video in zip(video_cols, videos):

        with col:
            st.subheader(video["title"])
            st.video(video["url"])


    # -----------------------------------------
    # 프로그래머 소개
    # -----------------------------------------

    st.html("""
    <div class="section-title">
        💻 프로그래머 소개
    </div>

    <div class="section-description">
        프로그래머가 하는 일과 필요한 능력을 알아보세요.
    </div>
    """)

    description = PROGRAMMER_INFO["description"]

    st.html(f"""
    <div class="info-main">

        <div class="info-main-title">
            프로그래머란?
        </div>

        <div class="info-main-text">
            {description}
        </div>

    </div>
    """)


    # -----------------------------------------
    # 필요한 능력
    # -----------------------------------------

    st.html("""
    <div class="section-title">
        🛠️ 프로그래머에게 필요한 능력
    </div>

    <div class="section-description">
        프로그래머가 갖추면 좋은 주요 능력입니다.
    </div>
    """)

    skills = PROGRAMMER_INFO["skills"]

    skill_cols = st.columns(3)

    for i, skill in enumerate(skills):

        with skill_cols[i % 3]:

            st.html(f"""
            <div class="info-card">

                <div class="card-title">
                    💡 {skill}
                </div>

                <div class="card-text">
                    프로그래머에게 도움이 되는
                    중요한 능력입니다.
                </div>

            </div>
            """)


    # -----------------------------------------
    # 활동 분야
    # -----------------------------------------

    st.html("""
    <div class="section-title">
        🌐 프로그래머의 활동 분야
    </div>

    <div class="section-description">
        프로그래머는 다양한 분야에서 활동할 수 있습니다.
    </div>
    """)

    fields = PROGRAMMER_INFO["fields"]

    field_cols = st.columns(3)

    for i, field in enumerate(fields):

        with field_cols[i % 3]:

            st.html(f"""
            <div class="info-card">

                <div class="card-title">
                    🌐 {field}
                </div>

                <div class="card-text">
                    프로그래머가 활동할 수 있는
                    대표적인 분야입니다.
                </div>

            </div>
            """)


# =========================================
# 퀴즈방
# =========================================
elif menu == "퀴즈":

    show_quiz()


# =========================================
# 소통방
# =========================================

elif menu == "소통방":

    show_community()


# =========================================
# 푸터
# =========================================

st.html("""
<div class="footer">

    <b>PROGRAMMER</b>
    · 프로그래머 진로정보포털

    <br>

    프로그래머의 직업, 능력, 활동 분야와
    진로 정보를 소개하는 웹 앱입니다.

    <br><br>

    © 2026 PROGRAMMER INFORMATION PORTAL

</div>
""")
