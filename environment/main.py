import utils.http_session
import utils.transport
import utils.session
# >>>>>>> 0b239bbbade442b42c6405b32fe59d4197192aeb
import requests

# url="https://api.github.com/users/"
# r=requests.get(url+"Waseem")
# print(f"Status code: {r.status_code}")
# data=r.json()

# print(data["name"])
# print(data["public_repos"])



get_github_username=input("Username: ")
url="https://api.github.com/users/"
r=requests.get(url+get_github_username)
sc =r.status_code
data=r.json()
if sc==404:
    print("User not found")
else:
    print(data["name"])
    print(data["public_repos"])
    print(data["followers"])
