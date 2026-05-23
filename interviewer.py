import requests
url="http://localhost:11434/api/generate"
def ask_ai(prompt):
    data={
        "model":"tinyllama",
        "prompt":prompt,
        "stream":False
    }
    response=requests.post(url,json=data)
    result=response.json()
    print(result["response"])