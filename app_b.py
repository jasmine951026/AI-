import streamlit as st

st.set_page_config(page_title="華語聽力情境腳本生成器", layout="centered")
st.title("華語聽力情境腳本生成器（自創工具 B）")
st.caption("匿名展示版｜依程度產出自然對話、聽寫填空與干擾選項")

SCENARIOS = {
    "高鐵改票與座位確認": {
        "A": "老師，請問這班高鐵還有靠窗的位子嗎？我想把八點的票改成九點半。",
        "B": "九點半那班還有空位，不過因為你今天已經改過一次了，要收一點手續費。",
        "key_phrase": "改過一次／手續費",
        "distractors": ["A. 班次取消了", "B. 只能改明天", "C. 需付手續費", "D. 免費升等"],
        "ans": "C",
    },
    "租屋看房與押金詢問": {
        "A": "這間套房每個月多少錢？水電費是怎麼算的？",
        "B": "租金一萬二，電費一度五塊，押金要兩個月，不過不能養寵物。",
        "key_phrase": "一度五塊／押金兩個月",
        "distractors": ["A. 包水電", "B. 押金一個月", "C. 電費一度五元", "D. 可養貓狗"],
        "ans": "C",
    },
    "餐廳點餐與忌口溝通": {
        "A": "不好意思，我朋友不吃辣，也不敢吃香菜，這道菜可以調整嗎？",
        "B": "沒問題，我幫你們做不辣、不加香菜，另外湯底可以換成清湯。",
        "key_phrase": "不辣／不加香菜",
        "distractors": ["A. 無法客製", "B. 改為清湯與無香菜", "C. 只能外帶", "D. 多收服務費"],
        "ans": "B",
    },
}

level = st.selectbox("選擇程度", ["A1", "A2", "B1", "B2"], index=2)
scene = st.selectbox("選擇情境", list(SCENARIOS.keys()))
speed = st.radio("建議朗讀節奏", ["慢速（教學示範）", "自然語速（實戰聽力）"], horizontal=True)

data = SCENARIOS[scene]

st.subheader("1. 聽力對話腳本")
st.write(f"**講者 A：** {data['A']}")
st.write(f"**講者 B：** {data['B']}")
st.info(f"備課提示：{speed}｜建議先播放 2 次，再讓學生抓重點詞「{data['key_phrase']}」。")

st.subheader("2. 聽寫填空練習")
cloze = data["B"].replace("五塊", "＿＿").replace("兩個月", "＿＿").replace("手續費", "＿＿").replace("清湯", "＿＿")
st.code(f"[{level}] 聽完後補齊：{cloze}", language="text")

st.subheader("3. 選擇題與干擾項")
for opt in data["distractors"]:
    st.write(opt)
with st.expander("查看解答與解析"):
    st.write(f"正確答案：**{data['ans']}**（對應對話中的關鍵資訊：{data['key_phrase']}）")
