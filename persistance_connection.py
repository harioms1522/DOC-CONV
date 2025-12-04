import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver


# We create a connection to a local file named 'checkpoints.sqlite'
conn = sqlite3.connect("checkpoints.sqlite", check_same_thread=False)

# We wrap that connection in the LangGraph saver
memory = SqliteSaver(conn)