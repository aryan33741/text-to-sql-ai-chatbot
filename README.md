# Text to SQL Chatbot

A simple AI-powered chatbot that converts natural language questions into SQL queries and executes them on a SQLite database.

This project demonstrates how Large Language Models (LLMs) can be used to interact with databases using plain English.

---

## Features

- Convert natural language questions into SQL queries
- Uses LLaMA-3 model via OpenRouter API
- Executes generated SQL on a SQLite database
- Displays query results in a Streamlit web interface
- Basic error handling for SQL execution

---

## Tech Stack

- Python
- Streamlit
- SQLite
- OpenRouter API
- LLaMA-3 LLM
- Pandas

---

## Project Structure
text-to-sql-chatbot
│
├── app.py
├── create_db.py
├── database.db
├── requirements.txt
└── README.md

## How to Run

1. Install dependencies


pip install -r requirements.txt


2. Add your OpenRouter API key in `app.py`


api_key="YOUR_OPENROUTER_API_KEY"


3. Create the database


python create_db.py


4. Run the Streamlit app


streamlit run app.py


---

## Example Questions

You can ask questions like:


show all sales
total sales amount
sales by each customer
which customer spent the most
