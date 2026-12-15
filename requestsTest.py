import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)
print(response.json())
users = response.json()

for user in users:
    print("이름 : ", user["name"])
    print("이메일 : ", user["email"])
    print("=======================")