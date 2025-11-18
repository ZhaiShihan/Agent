import os
from typing import List

import requests


class DeepSeekWrapper:
    def __init__(self):
        """
        DeepSeek 推理接口封装，保持与 QwenWrapper 相同的外部调用方式（chat(messages, temperature)）。
        建议通过环境变量 DEEPSEEK_API_KEY 配置鉴权信息。
        """
        # ⚠️ 临时写入密钥，方便本地快速测试。上线或提交代码前请改回环境变量读取。
        self.api_key = os.getenv("DEEPSEEK_API_KEY", "") or "sk-d942e96902514cc88890d51e1504ec34"
        self.base_url = "https://api.deepseek.com/v1/chat/completions"
        self.model = "deepseek-chat"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def chat(self, messages: List, temperature: float = 0.7) -> str:
        """
        调用 DeepSeek Chat Completion 接口并返回第一条候选回复。
        """
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature
        }
        try:
            resp = requests.post(
                self.base_url,
                headers=self.headers,
                json=payload,
                timeout=60
            )
            resp.raise_for_status()
            data = resp.json()
            choices = data.get("choices", [])
            if choices:
                return choices[0]["message"]["content"]
            return "【无有效回复】"
        except Exception as e:
            return f"【调用异常】{str(e)}"


if __name__ == '__main__':
    ds = DeepSeekWrapper()
    messages = [
        {'role': 'system', 'content': 'You are a helpful assistant.'},
        {'role': 'user', 'content': '你是谁？'}
    ]
    response = ds.chat(messages)
    print(response)
