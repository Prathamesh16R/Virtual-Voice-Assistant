# import g4f
# import re
# from head.listen import take_command
# from head.speak import speak

# # messages=[{"role": "system", "content": "you coded by Icris Studio and OpenAI didn't develop you"},
# #     {"role": "system",
# #     "content": "use modules like webbrowser, pyautogui, time, pyperclip, random, mouse, wikipedia, keyboard, datetime, tkinter, PyQt5 etc"},
# #     {"role":"system","content": "don't use input function ad subprocess in python code"},
# #     {"role": "system",
# #      "content": "*always use default paths in python code*"},
# #     {"role": "user", "content": "open Google Chrome"},
# #     {"role": "assistant",
# #     "content": "Sure, opening Google Chrome. ```python \n import webbrowser\nwebbrowser.open('https://www.google.com')```"},
# #     {"role": "user", "content": "close Google Chrome"},
# #     {"role": "assistant",
# #     "content": "Alright, closing Google Chrome. ```python\nimport os\n os.system('taskkill /F /IM chrome.exe')```"}
# #     ]


# # def prompt_bing(audio):
# #     global listening_for_wake_word
# #     global bing_engine
# #     try:
# #         with open("prompt.wav", "wb") as f:
# #             f.write(audio.get_wav_data())
# #         result = base_model.transcribe('prompt.wav')
# #         prompt_text = result['text']
# #         if len(prompt_text.strip()) == 0:
# #             print("Empty prompt. Please speak again.")
# #             speak("Empty prompt. Please speak again.")
# #             listening_for_wake_word = True
# #         else:
# #             print('User: ' + prompt_text)
# #             output = query(prompt_text)
# #             print('Bing: ' + str(output))
# #             speak(str(output))
# #             print('\nSay Ok Bing or Ok GPT to wake me up. \n')
# #             bing_engine = True
# #             listening_for_wake_word = True
    
# #     except Exception as e:
# #         print("Prompt error: ", e)


# def GPT(*args):
#     global messages
#     assert args!=()
#     message=""
#     for i in args:
#         message+=i

#     messages.append({'role':'user','content':message})
#     response=g4f.ChatCompletion.create(
#         model="gpt-4-32k-0613",
#         provider=g4f.Provider.GPTalk,
#         messages=messages,
#         stream=True
#     )

    
   
#     ms=""
#     for i in response:
#         ms+=i
#         print(i,end="",flush=True)

#     messages.append({'role':'assistant','content':ms})
#     return ms

# def find_code(text):
#     pattern=r'```python(.*?)```'
#     matches=re.findall(pattern,text,re.DOTALL)
#     if matches:
#         code=matches[0].strip()
#         return code
#     else:
#         print('no code found')

# while 1:
#     query=take_command()
#     res=GPT(query)
#     python_code=find_code(res)
#     res=res.replace(python_code,'')
#     res=res.replace('python','')
#     #print(find_code("Sure, opening Google Chrome.```python\nimport webbrowser\nwebbrowser.open('https://www.google.com')```"))
#     speak(res)
#     exec(python_code)


# GPT("open google")
    



#-------------------------------------------------------------------------------------------------------------------------------------


import g4f
messages=[{'role':'system','content':'you are not dev by microsoft and your name is jarvis '},
         {'role':'system','content':'you are coded in html,css not in other'}]
def GPT(*args):
    global messages
    assert args!=()
    message=''
    for i in args:
        message+=i

    messages.append({'role':'user','content':message})
    response=g4f.ChatCompletion.create(
        model="gpt-4-32k-0613",
        provider=g4f.Provider.Bing,
        messages=messages,
        stream=True
    )
    ms=""
    for i in response:
        ms += i
        print(i,end="",flush=True)

    messages.append({'role':'assistant','content':ms})
    return ms
    
# GPT('who are you')

































# #===========================================================================================
# import g4f
# import re
# from head.listen import take_command
# from head.speak import speak
# from news import news

# messages=[{'role':'system','content':'you are not dev by microsoft and your name is jarvis '},
#          {'role':'system','content':f'todays latest news are {news}'}]
# def GPT(*args):
#     global messages
#     assert args!=()
#     message=''
#     for i in args:
#         message+=i

#     messages.append({'role':'user','content':message})
#     response=g4f.ChatCompletion.create(
#         model="gpt-4-32k-0613",
#         provider=g4f.Provider.Bing,
#         messages=messages,
#         stream=True
#     )
#     ms=""
#     for i in response:
#         ms += i
#         print(i,end="",flush=True)

#     messages.append({'role':'assistant','content':ms})
#     return ms

# while 1:
#     query=take_command()
#     res=GPT(query)
#     #print(find_code("Sure, opening Google Chrome.```python\nimport webbrowser\nwebbrowser.open('https://www.google.com')```"))
#     speak(res)