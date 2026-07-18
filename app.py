'''
@ 创建人员：小徐
@ 创建时间：2026/7/6
'''
import streamlit as st
from db.crud import verify_user, get_user_session, register_user,fetch_history_messages
from dotenv import load_dotenv
load_dotenv()
from agent.tools.react_agent import ReactAgent


# 标题
st.title("智扫通机器人智能客服")
st.divider()
# --- 1. 这里插入登录拦截逻辑 ---
# 1. 初始化登录状态
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:
    # 使用 Tab 替换 Sidebar，UI 更清爽
    tab1, tab2 = st.tabs(["登录", "注册"])

    with tab1:
        username = st.text_input("用户名", key="login_user")
        password = st.text_input("密码", type="password", key="login_pass")
        if st.button("登录", key="login_btn"):
            user = verify_user(username, password)
            if user:
                st.session_state["logged_in"] = True
                st.session_state["user_id"] = user.id
                current_session_id = get_user_session(user.id)
                st.session_state["session_id"] = current_session_id
                st.session_state["message"] = fetch_history_messages(current_session_id)
                st.success("登录成功！")
                st.rerun()
            else:
                st.error("用户名或密码错误")

    with tab2:
        reg_username = st.text_input("用户名", key="reg_user")
        reg_password = st.text_input("密码", type="password", key="reg_pass")
        if st.button("注册", key="reg_btn"):
            # 修正了嵌套逻辑
            if not reg_username or not reg_password:
                st.warning("用户名和密码不能为空！")
            elif len(reg_username) < 3:
                st.warning("用户名长度至少为 3 位！")
            elif len(reg_password) < 6:
                st.warning("密码长度至少为 6 位！")
            else:
                register_user(reg_username, reg_password)
                st.success("注册成功，请登录！")

    st.stop()


if "agent" not in st.session_state:
    # 从 st.session_state 中取出在登录时存入的 session_id
    current_sid = st.session_state.get("session_id")
    st.session_state["agent"] = ReactAgent(session_id=current_sid)

if "message" not in st.session_state:
    st.session_state["message"] = []    # 这个列表用来存储当前会话的所有聊天记录

for message in st.session_state["message"]:
    st.chat_message(message["role"]).write(message["content"])

# 用户输入提示词
prompt = st.chat_input()

if prompt:
    st.chat_message("user").write(prompt) # 创建一个用户角色的消息气泡，在气泡中显示用户输入的内容
    st.session_state["message"].append({"role": "user", "content": prompt})

    with st.spinner("智能客服思考中..."):
        res_stream = st.session_state["agent"].execute_stream(prompt)

        response_messages = []
        def capture(generator, cache_list):
            for chunk in generator:
                cache_list.append(chunk)
                yield chunk

        # 显示并捕获结果
        full_response = st.chat_message("assistant").write_stream(capture(res_stream, response_messages))

        st.chat_message("assistant").write_stream(capture(res_stream, response_messages))
        st.session_state["message"].append({"role": "assistant", "content": response_messages[-1]})
        st.rerun()