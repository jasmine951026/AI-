import streamlit as st

st.set_page_config(page_title="跨文化禮儀討論卡", layout="centered")
st.title("跨文化禮儀討論卡（自創工具 C）")
st.caption("匿名展示版｜降低文化誤解、帶動課堂口語互動")

CARDS = [
    {
        "topic": "送禮與收禮時機",
        "situation": "受邀到華人朋友家作客，對方當面收到禮物卻沒有立刻拆開，心裡有點不安。",
        "prompt": "在你的母語文化中，當面拆禮物代表什麼？遇到不同習慣時，你會怎麼回應？",
        "vocab": ["客氣", "當面", "誤會", "尊重"],
    },
    {
        "topic": "聚餐付帳與 AA 制",
        "situation": "飯局結束時，有人搶著付帳，也有人堅持算清楚各自吃多少。",
        "prompt": "你们國家常見的聚餐分帳方式是什麼？如果要先講好避免尷尬，可以用哪句話？",
        "vocab": ["請客", "算清楚", "不好意思", "下次換我"],
    },
    {
        "topic": "拒絕邀約的委婉表達",
        "situation": "同事約下班聚餐，你其實很累不想去，但不想讓對方覺得被冷落。",
        "prompt": "直接說「不去」在課堂角色扮演中可能太生硬，你會怎麼改寫成自然又禮貌的說法？",
        "vocab": ["改天", "抽空", "不好意思", "先預告"],
    },
]

level = st.select_slider("學習者程度", ["A2", "B1", "B2", "C1"], value="B1")
idx = st.selectbox("選擇討論卡", range(len(CARDS)), format_func=lambda i: f"卡片 {i+1}：{CARDS[i]['topic']}")
card = CARDS[idx]

st.markdown(f"### 情境卡（{level}）")
st.warning(card["situation"])

st.markdown("### 課堂討論引導")
st.write(card["prompt"])

st.markdown("### 建議搭配詞彙")
st.write("、".join(f"`{w}`" for w in card["vocab"]))

st.text_area("老師／小組筆記區（僅供課堂投影）", placeholder="記下各組分享的異同點或句型修正...")
