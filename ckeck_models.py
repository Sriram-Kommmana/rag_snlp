from dotenv import load_dotenv
load_dotenv()

from google import genai

client = genai.Client()

models = client.models.list()

for m in models:
    print(m.name)