import g4f

def gptalk_chat_completion(prompt):
    response = g4f.ChatCompletion.create(model="gpt-4-32k-0613", provider=g4f.Provider.GPTalk, messages=[{"role": "user", "content": prompt}], stream=False)
    return response

# Example usage
user_input = input("Enter your message: ")
completion = gptalk_chat_completion(user_input)
print(completion)