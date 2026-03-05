import streamlit as st
import sqlite3
import pandas as pd
from openai import OpenAI

# OpenRouter client
client = OpenAI(
    api_key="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",
    base_url="https://openrouter.ai/api/v1"
)

# SQLite database connection
conn = sqlite3.connect("database.db")

st.title("Text to SQL Chatbot")

question = st.text_input("Ask a question about the sales database")

if st.button("Generate SQL & Run"):

    prompt = f"""
You are an expert SQL developer.

Database table: sales
Columns: id, customer, product, amount

Convert the following natural language question into SQL.

Question: {question}

Return ONLY the SQL query.
Do not include markdown, ``` or the word sql.
"""

    try:

        # LLM call
        response = client.chat.completions.create(
            model="meta-llama/llama-3-8b-instruct",
            messages=[{"role": "user", "content": prompt}]
        )

        sql_query = response.choices[0].message.content

        # Clean SQL
        sql_query = sql_query.replace("```sql", "")
        sql_query = sql_query.replace("```", "")
        sql_query = sql_query.strip()

        if sql_query.lower().startswith("sql"):
            sql_query = sql_query[3:].strip()

        st.subheader("Generated SQL")
        st.code(sql_query)

        # Execute SQL
        df = pd.read_sql_query(sql_query, conn)

        st.subheader("Query Result")
        st.dataframe(df)

    except Exception as e:
        st.error(f"Execution failed: {e}")