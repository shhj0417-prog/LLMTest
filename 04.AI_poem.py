import streamlit as st
from openai import AzureOpenAI
import openai
from dotenv import load_dotenv
import os

# 환경 변수 로드
load_dotenv()
endpoint = os.getenv("ENDPOINT")
api_key = os.getenv("API_KEY")
api_type = os.getenv("API_TYPE")
api_version = os.getenv("API_VERSION")

# Azure OpenAI 클라이언트 생성
client = AzureOpenAI(
    azure_endpoint=endpoint,
    api_key=api_key,
    api_version=api_version
)

# Streamlit 앱 구성
st.set_page_config(page_title="AI Poem Chatbot", page_icon="📝")
st.title("📝 AI 시 창작 챗봇")

# 세션 상태에 대화 기록 저장
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "당신은 친절한 AI 어시스턴트입니다."}
    ]

# 입력 폼
with st.form(key="input_form"):
    subject = st.text_input("주제", max_chars=100)
    content = st.text_area("내용", height=100)
    submit = st.form_submit_button("전송")

if submit and subject.strip():
    # 사용자 메시지 추가
    user_prompt = f"주제: {subject}, 내용: {content}"
    st.session_state.messages.append({"role": "user", "content": user_prompt})

    # API 호출
    result = client.chat.completions.create(
        model="gpt-4.1",
        temperature=0.7,
        messages=[
            {"role": "system", "content": "You are a AI po poet."},
            {"role": "user", "content": f"{subject}를 주제로 {content}에 대한 시를 지어줘"}
        ]
    )

    # 응답 처리
    reply = result.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": reply})

# 대화 히스토리 표시
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    elif msg["role"] == "assistant":
        st.chat_message("assistant").write(msg["content"])
    else:
        # system 메시지는 화면에 출력하지 않음
        pass
