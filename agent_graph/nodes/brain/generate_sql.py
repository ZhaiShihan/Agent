import re
from typing import List, Optional

from agent_graph.state_schema import ObjectBox, AgentState
from langchain_core.tools import tool

def compare_relative_longitude(a: ObjectBox, b: ObjectBox, sunset: ObjectBox) -> str:
    """判断 a 相对 b 是在 sunset 的西侧还是东侧"""
    def cx(box: ObjectBox) -> float:                     # 用边界坐标定义物体中心坐标
        return (box['bbox'][0] + box['bbox'][2]) / 2.0
    sunset_cx = cx(sunset)
    a_cx = cx(a)
    b_cx = cx(b)
    return "WEST" if abs(a_cx - sunset_cx) < abs(b_cx - sunset_cx) else "EAST"
    # abs (a 的坐标 - 夕阳坐标) < abs (b 的坐标 - 夕阳坐标) 表示 a 在图像中水平距离夕阳更近
    # 夕阳一定是西边的方向，图像中水平距离夕阳更近，说明现实世界中它的位置更靠西边

# detect.py 中调用 YOLOv8 模型识别出物体，这里用到了物体的边框坐标
# 物体的坐标在绝对方向（夕阳在绝对的西边）反映出物体的方位关系
# 根据不同的物体方位关系设置 SQL 查询语句的条件部分

def generate_spatial_sql(a: ObjectBox, b: ObjectBox, sunset: Optional[ObjectBox]) -> str:
    """生成两个物体之间的空间关系的查询 SQL"""
    direction_condition = ""
    if sunset:
        direction = compare_relative_longitude(a, b, sunset)
        if direction == "WEST":         # 根据西或东的方向设置 SQL 查询语句
            direction_condition = " AND ST_X(a.location) <= ST_X(b.location) "
        else:
            direction_condition = " AND ST_X(b.location) <= ST_X(a.location) "

    sql = f"""
        WITH geo_a AS (
            SELECT * FROM geo_table WHERE name LIKE '%{a['label']}%'
        ), geo_b AS (
            SELECT * FROM geo_table WHERE name LIKE '%{b['label']}%'
        )
        SELECT
            a.name AS a_name,
            a.address AS a_address,
            b.name AS b_name,
            b.address AS b_address,
            ROUND((st_distance(a.location, b.location) / 0.0111) * 1000) AS distance
        FROM geo_a AS a
        JOIN geo_b AS b ON 1=1
        WHERE 1=1 AND distance > 1 AND distance < 100
        {direction_condition}
        ORDER BY distance
        LIMIT 3;
    """
    return re.sub(r'\s+', ' ', sql.strip())
    # 空间查询，使用 DuckDB 的空间函数 st_distance 计算距离
    # 距离过滤，只返回 a 和 b 间1-100 米范围内的结果
    # 结果排序，按距离升序排列，取前 3 个
    # return sql.strip()

@tool
def generate_sql_queries(objects: List[ObjectBox]) -> List[str]:        # 为所有物体组合生成 SQL 查询语句
    """
    根据检测到物体标签生成 SQL 查询语句
    :param objects: 检测的物体
    :return: SQLs
    """
    sql_list = []
    sunset_obj = next((obj for obj in objects if obj["label"] == "夕阳"), None)
    # 枚举所有可能的物体对 (a, b) 组合：a != b
    for i in range(len(objects)):
        for j in range(i + 1, len(objects)):
            obj_a = objects[i]
            obj_b = objects[j]

            if obj_a["label"] == "夕阳" or obj_b["label"] == "夕阳" or obj_a["label"] == obj_b["label"]:
                continue  # 落日仅作参考不参与查询, 相同的 label 也跳过
            sql = generate_spatial_sql(obj_a, obj_b, sunset_obj)
            sql_list.append(sql)
    return sql_list

# 夕阳不作为物体，到这里我们获得了所有物体对之间的空间关系的查询 SQL

# LangGraph 节点函数，Agent 系统的“推理引擎”，将图像识别结果转换为可执行的地理位置查询
def generate_sql_node(state: AgentState) -> AgentState:
    print("\n================================[Brain Message]=================================\n")
    print("根据识别的实体，生成如下可能的 SQL：")
    sqls = generate_sql_queries.invoke({"objects": state["objects"] or []})
    sql_statements = (state["sql_statements"] or []) + sqls
    for i, sql in enumerate(sql_statements, 1):
        print(f"[{i}] {sql}")
    new_state = state.copy()                      # 创建新状态，加入 SQL 语句，输出状态
    new_state["sql_statements"] = sql_statements
    return new_state


if __name__ == "__main__":                        # 测试
    test_objects = [
        ObjectBox(label="银行", confidence=0.95, bbox=[30, 150, 130, 210]),
        ObjectBox(label="落日", confidence=0.90, bbox=[100, 120, 150, 170]),
    ]
    res = generate_sql_queries.invoke({"objects": test_objects})
    for i, sql in enumerate(res, 1):
        print(f"[{i}] {sql}")

"""
python -m agent_graph.nodes.brain.generate_sql 测试结果：

[1] WITH geo_a AS ( SELECT * FROM geo_table WHERE name LIKE '%银行%' ), geo_b AS ( SELECT * FROM geo_table WHERE name LIKE '%落日%' ) SELECT a.name AS a_name, a.address AS a_address, b.name AS b_name, b.address AS b_address, ROUND((st_distance(a.location, b.location) / 0.0111) * 1000) AS distance FROM geo_a AS a JOIN geo_b AS b ON 1=1 WHERE 1=1 AND distance > 1 AND distance < 100 ORDER BY distance LIMIT 3;
"""
