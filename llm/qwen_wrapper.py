import dashscope        # 阿里云官方 SDK，封装请求千问接口的 HTTP 细节
from typing import List        # 数据类型，列表

class QwenWrapper:
    def __init__(self):          # 初始化千问接口，设置 API 密钥，Base URL，模型和请求头
        self.api_key = "sk-bcabe4992cb94e8f896126cef8ee8dea"
        self.base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1/"
        self.model = "qwen2.5-72b-instruct"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def chat(self, messages: List, temperature: float = 0.7) -> str:   # 传入消息列表和温度，调用千问接口生成回复
        """
        调用 Qwen 接口生成回复。

        messages: List of dicts, e.g. [{"role": "user", "content": "你是谁？"}]
        消息是列表, 每个元素是一个字典, 字典包含 role(角色) 和 content(内容) 两个键
        """
        try:                                # 调用千问接口生成回复，如果失败则返回错误信息
            resp = dashscope.Generation.call(         # 调用千问接口
                api_key=self.api_key,                 # API 密钥
                model=self.model,                     # 模型
                messages=messages,                    # 消息列表
                result_format="message",              # 结果格式
                temperature=temperature,              # 温度
                top_p = 0.8                           # 上采样
            )
            if (
                    hasattr(resp, "output")           # 如果 rest 有 output 属性
                    and "choices" in resp.output      # 并且 output 的 choices 键存在
                    and resp.output["choices"]        # 并且 choices 键的值不为空
            ):
                return resp.output["choices"][0]["message"]["content"]    # 返回回复内容
            else:
                return "【无有效回复】"                                    # 否则返回“无有效回复”
        except Exception as e:
            return f"【调用异常】{str(e)}"           # 如果调用千问失败，则返回调用异常和错误信息


if __name__ == '__main__':           # 测试千问接口，传入消息列表，打印回复内容
    qwen = QwenWrapper()
    messages = [
        {'role': 'system', 'content': 'You are a helpful assistant.'},
        {'role': 'user', 'content': '你是谁？'}
    ]
    response = qwen.chat(messages)
    print(response)

"""
示例输出:

我是Qwen, 由阿里云研发的超大规模语言模型。我能够生成各种类型的文本, 如文章、故事、诗歌、故事等, 并能根据不同的场景和需求进
行调整和优化。此外, 我还具备代码写作能力, 可以协助解决编程问题。如果你有任何问题或需要帮助, 欢迎随时向我提问！
"""
