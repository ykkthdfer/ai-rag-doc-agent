"""问答页面。"""

import streamlit as st
import httpx


API_BASE_URL = "http://localhost:8000/api/v1"


def show_chat_page():
    """渲染智能问答页面。"""
    st.header("智能问答")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("请输入您的问题"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("思考中..."):
                try:
                    with httpx.Client(timeout=60.0) as client:
                        response = client.post(
                            f"{API_BASE_URL}/chat/",
                            json={"question": prompt},
                        )
                        response.raise_for_status()
                        result = response.json()
                        answer = result["answer"]
                        sources = result.get("sources", [])
                        if sources:
                            answer += "\n\n**来源:**\n" + "\n".join(f"- {s}" for s in sources)
                except httpx.HTTPError as e:
                    answer = f"请求失败: {e}"
            st.markdown(answer)
        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )


show_chat_page()
