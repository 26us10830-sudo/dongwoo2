
import streamlit as st


def apply_style():

    st.markdown("""
    <style>

    /* =================================
       전체 화면
    ================================= */

    .stApp {
        background-color: #d7f1fc;
    }

    .block-container {
        max-width: 1250px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }


    /* =================================
       사이드바
    ================================= */

    [data-testid="stSidebar"] {
        background-color: white;
        border-right: 1px solid #c7e4f2;
    }

    [data-testid="stSidebar"] * {
        color: #222222 !important;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #1595cf !important;
    }


    /* =================================
       PROGRAMMER
    ================================= */

    .programmer-logo {
        text-align: center;
        color: #1595cf;
        font-size: 48px;
        font-weight: 900;
        letter-spacing: 3px;
        margin-top: 10px;
        margin-bottom: 5px;
    }

    .programmer-subtitle {
        text-align: center;
        color: #555555;
        font-size: 14px;
        margin-bottom: 30px;
    }


    /* =================================
       섹션 제목
    ================================= */

    .section-title {
        color: #111111;
        font-size: 28px;
        font-weight: 800;
        text-align: center;
        margin-top: 30px;
        margin-bottom: 8px;
    }

    .section-description {
        color: #333333;
        font-size: 15px;
        text-align: center;
        margin-bottom: 20px;
    }


    /* =================================
       프로그래머 소개
    ================================= */

    .info-main {
        background-color: #9fddf5;
        border: 1px solid #73c9eb;
        border-radius: 20px;
        padding: 35px;
        text-align: center;
        margin-top: 10px;
        margin-bottom: 30px;
    }

    .info-main-title {
        color: #111111;
        font-size: 31px;
        font-weight: 800;
        margin-bottom: 18px;
    }

    .info-main-text {
        color: #111111;
        font-size: 17px;
        line-height: 2;
    }


    /* =================================
       정보 카드
    ================================= */

    .info-card {
        background-color: #9fddf5;
        border: 1px solid #73c9eb;
        border-radius: 16px;
        padding: 25px;
        min-height: 150px;
        margin-bottom: 18px;
        box-shadow: 0 3px 10px rgba(0, 0, 0, 0.05);
        text-align: center;
    }

    .card-title {
        color: #111111;
        font-size: 20px;
        font-weight: 800;
        margin-bottom: 12px;
    }

    .card-text {
        color: #111111;
        font-size: 15px;
        line-height: 1.7;
    }


    /* =================================
       Streamlit 기본 글씨
    ================================= */

    .stMarkdown,
    .stText,
    .stCaption,
    p,
    label,
    span {
        color: #111111;
    }


    /* =================================
       입력창
    ================================= */

    [data-testid="stTextInput"] label {
        color: #111111 !important;
        font-weight: 600;
    }

    [data-testid="stTextInput"] input {
        color: #111111 !important;
        background-color: white !important;
    }


    [data-testid="stTextArea"] label {
        color: #111111 !important;
    }

    [data-testid="stTextArea"] textarea {
        color: #111111 !important;
        background-color: white !important;
    }


    /* =================================
       퀴즈
    ================================= */

    [data-testid="stRadio"] label {
        color: #111111 !important;
    }

    [data-testid="stRadio"] p {
        color: #111111 !important;
    }

    [data-testid="stForm"] label {
        color: #111111 !important;
    }

    [data-testid="stForm"] p {
        color: #111111 !important;
    }


    /* =================================
       버튼
    ================================= */

    .stButton > button {
        background-color: #1595cf;
        color: white !important;
        border: none;
        border-radius: 8px;
        min-height: 45px;
        font-weight: 700;
    }

    .stButton > button:hover {
        background-color: #087caf;
        color: white !important;
    }


    /* =================================
       구분선
    ================================= */

    hr {
        border-color: #73c9eb;
    }


    /* =================================
       푸터
    ================================= */

    .footer {
        background-color: #1595cf;
        color: white !important;
        text-align: center;
        padding: 30px;
        margin-top: 50px;
        border-radius: 15px;
        line-height: 1.8;
    }

    .footer b {
        color: white !important;
    }


    /* =================================
       HTML 코드가 화면에 보이는 현상 방지
    ================================= */

    pre,
    code {
        background: transparent !important;
        color: inherit !important;
        font-family: inherit !important;
        white-space: normal !important;
    }
/* ================================
   전체 글자 검정색 통일
================================ */

body,
.stApp,
.stApp * {
    color: #000000 !important;
}


/* ================================
   PROGRAMMER 로고
================================ */

.programmer-logo {
    color: #000000 !important;
}

.programmer-subtitle {
    color: #000000 !important;
}


/* ================================
   사이드바
================================ */

[data-testid="stSidebar"] * {
    color: #000000 !important;
}


/* ================================
   상단 메뉴
================================ */

.icon-title {
    color: #000000 !important;
}

.section-title {
    color: #000000 !important;
}

.section-description {
    color: #000000 !important;
}


/* ================================
   메인 배너
================================ */

.banner-small {
    color: #000000 !important;
}

.banner-title {
    color: #000000 !important;
}

.banner-description {
    color: #000000 !important;
}


/* ================================
   정보 영역
================================ */

.info-main-title {
    color: #000000 !important;
}

.info-main-text {
    color: #000000 !important;
}

.card-title {
    color: #000000 !important;
}

.card-text {
    color: #000000 !important;
}


/* ================================
   입력창
================================ */

[data-testid="stTextInput"] label,
[data-testid="stTextInput"] p,
[data-testid="stTextArea"] label,
[data-testid="stTextArea"] p,
[data-testid="stRadio"] label,
[data-testid="stRadio"] p {
    color: #000000 !important;
}


/* ================================
   일반 버튼
================================ */

.stButton > button {
    color: #000000 !important;
}


/* ================================
   문제 확인 버튼
   → quiz.py에서 type="primary" 사용
================================ */

.stButton > button[kind="primary"] {
    color: #ffffff !important;
}


/* ================================
   푸터
================================ */

.footer,
.footer b {
    color: #000000 !important;
}/* 문제 확인 버튼 글자색 흰색 */

[data-testid="stFormSubmitButton"] button[kind="primary"] {
    color: #ffffff !important;
    background-color: #1595cf !important;
    border: none !important;
}

[data-testid="stFormSubmitButton"] button[kind="primary"]:hover {
    color: #ffffff !important;
    background-color: #087caf !important;
}/* =====================================
   정보 및 퀴즈 카드 디자인
===================================== */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #a6def3 !important;
    border: 1px solid #79cbea !important;
    border-radius: 16px !important;
    padding: 20px !important;
    box-shadow: 0 3px 8px rgba(0, 100, 150, 0.08);
}

/* 카드 안쪽 여백 */
div[data-testid="stVerticalBlockBorderWrapper"] > div {
    padding: 5px;
}

/* 구분선 */
hr {
    border-color: #b5e5f5 !important;
}
/* 새 문제 풀기 버튼 글씨 */
.st-key-new_question button {
    color: #ffffff !important;
    background-color: #1595cf !important;
    border: none !important;
}

.st-key-new_question button:hover {
    color: #ffffff !important;
    background-color: #087caf !important;
}
    </style>
    """, unsafe_allow_html=True)
