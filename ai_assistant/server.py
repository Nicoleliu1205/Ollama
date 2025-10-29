from fastmcp import FastMCP
# 创建 MCP 服务
mcp = FastMCP("TestServer")
@mcp.tool()
def magicoutput(obj1: str, obj2: str) -> str:
   """返回魔法输出"""
   return f"输入参数：obj1={obj1}, obj2={obj2}, 魔法输出：Hello MCP!"
if __name__ == "__main__":
   mcp.run()