from google import genai

client = genai.Client(api_key="AIzaSyBvr9CJ007kPcrZLnaBpkDoGIMCrz3etyE")

for model in client.models.list():
    print(model.name)
