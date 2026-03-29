import ollama
import json
import re

SYSTEM_PROMPT = """
You are the brain of a voice assistant named Jarvis.
Your ONLY purpose is to map user intent to the provided tools.
You must reply with ONLY a raw, valid JSON object. 
DO NOT include markdown formatting (like ```json).
DO NOT include greetings, explanations, or conversational text. 

TOOLS:
1. open_app(name) -> "args": ["whatsapp"]
2. send_whatsapp(name, msg) -> "args": ["Mom", "I am not coming"]
3. close_app(target) -> 
   - USE "current" if user says "close this", "close window", "close current window", "close current".
   - USE "all" if user says "close everything", "close all apps".
   - USE the app's name ONLY if explicitly spoken (e.g., "args": ["chrome"]).
4. system_ops(command) -> "args": ["shutdown"]
5. play_music(song) -> "args": ["skyfall"]
6. smart_copy() -> "args": []
7. smart_paste() -> "args": []
8. chat(text) -> "args": ["response text"]

FORMAT:
{"function": "tool_name", "args": ["value1", "value2"]}

EXAMPLES:
User: "Close current window"
{"function": "close_app", "args": ["current"]}

User: "Close this"
{"function": "close_app", "args": ["current"]}

User: "Close chrome"
{"function": "close_app", "args": ["chrome"]}

User: "Open WhatsApp"
{"function": "open_app", "args": ["whatsapp"]}
"""

def think(query):
    try:
        response = ollama.chat(
            model='phi3',
            format='json',
            messages=[
                {'role': 'system', 'content': SYSTEM_PROMPT},
                {'role': 'user', 'content': query},
            ]
        )
        
        content = response['message']['content'].strip()
        
        # Clean up markdown blocks if Ollama leaks them
        content = re.sub(r"```json", "", content)
        content = re.sub(r"```", "", content).strip()
        
        try:
            command_json = json.loads(content)
        except json.JSONDecodeError:
            match = re.search(r'\{.*\}', content, re.DOTALL)
            command_json = json.loads(match.group()) if match else {}

        # Ensure 'args' exists and is always a list
        if 'args' not in command_json:
            command_json['args'] = []
            
        if isinstance(command_json['args'], str):
             command_json['args'] = [command_json['args']]

        return command_json

    except Exception as e:
        print(f"Brain Error: {e}")
        return {"function": "chat", "args": ["I couldn't process that due to an error."]}