from agent_graph.state_schema import AgentState


def sql_router_node(state: AgentState) -> AgentState:
    executed = set(state.get("executed_sqls") or [])               # 已经执行 SQL
    sql_list = state.get("sql_statements") or []                   # 总 SQL 语句
    remaining = [sql for sql in sql_list if sql not in executed]   # 总 SQL 中减去已经执行的就是剩余的 SQL 语句

    if not remaining:                                              # 无剩余在直接结束
        return state

    current_sql = remaining[0]                                     # 获取当前正在执行的 SQL 语句
    # executed_sqls = list(executed | {current_sql})

    new_state = state.copy()       # 设置新状态，新状态下记录当前执行的 SQL 语句内容以及索引值，返回新状态
    new_state["current_sql"] = current_sql
    new_state["current_index"] = len(executed) + 1
    # new_state["executed_sqls"] = executed_sqls
    return new_state


def route_sql_condition(state: AgentState):
    remaining = set(state.get("sql_statements") or []) - set(state.get("executed_sqls") or [])
    # print("continue" if remaining else "done")
    return "continue" if remaining else "done"