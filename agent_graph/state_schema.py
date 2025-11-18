from typing import List, Optional, Dict, Any

from typing_extensions import TypedDict


class ObjectBox(TypedDict):                         # 单个物体，包括类别、置信度和边界框
    label: str
    confidence: float
    bbox: List[float]  # x1, y1, x2, y2


class AgentState(TypedDict):
    """Agent 在图中流动的状态结构"""
    user_text: Optional[str]                        # 用户输入，整个流程中保持不变
    image_path: Optional[str]                       # 图像存储路径，整个流程中保持不变

    intent: Optional[str]                           # 意图 chat or reasoning，classify_intent 节点生成

    objects: Optional[List[ObjectBox]]              # 感知阶段感知到的实体 ObjectBox，detect 节点生成

    sql_statements: Optional[List[str]]             # 所有生成的 SQL，generate_sql 节点生成
    current_sql: Optional[str]                      # 当前处理的 SQL，sql_router 节点生成
    current_index: Optional[int]                    # 当前处理的 SQL index，sql_router 节点生成
    executed_sqls: Optional[List[str]]              # 已经执行过的 SQL，execute_sql 节点生成

    query_results: Optional[List[str]]              # 全部查询结果，execute_sql 节点生成
    filter_results: Optional[List[Dict[str, Any]]]  # 过滤掉空结果，filter_result 节点生成
    summary: Optional[str]                          # 大模型总结，generate_answer 节点生成

    chat_response: Optional[str]                    # 聊天结果，llm_chat 节点生成


def get_init_agent_state(user_text: str, image_path: str) -> AgentState:    # 传入用户输入和图像路径
    state: AgentState = {                      # 创建初始 AgentState 对象 state，所有字段初始化为空列表或空字符串
        "user_text": user_text,                # 用户输入
        "image_path": image_path,              # 图像存储路径

        "intent": "",

        "objects": [],

        "sql_statements": [],
        "current_sql": "",
        "current_index": -1,
        "executed_sqls": [],

        "query_results": [],
        "filter_results": [],
        "summary": "",

        "chat_response": "",
    }
    return state
