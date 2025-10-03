from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3

# Vytvoř SQLite checkpointer pro ukládání historie
conn = sqlite3.connect("conversation_history.db", check_same_thread=False)
memory = SqliteSaver(conn)
