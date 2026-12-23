import requests

headers = {
    "Authorization": "Bearer demo-token-123"
}

url = "http://127.0.0.1:5001/api/beneficiaries"
data = {
    "name" : "chan",
    "account_number" : 1001
}
response = requests.post(url, headers=headers,json = data)

print("Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 201:
    data = response.json()

    print("Account ID:", data["account_number"])
    print("ID:", data["id"])
    print("Name:", data["name"])

    # assert data["balance"] == 50000
    print("POST API TEST PASSED")
else:
    print("POST API TEST FAILED")