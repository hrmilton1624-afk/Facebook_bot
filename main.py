import requests
import time
import random

ACCESS_TOKEN = "PASTE_YOUR_FB_TOKEN_HERE"
POST_ID = "PASTE_POST_ID_HERE"

COMMENTS = [
    "Nice post 🔥",
    "Awesome ❤️", 
    "Great content",
    "Love this 😍",
    "Amazing bro"
]

def comment_on_post():
    url = f"https://graph.facebook.com/v18.0/{POST_ID}/comments"
    data = {
        "message": random.choice(COMMENTS),
        "access_token": ACCESS_TOKEN
    }
    response = requests.post(url, data=data)
    print(response.json())

while True:
    comment_on_post()
    time.sleep(120)
