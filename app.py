import streamlit as st
import pandas as pd
from groq import Groq
from dotenv import load_dotenv
import os

# Load the API key from .env file
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# App title and description
st.title("🤖 AI CSV Data Analyst")
st.write("Upload any CSV file and ask questions about your data in plain English!")

# File uploader
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    # Read the CSV file
    df = pd.read_csv(uploaded_file)

    # Show the data on screen
    st.subheader("📊 Your Data")
    st.dataframe(df)

    # Show basic stats
    st.subheader("📈 Quick Stats")
    st.write(f"Total Rows: {df.shape[0]}")
    st.write(f"Total Columns: {df.shape[1]}")
    st.write(df.describe())

    # Question input
    st.subheader("💬 Ask AI About Your Data")
    user_question = st.text_input("Ask any question about your data:")

    if user_question:
        # Build the prompt
        data_summary = df.head(5).to_string()
        columns = df.columns.tolist()

        prompt = f"""
        You are a data analyst. Answer the question based on this CSV data.
        
        Columns: {columns}
        Sample Data (first 5 rows):
        {data_summary}
        
        Question: {user_question}
        
        Give a clear, simple answer.
        """

        # Send to Groq and get answer
        with st.spinner("AI is thinking..."):
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": prompt}]
            )
            st.success("Answer:")
            st.write(response.choices[0].message.content)