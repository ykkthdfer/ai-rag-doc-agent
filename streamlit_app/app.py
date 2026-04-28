"""Streamlit 主应用入口。"""

import streamlit as st
from pages.documents import show_documents_page
from pages.chat import show_chat_page


def main():
    """启动 Streamlit 应用。"""
    st.set_page_config(
        page_title="RAG Agent 助手",
        page_icon="📄",
        layout="wide",
    )

    st.title("RAG Agent 智能文档助手")

    page = st.sidebar.selectbox(
        "选择功能",
        ["文档管理", "智能问答"],
    )

    if page == "文档管理":
        show_documents_page()
    elif page == "智能问答":
        show_chat_page()


if __name__ == "__main__":
    main()
