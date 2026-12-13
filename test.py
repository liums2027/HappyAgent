from agent import HappyAgent
from tools import list_files, read_file

agent = HappyAgent(r"G:\AIWorkSpace\HappyCoding", True)
agent.add_tools([list_files, read_file])
TASK = """
请完成以下文件读取任务：

**目标文件：**

`G:/AIWorkSpace/HappyCoding/test.txt`

**执行要求：**

1. 使用你已有的文件读取工具读取该文件。
2. 工具调用参数必须符合工具定义。
3. 如果读取成功，向我返回文件的实际内容。
4. 如果读取失败，必须根据工具实际返回的错误信息判断原因。
5. 如果工具执行失败，仔细分析错误信息，判断是否可以通过调整参数或其他合理方式恢复。
6. 不允许伪造工具调用结果，不允许编造文件内容。
7. 如果无法完成任务，如实说明原因。

**特别注意：**

不要仅仅告诉我你打算怎么做，必须实际调用工具并执行任务。

现在开始。
"""
result = agent.run(TASK)
print(f"最终返回：{result}")
