from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

import streamlit as st

load_dotenv()

st.title("課題")

st.write("##### お尋ね ")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことアドバイスをもらえます。")

selected_item = st.radio(
    "専門家をを選択してください。",
    ["健康の専門家", "掃除の専門家"]
)

input_message = st.text_input(label = "専門家に聞きたいことを記載してください。。")

if selected_item == "文字数カウント":
    sysmsg = "あなたは健康に関するアドバイザーです。安全なアドバイスを提供してださい。"
else:
    sysmsg = "あなたは掃除に関するアドバイザーです。"

st.divider()

if st.button("実行"):
    st.divider()

    llm = ChatOpenAI( model_name = "gpt-4o-mini", temperature = 0 )
    
    messages = [
      SystemMessage(content=sysmsg),
      HumanMessage(content=input_message)
    ]
    
    result = llm(messages)

    st.write(result.content)
