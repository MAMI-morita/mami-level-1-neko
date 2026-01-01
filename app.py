import streamlit as st

st.title("🐱 ネコちゃんおしゃべりアプリ")

st.write("ボタンをおしてね！")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("ニャー 🐱"):
        st.success("ニャー！ごはんちょうだい！")
        st.balloons()

with col2:
    if st.button("ゴロゴロ 😸"):
        st.info("ゴロゴロ〜 なでてにゃ〜")

with col3:
    if st.button("シャー 😾"):
        st.warning("シャー！おこったにゃ！")

neko_name = st.text_input("ネコちゃんの名前は？", "たま")
st.write(f"🐱 {neko_name}ちゃん、かわいいね！")
