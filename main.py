import streamlit as st
from generate_tands import generate_Script_Title

st.header("小红书标题文案生成器")
with st.sidebar:
    api_key = st.text_input("请输入你的DeepSeekapi秘钥",type='password')
    st.markdown('["获取DeepSeekAPI秘钥"]("https://platform.deepseek.com")')
subject = st.text_input("请你输入一个主题")
submit = st.button("生成")
if submit and not api_key:
    st.info("请输入您的DeepSeek秘钥")
    st.stop()
if submit and not subject:
    st.info("请输入你想要生成的小红书主题")
    st.stop()

if submit:
   with st.spinner("AI正在思考中，请稍等..."):
     final_result = generate_Script_Title(api_key=api_key,subject=subject)
   st.divider()
   left,right =  st.columns(2)
   with left:
       for i in range(0,5,1):
           st.markdown("##### 标题"+ str(i+1))
           st.write(final_result.title[i])
   with right:
       st.markdown("##### 文案内容：")
       st.write(final_result.script)