import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client=Groq(api_key=my_api_key)

model="llama-3.3-70b-versatile"
role="user"


#structure it
from pydantic import BaseModel
class Ticket (BaseModel):
    name: str
    device: str
    address: str
    email: str
schema=Ticket.model_json_schema()
response_formatet={
    "type": "json_object"
}
system_prompt=f"""Extract the personal information from the ticket striclty based on this schema and give a json output: {schema}"""   
message_user={
    "role": "system",
    "content": system_prompt
}

text="Hello My name is Shubham. I have an iphone which is not working at all.My address is kanpur.My email is abc@gmail.com.my contact number is 1234567890. I want to get my iphone repaired. Can you help me with that?"
prompt=f"""This is a costomer Ticket. Please extract the following information from this. {text}"""
# message me role and content
message={
    "role": role,
    "content": prompt
}

messages=[message_user,message]

response=client.chat.completions.create(model=model, messages=messages,response_format=response_formatet)

answer=response.choices[0].message.content
print(answer)

# padhte kaise hai
import json
raw_json=json.loads(answer)
ticket=Ticket(**raw_json)

#inko pass kar sakte hai aage
print(ticket.name)
print(ticket.device)
print(ticket.address)
print(ticket.email)
 