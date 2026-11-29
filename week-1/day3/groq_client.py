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

# prompt4
prompt1="hi"
prompt2="explain the theory of relativity"
prompt3="write a 1000 word eassay abt new bie of programmers"

prompts = [prompt1,prompt2,prompt3]

for prompt in prompts:
    messages={
            "role": role,
            "content": prompt

            }
    
    response = client.chat.completions.create(model=model, messages=messages, max_tokens=100)
    usage=response.usage
    print(f"Prompt: {prompt} --> yout tokens: {usage.prompt_tokens},completion_tokens: {usage.completion_tokens} total tokens: {usage.total_tokens} Finsish Reason: {response.choices[0].finsih_reason}")



 


# prompt = "do u know spiderman"
# message={
#     "role": role,
#     "content": prompt

# }

# messages = [message]

# response = client.chat.completions.create(model=model, messages=messages)

# print(response)