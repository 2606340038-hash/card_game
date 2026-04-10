import streamlit as st
from deck import Deck
from poker_logic import evaluate_hand

# 1. 페이지 초기 설정
st.set_page_config(page_title="1v1 Poker Game", layout="wide")
st.title("🃏 1v1 포커 게임")

# 2. 세션 상태 초기화 (게임 데이터 유지)
if 'deck' not in st.session_state:
    st.session_state.deck = Deck()
    # draw_cards 대신 draw_card를 5번 호출하여 에러 방지 (리스트 컴프리헨션)
    # 만약 deck.py의 함수 이름이 draw()라면 아래 draw_card()를 draw()로 바꾸세요.
    st.session_state.player_hand = [st.session_state.deck.draw_card() for _ in range(5)]
    st.session_state.cpu_hand = [st.session_state.deck.draw_card() for _ in range(5)]
    st.session_state.has_changed = False  # 카드 교체 여부
    st.session_state.game_over = False    # 승부 보기 클릭 여부

# --- 사이드바: 게임 리셋 ---
if st.sidebar.button("새 게임 시작"):
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()

# 3. 플레이어 카드 영역
st.subheader("👤 내 카드")
p_cols = st.columns(5)
selected_indices = []

for i, card in enumerate(st.session_state.player_hand):
    with p_cols[i]:
        # 카드가 객체라면 card.display() 등으로 출력 형식을 맞추세요.
        st.info(f"{card}")  
        # 교체 전이고 결과 보기 전일 때만 체크박스 노출
        if not st.session_state.has_changed and not st.session_state.game_over:
            if st.checkbox("교체", key=f"change_{i}"):
                selected_indices.append(i)

# --- 카드 교체 로직 (즉시 반영) ---
if not st.session_state.has_changed and not st.session_state.game_over:
    if st.button("🃏 선택한 카드 교체하기 (1회 한정)"):
        if selected_indices:
            for idx in selected_indices:
                # 덱에서 새 카드를 뽑아 해당 위치 교체
                st.session_state.player_hand[idx] = st.session_state.deck.draw_card()
            st.session_state.has_changed = True
            st.rerun()  # ★ 중요: 즉시 새로고침하여 바뀐 카드를 화면에 보여줌
        else:
            st.warning("교체할 카드를 선택해 주세요!")
elif st.session_state.has_changed and not st.session_state.game_over:
    st.success("✅ 카드가 교체되었습니다. [승부 보기]를 눌러주세요!")

st.divider()

# 4. CPU 카드 영역 (승부 보기 전까지는 숨김)
st.subheader("🤖 CPU 카드")
c_cols = st.columns(5)
for i in range(5):
    with c_cols[i]:
        if st.session_state.game_over:
            st.warning(f"{st.session_state.cpu_hand[i]}")
        else:
            st.write("❓")

# 5. 승부 보기 및 결과 판정
if not st.session_state.game_over:
    if st.button("🔥 승부 보기", type="primary"):
        st.session_state.game_over = True
        st.rerun()

if st.session_state.game_over:
    # poker_logic.py의 evaluate_hand 함수가 (점수, 이름)을 반환한다고 가정
    p_score, p_name = evaluate_hand(st.session_state.player_hand)
    c_score, c_name = evaluate_hand(st.session_state.cpu_hand)
    
    col1, col2 = st.columns(2)
    col1.metric("나의 족보", p_name)
    col2.metric("CPU 족보", c_name)
    
    if p_score > c_score:
        st.balloons()
        st.success("🎉 승리했습니다!")
    elif p_score < c_score:
        st.error("💀 패배했습니다...")
    else:
        st.info("🤝 무승부입니다!")