import os
import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(page_title="인물퀴즈게임", page_icon="🕹️", layout="centered")

# 2. 게임 UI 커스텀 CSS (오락실 도트 게임 스타일)
st.markdown(
    """
<style>
    /* 레트로 픽셀 웹폰트(Neo둥근모) 불러오기 */
    @import url('https://cdn.jsdelivr.net/gh/neodgm/neodgm-webfont@latest/neodgm/style.css');

    /* 전체 폰트 적용 */
    html, body, [class*="css"], .stApp, button, input {
        font-family: 'NeoDunggeunmo', sans-serif !important;
    }

    .stApp {
        background-color: #16161a;
        color: #fffffe;
    }
    
    header {visibility: hidden;}

    /* 깔끔한 3D 픽셀 게임 타이틀 */
    .game-title {
        text-align: center;
        font-size: 3.2rem;
        color: #ff8906;
        text-shadow: 4px 4px 0px #f25f4c, 7px 7px 0px #000000;
        margin-bottom: 15px;
        letter-spacing: 3px;
    }

    /* 상단 상태바 (HUD) */
    .hud-bar {
        display: flex;
        justify-content: space-between;
        background-color: #242629;
        border: 3px solid #fffffe;
        box-shadow: 5px 5px 0px #7f5af0;
        padding: 15px 25px;
        margin-bottom: 25px;
        font-size: 1.3rem;
    }

    /* 힌트 박스 */
    .hint-box {
        background-color: #242629;
        border: 2px solid #2cb67d;
        padding: 12px 15px;
        margin: 10px 0;
        color: #fffffe;
        font-size: 1.1rem;
    }

    /* 입력창 */
    .stTextInput input {
        background-color: #242629 !important;
        color: #fffffe !important;
        border: 3px solid #7f5af0 !important;
        border-radius: 0px !important;
        font-size: 1.3rem !important;
        text-align: center;
    }

    /* 버튼 */
    .stButton > button {
        width: 100%;
        border-radius: 0px !important;
        border: 2px solid #fffffe !important;
        box-shadow: 4px 4px 0px #000000;
        font-size: 1.2rem !important;
        padding: 10px;
    }
</style>
""",
    unsafe_allow_html=True,
)

# 3. 퀴즈 데이터
if "quiz_data" not in st.session_state:
    st.session_state.quiz_data = [
        {
            "image": "songkang.jpg",
            "answers": ["송강"],
            "hints": ["배우", "투바투"],
        },
        {
            "image": "yeonjun.jpg",
            "answers": ["최연준", "연준"],
            "hints": ["잘생김 / 아이돌", "하이브 소속"],
        },
        {
            "image": "maru.jpg",
            "answers": ["마루"],
            "hints": ["애니메이션", "강아지"],
        },
    ]

# 4. 게임 상태 초기화
if "current_index" not in st.session_state:
    st.session_state.current_index = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "lives" not in st.session_state:
    st.session_state.lives = 3  # 목숨 3개
if "hint_level" not in st.session_state:
    st.session_state.hint_level = 0
if "submitted" not in st.session_state:
    st.session_state.submitted = False
if "is_correct" not in st.session_state:
    st.session_state.is_correct = False

total_q = len(st.session_state.quiz_data)
current_q = st.session_state.current_index

# --- 타이틀 출력 ---
st.markdown('<div class="game-title">🕹️ 인물퀴즈게임</div>', unsafe_allow_html=True)

# --- 상단 상태바 (HUD) ---
hearts = "❤️" * st.session_state.lives + "🖤" * (3 - st.session_state.lives)
stage_text = (
    f"STAGE {min(current_q + 1, total_q)} / {total_q}"
    if st.session_state.lives > 0 and current_q < total_q
    else "FINISH"
)

st.markdown(
    f"""
<div class="hud-bar">
    <span style="color:#00F5D4;">🚩 {stage_text}</span>
    <span style="color:#FEE440;">⭐ SCORE: {st.session_state.score * 100}</span>
    <span>{hearts}</span>
</div>
""",
    unsafe_allow_html=True,
)

