import pyautogui
import time
import pyperclip
from openai import OpenAI
import os
from dotenv import load_dotenv  

load_dotenv()  # Load environment variables from .env file
# Initialize OpenAI client with Gemini API key
# Make sure to set the GEMINI_API_KEY in your .env file
# You can set the GEMINI_API_KEY in your .env file like this:
# GEMINI_API
pyautogui.FAILSAFE = True

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

def is_last_message_from_seneder(chat_log,sender_name="Brother"):
    messages=chat_log.strip().split("/2025]")[-1]
    if sender_name in messages:
        return True
    return False

# Small delay so you can switch to the correct window
time.sleep(2)

# Step 1: Click the icon at (1350, 1060)
pyautogui.moveTo(1184,1044, duration=0.5)
pyautogui.click()

time.sleep(1)
    
try:
    while True:
        pyautogui.FAILSAFE = True
    #     Step 2: Drag from (550, 145) to (1897, 1001)
        pyautogui.moveTo(675,250, duration=0.5)
        pyautogui.dragTo(1837,922, duration=1, button='left')

        # Step 3: Copy the selected text
        pyautogui.hotkey('ctrl', 'c')
        time.sleep(0.5)  # allow clipboard to update
        pyautogui.click(697,895)
        # Step 4: Get clipboard content into variable
        copied_text = pyperclip.paste()

        print("Copied text:")
        print(copied_text)

        if is_last_message_from_seneder(copied_text):
        
            completion = client.chat.completions.create(
                model="gemini-2.5-flash",
                messages=[
            {"role": "system", "content": "You are a person named Mistuo who speaks hindi as weel as english mostly.you are from kolhapur,india and ypou are a computer science studend,coder.You analyze chat history and respond like Mistuo,Output should be the next chat response in the conversation.make sure response should be presize and accurate like human dont mess up."},
            {"role": "user", "content": copied_text}
        ]
    )
            response=completion.choices[0].message.content
            pyperclip.copy(response)
    
            # Step 5: Click at (825, 976)
            pyautogui.moveTo(825, 976, duration=0.5)
            pyautogui.click()

            # Step 6: Paste and press Enter
            pyautogui.hotkey('ctrl', 'v')
            pyautogui.press('enter')
            
except pyautogui.FailSafeException:
    print("Script stopped by moving mouse to top-left corner.")
except KeyboardInterrupt:
    print("Script stopped by keyboard interrupt.")
finally:
    # Release any pressed keys or mouse buttons
    pyautogui.mouseUp()
    print("Mouse released. Script ended cleanly.")
# Wait for the app to open or respond            