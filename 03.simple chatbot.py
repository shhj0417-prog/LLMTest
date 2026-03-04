from openai import AzureOpenAI

import openai
from dotenv import load_dotenv
import os

load_dotenv()

endpoint = os.getenv("ENDPOINT")
api_key = os.getenv("API_KEY")
api_type = os.getenv("API_TYPE")
api_version = os.getenv("API_VERSION")

client = AzureOpenAI(
    azure_endpoint=endpoint,
    api_key=api_key,
    api_version=api_version
)

# 대화 기록 저장 (이전 대화를 기억하게 해줌)
messages = [
    {"role": "system", "content": "당신은 친절한 AI 어시스턴트입니다."}
]

print("챗봇을 시작합니다. 종료하려면 'quit' 또는 '종료'를 입력하세요.\n")

while True:
    # 사용자 입력 받기
    user_input = input("나: ")

    # 종료 조건
    if user_input.lower() in ["quit", "종료", "exit"]:
        print("챗봇을 종료합니다.")
        break

    # 빈 입력 무시
    if not user_input.strip():
        continue

    # 대화 기록에 사용자 메시지 추가
    messages.append({"role": "user", "content": user_input})

    # API 호출
    result = client.chat.completions.create(
        model="gpt-4.1",
        messages=messages
    )

    # 응답 추출
    reply = result.choices[0].message.content

    # 대화 기록에 AI 응답 추가 (다음 턴에 기억하도록)
    messages.append({"role": "assistant", "content": reply})

    print(f"\nAI: {reply}\n")