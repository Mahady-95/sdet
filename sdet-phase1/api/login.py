import requests

url = "https://restful-booker.herokuapp.com/auth"

data = {
    "username":"admin",
    "password":"password123"
}

response = requests.post(url, json=data)
print(response.status_code)
print(response.json())

#GET
url = "https://restful-booker.herokuapp.com/booking"
response = requests.get(url)
print(response.json)

#Update

response = requests.put(f"{url}/1", json={"name":"updated"})

#Delete
response = requests.delete(f"{url}/1")