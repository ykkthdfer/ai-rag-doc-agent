"""文档管理路由。"""

import uuid
from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel

from preprocessing.parser import DocumentParser
from preprocessing.vectorizer import VectorStore

router = APIRouter(prefix="/documents", tags=["documents"])


class DocumentResponse(BaseModel):
    """文档响应模型。"""
    id: str
    filename: str
    status: str
    chunks_count: int


_documents_store: list[DocumentResponse] = []


@router.post("/upload", response_model=DocumentResponse)
async def upload_document(file: UploadFile = File(...)):
    """上传并处理文档。"""
    parser = DocumentParser()
    vector_store = VectorStore()

    text = await parser.parse_upload(file)
    chunks = parser.chunk(text)
    vector_store.add_chunks(chunks)

    doc_id = str(uuid.uuid4())[:8]
    response = DocumentResponse(
        id=doc_id,
        filename=file.filename or "unknown",
        status="processed",
        chunks_count=len(chunks),
    )
    _documents_store.append(response)
    return response


@router.get("/", response_model=list[DocumentResponse])
async def list_documents():
    """获取文档列表。"""
    return _documents_store


@router.delete("/{document_id}")
async def delete_document(document_id: str):
    """删除指定文档。"""
    global _documents_store
    _documents_store = [doc for doc in _documents_store if doc.id != document_id]
    return {"status": "deleted", "id": document_id}
