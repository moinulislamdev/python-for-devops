import requests, pdb
url = "https://jsonplaceholder.typicode.com/users"
try:
    # pdb.set_trace()
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    for user in data:
        print(f'{user["id"]} - {user["username"]} - {user["email"]}')
except requests.exceptions.Timeout:
    print("Request timed out!")
except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")
except requests.exceptions.ConnectionError:
    print("Connection failed!")
except requests.exceptions.RequestException as e:
    print(f"Request Error: {e}")
except ValueError:
    print("Invalid JSON response!")
