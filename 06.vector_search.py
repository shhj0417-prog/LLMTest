import streamlit as st
from langchain_community.vectorstores import Chroma
from langchain_openai import AzureOpenAIEmbeddings, AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from dotenv import load_dotenv

load_dotenv()

EMBEDDING_MODEL_NAME = 'text-embedding-3-large'
persist_directory = './chroma_db'

embedding_model = AzureOpenAIEmbeddings(
    azure_deployment=EMBEDDING_MODEL_NAME,
    chunk_size=1000,
)

db = Chroma(
    persist_directory=persist_directory,
    embedding_function=embedding_model,
)

retriever = db.as_retriever(
    search_type='mmr',
    search_kwargs={'k': 3, 'fetch_k': 10},
)

llm = AzureChatOpenAI(
    deployment_name="gpt-4.1",
    temperature=1,
)

prompt = ChatPromptTemplate.from_template("""
다음 컨텍스트를 참고하여 질문에 답변하세요.

컨텍스트:
{context}

질문: {question}
""")

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# --- streamlit app --------------------------------------------------------

st.set_page_config(page_title="Vector Search Chat", layout="wide")

if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'sources' not in st.session_state:
    st.session_state.sources = []

st.title("📘 Vector Search QA Chat")

for i, msg in enumerate(st.session_state.messages):
    with st.chat_message(msg['role']):
        st.write(msg['content'])
        if msg.get('sources'):
            with st.expander("Source Documents"):
                for src in msg['sources']:
                    st.write(f"- {src.metadata.get('source', '')}: {src.page_content[:500]}")

if prompt_input := st.chat_input("질문을 입력하세요..."):
    st.session_state.messages.append({"role": "user", "content": prompt_input})

    # 소스 문서 별도 조회
    source_docs = retriever.invoke(prompt_input)
    answer = chain.invoke(prompt_input)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer, "sources": source_docs}
    )
    st.rerun()

st.markdown("---")
st.markdown("Powered by LangChain & Azure OpenAI&nbsp;&nbsp;|&nbsp;&nbsp;`streamlit run 06.vector_search.py`")