from pathlib import Path
from typing import List
from PIL import Image
from langchain_core.tools import tool
from ultralytics import YOLO

from agent_graph.state_schema import AgentState, ObjectBox
from common.config_loader import load_config

# 缓存模型（加载一次，避免重复加载）
_yolo_model = None

def get_yolo_model() -> YOLO:                     # 调用 YOLO 模型 
    global _yolo_model
    if _yolo_model is None:                       # 如果目前缓存中 YOLO 模型是空，则获取模型配置
        config = load_config()
        project_root = Path(__file__).resolve().parents[3]
        model_path = (project_root / config['yolo']['model_path']).resolve()
        if not model_path.exists():
            raise FileNotFoundError(f"未找到 YOLO 模型文件：{model_path}")
        _yolo_model = YOLO(str(model_path))
    return _yolo_model                            # 从模型路径中获取模型


@tool
def detect_objects(image_path: str) -> List[ObjectBox]:
    """
    使用YOLOv8模型检测图像中的物体，返回每个物体的标签、置信度和边界框。
    """
    model = get_yolo_model()
    # 加载图片
    image = Image.open(image_path)
    # 执行检测
    results = model(image)                            # 图像检测结果
    boxes = results[0].boxes                          # 边界框
    cls_names = results[0].names                      # 类别名称
    seen_labels = set()                               # 已经识别出的物体类别名称
    detected_objects = []                             # 检测出的所有物体的具体信息列表
    for i in range(len(boxes)):                       # 循环处理图像中每个 objects 的检测框
        box = boxes[i]                                # 提取检测框坐标
        x1, y1, x2, y2 = box.xyxy[0].tolist()
        confidence = box.conf[0].item()               # 提取置信度
        class_id = int(box.cls[0].item())             # 提取类别 ID
        label = cls_names[class_id]                   # 提取类别名称
        if label in seen_labels:                      # 如果类别标签是已经存在的则跳过
            continue
        seen_labels.add(label)                        # 如果类别表情不存在则加入 seen_labels 这样一个 set() 中
        detected_objects.append({
            "label": label,                           # 标签名
            "confidence": confidence,                 # 置信度
            "bbox": [x1, y1, x2, y2]                  # 边界框坐标
        })
    return detected_objects                           # 返回检测出的所有物体的具体信息列表

# LangGraph 节点函数
def detect_node(state: AgentState) -> AgentState:    
    if not state.get("image_path"):                           # 判断图像路径是否正确
        raise ValueError("image_path 未提供，无法执行检测")
    print("\n=============================[Perception Message]===============================\n")
    print(f"正在识别图像:{state.get('image_path')}")
    objects = detect_objects.invoke(state["image_path"])      # 识别物体
    print("检查到如下物体：")
    for i, obj in enumerate(objects, 1):
        print(f"[{i}] 类别: {obj.get('label')} | 置信度: {obj.get('confidence'):.2f} | 位置: {obj.get('bbox')}")
    new_state = state.copy()
    new_state["objects"] = objects                            # 设置一个新状态，新状态下有检测到物体
    return new_state                                          # 返回 Agent 新状态

if __name__ == '__main__':
    # path = "D:\\User\\zhangruipeng\\PycharmProjects\\PBAgent\\data\\test1.jpg"
    path = "D:\\Agent\\data\\test1.jpg"
    res = detect_objects.invoke(path)
    print("检测到的物体列表:")
    for i, obj in enumerate(res, 1):
        print(f"[{i}] 类别: {obj.get('label')} | 置信度: {obj.get('confidence'):.2f} | 位置: {obj.get('bbox')}")

"""
python -m agent_graph.nodes.perception.detect 测试结果：

0: 256x640 1 , 2 s, 1 , 2 s, 1 , 1 , 1 , 1 , 64.4ms
Speed: 5.5ms preprocess, 64.4ms inference, 6.6ms postprocess per image at shape (1, 3, 256, 640)
检测到的物体列表:
[1] 类别: 夕阳 | 置信度: 0.98 | 位置: [845.9051513671875, 223.75245666503906, 1099.426513671875, 346.48748779296875]
[2] 类别: 银行 | 置信度: 0.94 | 位置: [0.01639573648571968, 189.40289306640625, 179.63902282714844, 324.76458740234375]
[3] 类别: 电动车 | 置信度: 0.91 | 位置: [339.0027160644531, 415.1273498535156, 383.39410400390625, 478.16033935546875]
[4] 类别: 好客连锁 | 置信度: 0.89 | 位置: [608.7208251953125, 309.1570129394531, 691.7818603515625, 357.8353576660156]
[5] 类别: 人 | 置信度: 0.85 | 位置: [1185.3082275390625, 409.82781982421875, 1231.9344482421875, 495.4731750488281]
[6] 类别: 集团 | 置信度: 0.79 | 位置: [1232.460693359375, 305.431884765625, 1267.9962158203125, 341.11114501953125]        
[7] 类别: 假日酒店 | 置信度: 0.77 | 位置: [1398.0443115234375, 229.0454559326172, 1540.938720703125, 295.52532958984375]   
[8] 类别: 小汽车 | 置信度: 0.75 | 位置: [996.8342895507812, 398.3818359375, 1102.094482421875, 491.8935546875]
"""