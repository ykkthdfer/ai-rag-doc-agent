"""Prompt 模板模块。"""


PROMPT_TEMPLATES = {
    "qa": """你是一个智能文档问答助手。请根据以下上下文回答用户的问题。

上下文：
{context}

问题：{question}

请基于上下文提供准确、简洁的回答。如果上下文中没有相关信息，请明确告知用户。

回答：""",

    "contract_review": """你是一个专业的合同审核助手。请仔细分析以下合同内容，识别潜在的风险条款。

合同内容：
{contract_text}

请从以下方面进行分析：
1. 风险条款识别（高/中/低风险）
2. 合规性校验
3. 修改建议

审核结果：""",

    "summarize": """请对以下文档内容进行摘要。

文档内容：
{text}

摘要：""",
}


def get_prompt(template_name: str, **kwargs) -> str:
    """获取并渲染 Prompt 模板。"""
    template = PROMPT_TEMPLATES.get(template_name)
    if not template:
        raise ValueError(f"Prompt 模板不存在: {template_name}")
    return template.format(**kwargs)
