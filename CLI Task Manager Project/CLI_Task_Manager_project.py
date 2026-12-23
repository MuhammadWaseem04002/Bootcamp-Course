# Menu: Add, List, Done, Delete, Quit
# Each task is a dict: title, done {title: "some value", done: True/False }
# Save to tasks.json after every change 
# Load it at start, empty if missing
# One function per action, never crash

import os
import json

task_file="tasks.json"

def load_task():
    if not os.path.exists(task_file): #if the file path not exists
        return []
    # load the data
    with open (task_file) as f:
        data=json.load(f)
        if len(data)==0:
            return []
        else:
            return data


def save_task(tasks):
    with open(task_file,"w") as f:
        json.dump(tasks,f,indent=2)


# Add task
def add_task(tasks):
    task=input("Task: ")
    tasks.append({"title":task ,"done":False})
    save_task(tasks)



def show_list(tasks):
    # check whether the task is empty or not
    if len(tasks)==0:
        print("No task available")
    
    # print available items
    for index,task in enumerate(tasks,1):
        print(f"{index}."f"[{'X' if task["done"] else""}]",task["title"])



def pick_task(tasks,op):
    task_number=int(input(""))



def done_task():
    pass

def delete_task():
    pass

tasks=load_task()
while(True):
    print("1 Add 2 List 3 Done 4 Delete 5 Quite")
    menu_key=input("> ")
    try:
        choice=int(menu_key)
        if choice==1:
            add_task(tasks)
        elif choice==2:
            show_list(tasks)
        elif choice==3:
            done_task()
        elif choice==4:
            delete_task()
        elif choice==5:
            break
        else:
            print("wrong choice")
    except ValueError:
        print("Please enter the number ") 
