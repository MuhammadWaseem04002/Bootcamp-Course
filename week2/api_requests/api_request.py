# Ask for a user id (1 to 10)
# GET /posts for that user from jsonplaceholder
# Print each post title, numbered
# Print how many posts the user has
# Bonus: GET /users/<id> and print their name first
import requests


id=input("User id: ")
base="https://jsonplaceholder.typicode.com"
url=base+"/posts"
r=requests.get(url,params=f"user Id={id}",timeout=10)
r.raise_for_status()
data=r.json()
# print(f"Title: {r.title}")