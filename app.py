import streamlit as st

st.set_page_config(page_title="漢字部件與易混字辨析器", layout="centered")
st.title("漢字部件與易混字辨析器（自創工具 A）")
st.caption("匿名展示版｜請勿輸入個資")

PAIRS = {
    "未 vs. 末": ("未（wèi）：還沒、未來", "末（mò）：結尾、週末", "橫畫長短不同：未「上短下長」，末「上長下短」。"),
    "喝 vs. 渴": ("喝（hē）：喝水、喝茶", "渴（kě）：口渴、渴望", "部首提示：喝用「口」喝進去，渴用「氵」需要水。"),
    "已 vs. 己 vs. 巳": ("已（yǐ）：已經", "己（jǐ）：自己", "巳（sì）：地支／時間", "看開口：已全封、己半開、巳全開。"),
}

choice = st.selectbox("選擇易混字組", list(PAIRS.keys()))
level = st.select_slider("學習者程度", options=["A1", "A2", "B1", "B2"], value="A2")

info = PAIRS[choice]
st.subheader("對比重點")
for line in info[:-1]:
    st.write(f"- {line}")
st.info(f"記憶口訣：{info[-1]}")

st.subheader("課堂快問快答草稿")
st.code(f"[{level}] 請判斷下列句子應填入哪一字：我＿＿經買好車票了。（答案：已）", language="text")
