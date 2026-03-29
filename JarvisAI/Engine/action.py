import os
import time
import pywhatkit
import pyautogui
import subprocess
import speech_recognition as sr
import pyttsx3
import ui # Import UI to update states!

# --- 1. GLOBAL MICROPHONE ---
recognizer = sr.Recognizer()
microphone = sr.Microphone()

def calibrate():
    print(">> Calibrating... (Silence please)")
    with microphone as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        recognizer.dynamic_energy_threshold = False 
    print(">> Ready.")

def speak(text):
    """Fixed: Added pythoncom so pyttsx3 doesn't crash on background threads."""
    ui.set_state("SPEAKING")
    print(f">> Jarvis: {text}")
    try:
        import pythoncom
        pythoncom.CoInitialize() # CRITICAL FOR WINDOWS MULTITHREADING
    except ImportError:
        pass
        
    try:
        engine = pyttsx3.init('sapi5')
        engine.setProperty('rate', 190)
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"TTS Error: {e}")
    ui.set_state("IDLE")

def take_command():
    ui.set_state("LISTENING")
    with microphone as source:
        print(">> Listening...")
        recognizer.pause_threshold = 0.6 # Reduced so it stops listening faster
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
            ui.set_state("PROCESSING")
            print(">> Processing audio...")
            query = recognizer.recognize_google(audio, language='en-in')
            return query.lower()
        except sr.WaitTimeoutError:
            return "none"
        except Exception:
            return "none"

# --- 3. TOOLS ---
def close_app(target):
    target = target.lower().strip()
    if target in ["this", "current", "window", "current window"]:
        speak("Closing current window.")
        pyautogui.hotkey('alt', 'f4')
        return

    if target in ["all", "everything", "all apps", "system"]:
        speak("Closing non-essential apps.")
        ps = "Get-Process | Where-Object {$_.MainWindowTitle -ne '' -and $_.ProcessName -ne 'Code' -and $_.ProcessName -ne 'python' -and $_.ProcessName -ne 'WindowsTerminal'} | Stop-Process"
        subprocess.run(["powershell", "-Command", ps])
        return

    process_map = {
        "chrome": "chrome", "google chrome": "chrome", "browser": "chrome",
        "notepad": "notepad", "calculator": "calc", "edge": "msedge",
        "excel": "excel", "word": "winword", "spotify": "spotify",
        "whatsapp": "whatsapp", "vlc": "vlc", "file explorer": "explorer"
    }
    
    app_process = process_map.get(target, target)
    speak(f"Closing {target}")
    if not app_process.endswith(".exe"): app_process += ".exe"
    os.system(f"taskkill /f /im {app_process}")

def open_app(app_name):
    speak(f"Opening {app_name}")
    if "whatsapp" in app_name.lower():
        os.system("start whatsapp:")
    else:
        pyautogui.press('win')
        time.sleep(0.1)
        pyautogui.write(app_name)
        time.sleep(0.2)
        pyautogui.press('enter')

# --- Replace your current send_whatsapp with this ---

def send_whatsapp(name, message):
    # 1. Clean the raw input from the AI
    raw_name = name.lower().strip()
    
    # 2. THE ALIAS DICTIONARY (Auto-Correct System)
    # Add common ways the mic mishears your contacts on the left, 
    # and the EXACT WhatsApp contact name on the right.
    aliases = {
        "sigh": "Sai",
        "sy": "Sai",
        "sign": "Sai",
        "sai": "Sai",
        
    }
    
    # 3. Find the real name, or default to capitalizing what it heard
    actual_name = aliases.get(raw_name, raw_name.title())
    
    speak(f"Messaging {actual_name}...")
    
    # 4. Automate WhatsApp using the CORRECTED name
    os.system("start whatsapp:")
    time.sleep(2.0) 
    
    pyautogui.hotkey('ctrl', 'f') 
    time.sleep(0.5)
    
    # Type the correct name into the search bar
    pyautogui.write(actual_name) 
    time.sleep(1.0) 
    
    pyautogui.press('down') 
    time.sleep(0.2)
    pyautogui.press('enter') 
    time.sleep(0.5)
    
    pyautogui.write(message)
    time.sleep(0.5)
    pyautogui.press('enter') 
    speak("Message sent.")

def smart_copy():
    speak("Select file. Copying in 3...")
    time.sleep(3)
    pyautogui.hotkey('ctrl', 'c')
    speak("Copied.")

def smart_paste():
    speak("Pasting.")
    pyautogui.hotkey('ctrl', 'v')

def perform_task(tool_name, args):
    if not tool_name: # Safety check
        return
        
    mapping = {
        "open_app": open_app, "close_app": close_app, "send_whatsapp": send_whatsapp,
        "play_music": lambda s: pywhatkit.playonyt(s), "smart_copy": smart_copy,
        "smart_paste": smart_paste, "chat": speak, "system_ops": lambda c: speak("System command executed.")
    }

    if tool_name in mapping:
        try:
            if tool_name in ["smart_copy", "smart_paste"]:
                mapping[tool_name]()
            else:
                if not isinstance(args, list): args = [args]
                mapping[tool_name](*args)
        except Exception as e:
            print(f"Action Error: {e}")
            speak("I encountered an error doing that.")
    else:
        speak("I am not sure how to do that yet.")