# --- 게임 오버 화면 (목숨이 0이 되었을 때) ---
if st.session_state.lives <= 0:
    st.markdown(
        """
    <div style="background-color:#2b0909; border: 3px solid #ff2a2a; padding:30px; text-align:center; margin-top:20px;">
        <h1 style="color:#ff2a2a; font-size:3.5rem; margin:0;">💀 GAME OVER 💀</h1>
        <p style="font-size:1.2rem; color:#ffaaaa; margin-top:10px;">목숨을 모두 잃었습니다!</p>
    </div>
    """,
        unsafe_allow_html=True,
    )
    st.write("")
    if st.button("🔄 코인 넣고 다시 도전하기 (RESTART)", type="primary"):
        st.session_state.current_index = 0
        st.session_state.score = 0
        st.session_state.lives = 3
        st.session_state.hint_level = 0
        st.session_state.submitted = False
        st.rerun()

# --- 게임 클리어 화면 (모든 문제 완료) ---
elif current_q >= total_q:
    st.balloons()
    st.markdown(
        f"""
    <div style="background-color:#242629; border: 3px solid #ff8906; padding:30px; text-align:center; box-shadow: 6px 6px 0px #7f5af0;">
        <h1 style="color:#ff8906; font-size:3rem;">🏆 STAGE CLEAR! 🏆</h1>
        <h2 style="color:#2cb67d;">최종 점수: {st.session_state.score * 100} 점</h2>
        <p style="color:#fffffe;">남은 목숨: {hearts}</p>
    </div>
    """,
        unsafe_allow_html=True,
    )
    st.write("")
    if st.button("🔄 처음부터 다시 플레이", type="primary"):
        st.session_state.current_index = 0
        st.session_state.score = 0
        st.session_state.lives = 3
        st.session_state.hint_level = 0
        st.session_state.submitted = False
        st.rerun()

# --- 메인 게임 플레이 화면 ---
else:
    quiz = st.session_state.quiz_data[current_q]

    left_col, right_col = st.columns([1.1, 1])

    # [왼쪽] 캐릭터/인물 액자 프레임
    with left_col:
        img_path = quiz["image"]
        if os.path.exists(img_path):
            st.image(img_path, use_container_width=True)
        else:
            st.markdown(
                f"""
            <div style="border: 3px dashed #7f5af0; height: 320px; display: flex; flex-direction: column; justify-content: center; align-items: center; background-color: #242629; text-align: center; padding: 20px;">
                <span style="font-size: 4rem;">❓</span>
                <p style="color: #7f5af0; font-weight: bold; margin-top: 10px;">WHO IS THIS?</p>
                <p style="color: #94a1b2; font-size: 0.9rem;">({img_path} 파일을 넣어주세요)</p>
            </div>
            """,
                unsafe_allow_html=True,
            )

    # [오른쪽] 조작 패널 (힌트 & 정답 입력)
    with right_col:
        st.markdown("### 🎯 WHO IS IT?")

        # 힌트 버튼
        if st.button("💡 힌트 찬스 사용 (최대 2회)"):
            if st.session_state.hint_level < 2:
                st.session_state.hint_level += 1
            else:
                st.toast("힌트를 모두 사용했습니다!", icon="⚠️")

        # 힌트 출력
        if st.session_state.hint_level >= 1:
            st.markdown(
                f'<div class="hint-box"><b>HINT 1:</b> {quiz["hints"][0]}</div>',
                unsafe_allow_html=True,
            )
        if st.session_state.hint_level >= 2:
            st.markdown(
                f'<div class="hint-box"><b>HINT 2:</b> {quiz["hints"][1]}</div>',
                unsafe_allow_html=True,
            )

        st.write("")

        # 정답 입력창
        user_input = st.text_input(
            "정답 입력",
            placeholder="이름을 입력하고 제출!",
            label_visibility="collapsed",
            key=f"input_{current_q}",
            disabled=st.session_state.submitted,
        )

        # 제출 버튼
        if (
            st.button(
                "🔥 정답 외치기!", type="primary", disabled=st.session_state.submitted
            )
            and user_input
        ):
            st.session_state.submitted = True
            if user_input.strip() in quiz["answers"]:
                st.session_state.is_correct = True
                st.session_state.score += 1
            else:
                st.session_state.is_correct = False
                st.session_state.lives -= 1
            st.rerun()

        # 결과 판정 및 다음 스테이지 버튼
        if st.session_state.submitted:
            if st.session_state.is_correct:
                st.success("🎉 정답! +100점 획득!")
            else:
                st.error(f"💥 땡! 정답은 [{quiz['answers'][0]}] (목숨 -1)")

            if st.session_state.lives > 0:
                if st.button("⏭️ NEXT STAGE"):
                    st.session_state.current_index += 1
                    st.session_state.hint_level = 0
                    st.session_state.submitted = False
                    st.rerun()
            else:
                if st.button("결과 확인하기"):
                    st.rerun()