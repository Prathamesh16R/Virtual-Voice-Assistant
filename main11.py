import os
import openai
import pygame
import speech_recognition as sr
import pyautogui
import pywhatkit
from gpt4 import GPT
from emailsender import send_email
from bot1 import *
from datetime import datetime
from head.listen import take_command
from head.speak import speak

sleep_mode=False

speak("hello haji and team i am your virtual assistant.How can i assist you today!")

query = take_command()
print(query)
# click_on_chat_button()
sleep_mode=False
while True:
    query = take_command().lower()
    print('\n You: '+ query)

    if 'open' in query:
        app_name=query.replace('open','')
        speak('opening'+app_name)
        pyautogui.press('super')
        pyautogui.typewrite(app_name)
        pyautogui.sleep(0.7)
        pyautogui.press('enter')

    elif 'good morning' in query:
        speak('Hey there! Good morning ')

    elif 'close' in query:
        pyautogui.hotkey('alt','f4')
        speak('done sir')
    
    elif 'play' in query:
        song_name=query.replace('play','')
        speak('sure sir.playing'+song_name +'in youtube')
        pywhatkit.playonyt(song_name)
    
    elif 'switch tab' in query:
        pyautogui.hotkey('ctrl','tab')
    
    elif 'close tab' in query:
        pyautogui.hotkey('ctrl','w')

    elif 'want another app' in query:
        pyautogui.hotkey('alt','tab')

    elif 'scroll up' in query:
        pyautogui.hotkey('alt','pgup')

    elif 'scroll down' in query:
        pyautogui.hotkey('alt','pgdown')

    elif 'virtual desktop' in query:
        pyautogui.hotkey('win','ctrl','d')


    elif 'light' in query:
        pyautogui.keyDown('f7')
    
    elif 'scroll' in query:
        pyautogui.scroll(10)

    elif 'time' in query:
        current_time=datetime.now().strftime('%H:%M %p')
        speak('current time is'+ current_time)

    elif 'sleep' in query:
        speak('ok sir. I am goiing to sleep but you can call me any time just say wake up and i will be there for you.')
        sleep_mode=True

    elif 'write an email' in query or 'compose an email' in query or 'send an email' in query:
        speak('sure sir,can you provide me the name of the user to whom you want to send email')
        recevier=input('Enter his/her email address:')
        speak('what should be the subject of the email')
        subject=take_command()
        speak('What should be the content. just provide me some prompt')
        email_prompt=take_command()
        message=GPT('write a email for'+email_prompt)
        send_email(recevier,subject,message)
        speak('done sir. email sent succesfully to {recevier}')


    
   
    else:
        # sendQuery(query)
        # isBubbleLoaderVisible()
        # response = retriveData()
        speak('nan')

    while sleep_mode:
        query=take_command().lower()
        print(query)
        if 'wake up' in query:
            speak('I am awake now. How can you help sir.')
            sleep_mode=False

