import openai
openai.api_key = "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"
openai.api_base = "https://openrouter.ai/api/v1"
for i in range(5):
    user_input = input("You: ")
    reply =""
    response = openai.ChatCompletion.create(
            model="mistralai/mistral-7b-instruct",
            messages=[{"role": "system","content":"You are a helpful ai"},
                     {"role":"user","content":user_input},
                     {"role":"assistant","content":reply}])
    reply = response['choices'][0]['message']['content']
    print(f"Chatbot: {reply}\n")