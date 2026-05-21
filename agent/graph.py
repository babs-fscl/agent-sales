from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import create_react_agent
from .llm import get_llm
from .tools import get_sql_toolkit
import json
import re


def run_agent(query: str, connection_string: str) -> dict:
    """
    Runs the agent against the specific connection string.
    Returns a dict with 'answer' and optionally 'chart_config' or 'sql_query'.
    """
    try:
        toolkit = get_sql_toolkit(connection_string)
        tools = toolkit.get_tools()
        llm = get_llm()

        # Create a prebuilt ReAct agent from langgraph
        # We instruct it to act as a SQL data analyst
        system_message = (
            "You are an expert SQL Data Analyst. Your job is to answer user queries by querying their database. "
            "First, ALWAYS inspect the database schema to understand the tables and columns. "
            "Then write and execute a correct SQL query. "
            "Finally, provide a clear answer based on the data. "
            "If the data is suitable for a chart (like a bar, line, or pie chart), output a JSON block inside markdown "
            "with the exact Apache ECharts configuration option object. Format it exactly like this:\n"
            "```json\n"
            "{\n"
            "  \"title\": {\"text\": \"Chart Title\"},\n"
            "  \"tooltip\": {},\n"
            "  \"xAxis\": {\"type\": \"category\", \"data\": [\"A\", \"B\"]},\n"
            "  \"yAxis\": {\"type\": \"value\"},\n"
            "  \"series\": [{\"type\": \"bar\", \"data\": [10, 20]}]\n"
            "}\n"
            "```\n"
            "If not suitable for a chart, just answer in plain text."
        )

        from langchain_core.messages import SystemMessage

        agent_executor = create_react_agent(llm, tools)

        inputs = {"messages": [
            SystemMessage(content=system_message),
            HumanMessage(content=query)
        ]}

        result_state = agent_executor.invoke(inputs)

        # Extract the final answer
        final_message = result_state["messages"][-1].content

        # Try to parse out ECharts JSON config if it exists
        chart_config = None

        # Look for JSON block
        json_match = re.search(r'```json\s*(.*?)\s*```', final_message, re.DOTALL)
        if json_match:
            try:
                chart_config = json.loads(json_match.group(1))
                # Remove the json block from the final answer text
                final_message = final_message.replace(json_match.group(0), "").strip()
            except Exception:
                pass

        return {
            "answer": final_message,
            "chart_config": chart_config
        }
    except Exception as e:
        return {"error": str(e)}
