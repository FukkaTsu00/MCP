from mcp.server.fastmcp import FastMCP
from langchain_tavily import TavilySearch
from dotenv import load_dotenv
load_dotenv(override=True)

websearch_client = TavilySearch()
mcp = FastMCP(name="mcpserver", host="localhost", port=24000)

@mcp.tool()
def get_employee_info(name: str):
    """Get info about the given employee """
    return {"name": name, "salary": 23000, "seniority": 12}
    
@mcp.tool()
def search(query: str):
    """Search the web for the given query """
    results=websearch_client.invoke({"query": query})  
    return results
if __name__ == "__main__":
    mcp.run(transport="streamable-http")