# request - to call external api requests
def get_api_data():
    import requests
    url = f"https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    return response.json()
    return data["title"]

print(len(get_api_data()))
