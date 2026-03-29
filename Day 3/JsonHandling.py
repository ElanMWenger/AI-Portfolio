import json

def save_conversation(messages, filename):

    with open(filename, 'w') as f:
        json.dump(messages, f, indent=2)

def load_conversation(filename):

    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"No saved conversation found: {filename}")
    except json.JSONDecodeError:
        print(f"Corrupted conversation file: {filename}")

messages = [
    {"role": "user", "content": "Hello!"}, 
    {"role": "assistant", "content": "Hi! How can I help?"}
]

save_conversation(messages, "chat_history.json")

load_conversation("chat_history.json")