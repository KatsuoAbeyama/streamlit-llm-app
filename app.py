from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
import streamlit as st

# .envファイルから環境変数の読み込み
load_dotenv()

# LLMにより問合せ関数
def inquiry_specialist(sysmsg, input_message):
    llm = ChatOpenAI( model_name = "gpt-4o-mini", temperature = 0 )
    
    messages = [
      SystemMessage(content=sysmsg),
      HumanMessage(content=input_message)
    ]
    
    return llm(messages)


st.title("Lesson21 提出課題")

st.write("##### お尋ね ")
st.write("質問内容を入力し、「実行」ボタンを押すことアドバイスをもらえます。")

selected_item = st.radio(
    "専門家を選択してください。",
    ["健康の専門家", "掃除の専門家"]
)

input_message = st.text_input(label = "専門家に聞きたいことを記載してください。。")

if selected_item == "健康の専門家":
    sysmsg = "あなたは健康に関するアドバイザーです。安全なアドバイスを提供してださい。"
else:
    sysmsg = "あなたは掃除に関するアドバイザーです。"

st.divider()

if st.button("実行"):
    st.divider()
    result = inquiry_specialist(sysmsg, input_message)

    st.write(result.content)
