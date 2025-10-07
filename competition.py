import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from IPython.display import Markdown,display


load_dotenv(override=True)

openai_api_key=os.getenv('OPENAI_API_KEY')
google_api_key=os.getenv('GOOGLE_API_KEY')
deepseek_api_key=os.getenv('DEEPSEEK_API_KEY')

if openai_api_key:
    print(f"OpenAi API Key exist and begins with {openai_api_key[:8]}")
else:
    print("OpenAI API Key does not exists")
if google_api_key:
    print(f"Gemini API Key exist and begins with {google_api_key[:2]}")
else:
    print("Gemini API Key does not exists")
if deepseek_api_key:
    print(f"Gemini API Key exist and begins with {deepseek_api_key[:3]}")
else:
    print("DeepSeek API Key does not exists")

##Pregunta
request="Por favor, piensa en una pregunta retadora que pueda pasar a diferentes LLM, relacionados a cómo las políticas públicas actuales de colombia han afectado el sistema de salud colombiano. Y qué políticas pueden corregir la situación "
request+="responde solo con la pregunta, sin explicación"
messages=[{"role":"user","content":request}]
#Request a OpenAi
openai=OpenAI()
response=openai.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages
)
#almacenar mensaje en variable
question=response.choices[0].message.content

#imprimir mensaje
print(question)

#listados para guardar los modelos compitiendo y las respiestas
competitiors=[]
answers=[]

#mensaje de la pregunta a pasar
messages=[{"role":"user","content":question}]


#pasar pregunta a LLMs

model_name="gpt-4o-mini"
response=openai.chat.completions.create(
    model=model_name,
    messages=messages
)
answer=response.choices[0].message.content

print(f"{model_name} and its {answer}")
