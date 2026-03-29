import action
import brain
import ui
import subprocess
import time
import threading
import os
import sys

try:
    import requests
except ImportError:
    print("Error: 'requests' library missing. Run: pip install requests")
    sys.exit(1)

def start_ollama_server():
    """Checks if Ollama is running. If not, starts it."""
    try:
        requests.get("http://localhost:11434")
    except:
        print(">> Starting Ollama Server...")
        try:
            subprocess.Popen(["ollama", "serve"], creationflags=subprocess.CREATE_NO_WINDOW)
            for _ in range(10):
                try:
                    requests.get("http://localhost:11434")
                    return
                except:
                    time.sleep(1)
        except FileNotFoundError:
            print("\n>> Error: Ollama not found. Please install it from ollama.com")
            sys.exit(1)

def verify_phi3_model():
    """Checks if Phi-3 is installed, and pulls it if missing."""
    print(">> Verifying Phi-3 AI Model...")
    try:
        # Ask Ollama what models it currently has
        result = subprocess.run(["ollama", "list"], capture_output=True, text=True)
        
        # If phi3 isn't in the list, download it
        if "phi3" not in result.stdout:
            print(">> Downloading Phi-3 (This will take a few minutes depending on your internet speed)...")
            subprocess.run(["ollama", "pull", "phi3"])
            print(">> Phi-3 Download Complete!")
        else:
            print(">> Phi-3 is installed and ready.")
    except Exception as e:
        print(f">> Model verification skipped: {e}")

def jarvis_background_worker():
    """This runs entirely separate from the UI so nothing freezes."""
    action.calibrate()
    action.speak("Jarvis Online and ready.")
    
    while True:
        ui.set_state("IDLE")
        query = action.take_command()
        
        if query == "none": 
            continue
            
        print(f">> Heard: {query}")
        
        if "offline" in query or "goodbye" in query or "exit" in query:
            action.speak("Shutting down. Goodbye.")
            os._exit(0) # Force close the whole program instantly

        # The UI will show "Thinking..." while Ollama runs
        ui.set_state("PROCESSING") 
        command = brain.think(query)
        print(f">> Brain output: {command}")
        
        if not command: 
            continue 
            
        tool = command.get("function")
        args = command.get("args", [])
        
        # Execute the action
        action.perform_task(tool, args)

if __name__ == "__main__":
    start_ollama_server()
    verify_phi3_model() # <-- ADDED: Ensure Phi-3 is ready before starting!
    
    # 1. Start the Brain & Voice on a background thread
    worker_thread = threading.Thread(target=jarvis_background_worker, daemon=True)
    worker_thread.start()
    
    # 2. Start the UI on the Main Thread (Tkinter requires this)
    ui.run_ui()