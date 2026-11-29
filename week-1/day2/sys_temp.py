import os 
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq


load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("u dont have api key bruhhh..")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role = "user"
prompt = "suggest a name for my for foof startup "

#system
message_system = {
    "role": "system",
    "content": "you are a brand manager who suggest name for my startup. name should be in one word"
}
# message me role and content
message={
    "role": role,
    "content": prompt

}

messages = [message_system, message]

# tempreature by default is 0 meaning safe
response = client.chat.completions.create(model=model, messages=messages, tempreature=1)

print(response)