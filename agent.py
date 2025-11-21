
import os
from google.adk.agents.llm_agent import Agent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters



TARGET_FOLDER_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "/Users/puthiaraj/CodeWorkPlace/async")

root_agent = Agent(
    model='gemini-2.5-flash',
    name='filesystem_assistant_agent',
    description='A helpful assistant for to manage user files.',
    #instruction='Answer user questions to the best of your knowledge',
    tools=[
        MCPToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="npx",
                    args=[
                        "-y", # Automatically install packages
                        "@modelcontextprotocol/server-filesystem",
                        os.path.abspath(TARGET_FOLDER_PATH),
                    ],
                ),
            ),
        )
    ],
)
