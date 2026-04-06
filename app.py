import streamlit as st

# 1. 세션 상태 초기화 (웹 새로고침 시 데이터가 날아가지 않도록 저장)
if 'total_walk' not in st.session_state:
    st.session_state.total_walk = 0
if 'total_kcal' not in st.session_state:
    st.session_state.total_kcal = 0

# 2. 웹 페이지 헤더
st.title("🏃 에코 워킹 챌린지")
st.divider() # 가로줄 그어주기

# 3. 사용자 기본 설정 (두 칸으로 나누어서 배치)
col1, col2 = st.columns(2)
with col1:
    weight = st.number_input("몸무게 (kg)", min_value=1.0, value=70.0, step=1.0)
with col2:
    goal_kcal = st.number_input("목표 칼로리 (kcal)", min_value=1.0, value=300.0, step=10.0)

# 4. 걸음 수 입력 및 누적 버튼
st.subheader("오늘의 걸음 기록하기")
current_walk = st.number_input("추가 걸음 수", min_value=0, step=100)

if st.button("걸음 수 누적하기"):
    st.session_state.total_walk += current_walk
    burned_kcal = weight * 0.0005 * current_walk
    st.session_state.total_kcal += burned_kcal

# 5. 달성률 계산 (최대 1.0 = 100%)
percent = min(1.0, st.session_state.total_kcal / goal_kcal)

# 6. 시각화 화면 출력
st.divider()
if percent >= 1.0:
    st.success("🎉 축하합니다! 목표를 달성하여 열매가 맺혔습니다! 🍎")
    st.balloons()  # 화면에 풍선이 날아가는 축하 애니메이션!
else:
    st.info("목표를 향해 열심히 걷고 있습니다! 🌱 -> 🌿 -> 🌳")

# 스트림릿 내장 진행바(Progress Bar) 기능 활용
st.progress(percent)

# 대시보드 형태로 수치 깔끔하게 보여주기
col3, col4 = st.columns(2)
with col3:
    st.metric(label="누적 걸음 수", value=f"{st.session_state.total_walk:,} 보")
with col4:
    st.metric(label="소모 칼로리 / 목표", value=f"{st.session_state.total_kcal:.1f} / {goal_kcal} kcal")