import streamlit as st
from datetime import datetime
import pytz
from streamlit_autorefresh import st_autorefresh

# 페이지 설정
st.set_page_config(page_title="🕐 Multi-Timezone Digital Clock", page_icon="🕐", layout="wide")
st.title("🕐 Multi-Timezone Digital Clock")
st.write("여러 시간대의 현재 시간을 실시간으로 확인하세요")

# 자동 새로고침 (매 1초마다)
st_autorefresh(interval=1000)

# 시간대 설정
timezones = {
    "🇰🇷 Seoul (KST)": "Asia/Seoul",
    "🇯🇵 Tokyo (JST)": "Asia/Tokyo",
    "🇨🇳 Shanghai (CST)": "Asia/Shanghai",
    "🇬🇧 London (GMT/BST)": "Europe/London",
    "🇺🇸 New York (EST/EDT)": "America/New_York",
    "🇺🇸 Los Angeles (PST/PDT)": "America/Los_Angeles",
    "🇸🇬 Singapore (SGT)": "Asia/Singapore",
    "🇦🇺 Sydney (AEDT/AEST)": "Australia/Sydney",
    "🇦🇪 Dubai (GST)": "Asia/Dubai",
    "🇮🇳 India (IST)": "Asia/Kolkata",
}

# 컬럼 레이아웃
col1, col2, col3 = st.columns(3)

timezone_list = list(timezones.items())

for idx, (name, tz) in enumerate(timezone_list):
    if idx % 3 == 0:
        col = col1
    elif idx % 3 == 1:
        col = col2
    else:
        col = col3
    
    with col:
        # 각 시간대의 현재 시간 구하기
        current_time = datetime.now(pytz.timezone(tz))
        time_str = current_time.strftime("%H:%M:%S")
        date_str = current_time.strftime("%Y-%m-%d")
        
        # 시간대별 박스 표시
        st.markdown(f"""
        <div style="background-color: #1f77b4; padding: 20px; border-radius: 10px; text-align: center; margin: 10px 0;">
            <h3 style="margin: 0; color: white;">{name}</h3>
            <div style="font-size: 48px; font-weight: bold; color: #00ff00; font-family: 'Courier New', monospace; margin: 10px 0;">
                {time_str}
            </div>
            <p style="margin: 0; color: #cccccc;">{date_str}</p>
        </div>
        """, unsafe_allow_html=True)

# 추가 정보
st.divider()
st.subheader("⏱️ Timezone Information")

col1, col2 = st.columns(2)

with col1:
    st.info("💡 **팁**: 이 시계는 매 초마다 자동으로 업데이트됩니다.")

with col2:
    # 현재 UTC 시간
    utc_time = datetime.now(pytz.UTC)
    st.info(f"🌍 **UTC Time**: {utc_time.strftime('%H:%M:%S')}")
