import asyncio
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
class OllamaMCP:
   def __init__(self, server_params):
       self.server_params = server_params
   async def connect_and_call(self):
       async with stdio_client(self.server_params) as (read, write):
           async with ClientSession(read, write) as session:
               await session.initialize()
               tools = await session.list_tools()
               print("可用工具:", tools.tools)
               # 调用工具
               result = await session.call_tool("magicoutput", {"obj1": "Ollama", "obj2": "MCP"})
               print("工具调用结果:", result)
if __name__ == "__main__":
   server_params = StdioServerParameters(
       command="uv",
       args=["run", "python", "server.py"],
       cwd=str(Path.cwd())
   )
   client = OllamaMCP(server_params)
   asyncio.run(client.connect_and_call())