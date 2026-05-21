from langchain_community.utilities.sql_database import SQLDatabase
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from .llm import get_llm


def get_sql_toolkit(connection_string: str):
    """
    Initializes a SQL toolkit connected to the user's database.
    """
    db = SQLDatabase.from_uri(connection_string)
    llm = get_llm()
    toolkit = SQLDatabaseToolkit(db=db, llm=llm)
    return toolkit
