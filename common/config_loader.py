import yaml
from pathlib import Path

_config_cache = None        # 缓存配置文件

def load_config():          # 加载项目根目录下的 config.yaml，并在内存里缓存一份供全局复用，避免重复读取文件
    global _config_cache
    if _config_cache is None:     # 如果缓存是空，则加载配置文件
        # 项目根目录
        project_root = Path(__file__).resolve().parents[1]
        config_path = project_root / 'config.yaml'
        if not config_path.exists():    # 如果配置文件不存在，则抛出异常
            raise FileNotFoundError(f"配置文件未找到： {config_path}")
        with open(config_path, 'r', encoding="utf-8") as f:    # 如果存在，则打开配置文件，并加载到缓存中
            _config_cache = yaml.safe_load(f)
    return _config_cache


if __name__ == '__main__':    # 测试
    print(load_config())      # 打印配置文件

"""
示例输出：

{'yolo': {'model_path': 'models/yolo/yolov8_best.pt'}, 'duckdb': {'path': 'duckdb/demo.db'}}
"""
