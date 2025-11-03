import requests

def get_jokes():
    url = "https://official-joke-api.appspot.com/random_joke"

    response = requests.get(url)
    if response.status_code == 200:
        #print("Full JSON response", response.json())
        #print("error in fetching data", response.status_code())
        joke_data = response.json()
        return f"{joke_data["setup"]}--{joke_data["punchline"]}"
    else:
        return f"error in fetching data {response}"
while True:
    user_input = input("Press enter to get a new joke or press q to quit")
    if user_input in ("q", "exit"):
        print("good bye")
        break
    joke = get_jokes()
    print(joke)
get_jokes()