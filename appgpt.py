import openai
import streamlit as st

openai.api_key = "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"
openai.api_base = "https://openrouter.ai/api/v1"

st.title("Chatbot🤖 - AADHI 3.0")

reply = ""

user_input = st.text_input("You: ")

if user_input:
    response = openai.ChatCompletion.create(
        model="mistralai/mistral-7b-instruct",
        messages=[
            {"role": "system", "content": "You are a helpful AI"},
            {"role": "user", "content": user_input},
            {"role": "assistant", "content": reply}
        ]
    )
    reply = response['choices'][0]['message']['content']
    st.write(f"Chatbot: {reply}\n")
