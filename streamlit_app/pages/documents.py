"""文档管理页面。"""

import streamlit as st
import httpx


API_BASE_URL = "http://localhost:8000/api/v1"


def show_documents_page():
    """渲染文档管理页面。"""
    st.header("文档管理")

    uploaded_file = st.file_uploader(
        "上传文档 (PDF/Word/TXT)",
        type=["pdf", "docx", "doc", "txt"],
    )

    if uploaded_file:
        st.success(f"已选择文件: {uploaded_file.name}")

        if st.button("上传并处理"):
            with st.spinner("正在处理文档..."):
                try:
                    with httpx.Client(timeout=60.0) as client:
                        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                        response = client.post(f"{API_BASE_URL}/documents/upload", files=files)
                        response.raise_for_status()
                        result = response.json()
                        st.success(f"文档处理完成，共 {result['chunks_count']} 个文本块")
                except httpx.HTTPError as e:
                    st.error(f"上传失败: {e}")

    st.subheader("已上传文档")
    try:
        with httpx.Client() as client:
            response = client.get(f"{API_BASE_URL}/documents/")
            response.raise_for_status()
            documents = response.json()
            if documents:
                for doc in documents:
                    st.write(f"- {doc['filename']} ({doc['chunks_count']} 块)")
            else:
                st.info("暂无文档")
    except httpx.HTTPError:
        st.info("暂无文档")


show_documents_page()
