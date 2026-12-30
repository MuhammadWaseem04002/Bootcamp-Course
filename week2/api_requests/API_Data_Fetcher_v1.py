# GET /users from jsonplaceholder
# Keep name, email, city and company name
# city and company are nested: dig them out
# Save the clean list to users.json AND users.csv
# Handle every network error without crashing
import requests
import json
import csv
from requests.exceptions import(
    ConnectionError, Timeout, HTTPError
)
data=[]
base='https://jsonplaceholder.typicode.com'
user='/users'
url= base+user
try:
    req=requests.get(url ,timeout=10)
    # print(req.status_code) #status code 200 for success
    resp=req.json()
    for u in resp:
        data.append({
            'name':u['name'],
            'email':u['email'],
            'address':u['address']['city'],
            'company':u['company']['name'] 
        })  
        
        
        # print(u['name'])
        # print(u['email'])
        # print(u['address']['city'])
        # print(u['company']['name'])
        # print("\n")


    with open("data.json","w") as file:
        json.dump(data,file,indent=2)
        
    # define columns
    cols=['name','email','address','company']
    with open("data.csv","w",newline="") as f:
        w=csv.DictWriter(f,cols)
        w.writeheader()
        w.writerows(data)
except Timeout:
    print("Server too slow, please try again")
except ConnectionError as e:
    print("No Internet Connection", e)
except HTTPError as e:
    print(f"Server said: {e}")
except Exception as e:
    print(f"exception{e}")