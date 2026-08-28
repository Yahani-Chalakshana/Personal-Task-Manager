#Author: Yahani Chalakshana Abeywickrama Dissanayake
#Date: 18th of April 2025
#Purpose: Create a command-line based personal task manager that allows users to add, view, update, and delete tasks with persistent storage using JSON

import json #To handle saving and loading tasks in JSON format
from datetime import datetime #Importing the datetime class to work with dates and times

#Initialize two empty lists to store tasks
task=[]
create_task=[]

#Functions for CRUD operations

#Function to add a new task
def add_task ():
    #Add a new task and store task details include name,description,priority and due date to the task list
    print("""
                   Task Manager
                     Add Task
                     """)
    count=len(task)+1 #Count the number of tasks
    while True: #Get task details from user
        while True:
            name=str(input("1. Enter Task Name : "))
            if len(name)>0: #Check the task name is empty or not
                break
            else: 
                print("Invalid input! Please enter a task name correctly.")

        while True:
            des=str(input("2. Enter Task Description : "))
            if len(des)>0: #Check the task description is empty or not
                break
            else:
                print("Invalid input! Please enter a task description correctly.")

        while True:
            pri=str(input("3. Enter Task Priority (low/medium/high) : ")).lower()
            if len(pri)>0: #Check the task priority is empty or not
                break
            else:
                print("Invalid input! Please enter a task priority correctly.")

        while True:
            due=str(input("4. Enter Task Due Date (YYYY-MM-DD) : "))
            if len(due)>0: #Check the due date is empty or not
                try:
                    valid_date=datetime.strptime(due, "%Y-%m-%d") #valid date time format
                    break #Exit loop if due date is valid
                except ValueError:
                    print("Invalid due date! Please enter a valid due date in YYYY-MM-DD format")
            else:
                print("Invalid input! Please enter a task due date correctly.")

        while True:
            save_tasks=str(input("""
Do you want to save the task (yes/no) ? """)).lower()

            if save_tasks=="yes":
                #Add the details into the create task dictionary
                create_task={
                    "name":name,
                    "description":des,
                    "priority":pri,
                    "due_date":due
                    }
                task.append(create_task)#Add the details in dictionary to task list
                save_task_to_json() #Save tasks to the JSON
                print(f"Task {name} added successfully.")
                break
            elif (save_tasks=="no"):
                print(f"Task {name} not added.")
                break
            else:
                print("Invalid input! Please enter yes or no.")
        #Ask from user if they want to add another task or not
        another_task=str(input("""
Do you want to add another task (yes/no) ? """)).lower()
        if another_task!="yes":
            return
        
#Function to view tasks
def view_task():
    #Display all task names and the details of specific task selected by the user
    print("""
                  Task Manager
                   View Task
                   """)
    if len(task)==0: #Check there is at least one task in the list or not
        print("Tasks not included.")
                
    else:
        while True:
            print("""
Here are available Tasks : """) #Display all the task names with task numbers
            task_num=1
            for create_task in task:
                print(task_num,". ",(create_task['name'])," task")
                task_num+=1

            try:
                #Ask from user which task they want to view
                num=int(input(f"Which task do you want to view (1 to {len(task)}) ? : "))
                if 1<=num<=len(task): #Validate the task number
                    selected_task=task[num-1]
                    #Display specific task details
                    print("\nTask Details")
                    print(f"  1. Task Name        - {selected_task['name']}")
                    print(f"  2. Task Description - {selected_task['description']}")
                    print(f"  3. Task Priority    - {selected_task['priority']}")
                    print(f"  4. Task Due Date    - {selected_task['due_date']}")

                else:
                    print("Invalid task number! Please enter a valid task number.")
            except ValueError:
                    print("Invalid input! Please enter a valid input.")

            #Ask from user if they want to view another task or not
            another_task=str(input("""
Do you want to view another task ? (yes/no) :""")).lower()
            if another_task!="yes":
                break

#Funtion to update tasks       
def update_task():
    #Update the details of specific task which is selected by user
    print("""
                  Task Manager
                  Update Task
            """)
    if len(task)==0: #Check there is at least one task available or not
        print("Tasks not included.")
    else:
        while True:
            print("""
Here are available Tasks : """) #Display all task names with task numbers
            task_num=1
            for create_task in task:
                print(task_num,". ",(create_task['name'])," task")
                task_num+=1
            try:
                #Ask from user which task they want to update
                num=int(input(f"Which task do you want to update (1 to {len(task)}) ? : "))
                print(" ")
                if 1<=num<=len(task): #Validate the task number
                    selected_task=task[num-1]

                    #Get new task details from user
                    while True:
                        name=str(input("1. Enter Task Name : "))
                        if len(name)>0: #Check the task name is empty or not
                            break
                        else:
                                print("Invalid input! Please enter a task name correctly.")

                    while True:
                        des=str(input("2. Enter Task Description : "))
                        if len(des)>0: #Check the task description is empty or not
                            break
                        else:
                            print("Invalid input! Please enter a task description correctly.")

                    while True:
                        pri=str(input("3. Enter Task Priority (low/medium/high) : ")).lower()
                        if len(pri)>0: #Check the task priority is empty or not
                            break
                        else:
                            print("Invalid input! Please enter a task priority correctly.")

                    while True:
                        due=str(input("4. Enter Task Due Date (YYYY-MM-DD) : "))
                        if len(due)>0: #Check the task due date is empty or not
                            try:
                                valid_date=datetime.strptime(due, "%Y-%m-%d") #valid date time format
                                break #Exit loop if due date is valid
                            except ValueError:
                                print("Invalid due date! Please enter a valid due date in YYYY-MM-DD format")
                        else:
                            print("Invalid input! Please enter a task due date correctly.")

                    while True:
                        #Ask from user they want to save the task or not
                        save=str(input("""
Do you want to save the new details (yes/no) ? """)).lower()
                        if (save=="yes"): #Update the task details
                            selected_task['name']=name
                            selected_task['description']=des
                            selected_task['priority']=pri
                            selected_task['due_date']=due
                            print("Task updated successfully.")
                            save_task_to_json() #Save updated task to the JSON
                            break
                        elif (save=="no"):
                            print("Task not updated.")
                            break
                        else:
                                print("Invalid input! Please enter yes or no.")
                else:
                    print("Invalid task number! Please enter a valid task number.")
                    continue

            except ValueError:
                print("Invalid input! Please enter a valid input.")
                continue

            #Ask from user if they want to update another task or not
            another_task=str(input("""
Do you want to update another task ? (yes/no) :""")).lower()
            if another_task!="yes":
                return
             
#Function to delete tasks
def delete_task():
    #Delete the spesific task which is selected by user
    print("""
                Task Manager         
                Delete Task
                """)

    if len(task)==0: #Check there is at least one task available or not
        print("Task not included.")
        
    else:
        while True:
            print("""
Here are available Tasks : """) #Display all the task names with task numbers
            task_num=1
            for create_task in task:
                print(task_num,". ",(create_task['name'])," task")
                task_num+=1

            try:
                #Ask from user which task they want to delete
                num=int(input(f"Which task do you want to delete (1 to {len(task)}) ? : "))
                if 1<=num<=len(task): #Validate the task number
                    delete_task=task[num-1]
                    print(f"""
Selected task: {delete_task['name']}""")
                    #Ask from user to make sure they want to delete the selected task
                    choice=str(input("Do you want to delete the task ? (yes/no) : ")).lower()
                    if choice=="yes":
                        del task[num-1] #Delete the task
                        save_task_to_json() #Save as that task deleted in JSON
                        print("Task deleted successfully.")
                    else:
                        print("Task not deleted.")
                else:
                    print("Invalid task number! Please enter a valid task number.")
                    continue
            except ValueError:
                print("Invalid input! Please enter a valid input.")
                continue

            #Ask from user if they want to delete another task or not
            another_task=str(input("""
Do you want to delete another task ? (yes/no) :""")).lower()
            if another_task=="yes": 
                if len(task)==0:#If there is no task display the message and go to main menu
                    print("No task available to delete.")
                    break
                else: #If there are more task again run the delete task 
                    continue
            else: #If user enter 'no' again run the main menu
                break
                

#Function to save tasks for JSON file
def save_task_to_json():#Saves the current list of tasks to a JSON file named task.json
    try:
        with open("task.json","w")as file:#Open task.json file in write mode
            json.dump(task, file, indent=4)#convert the list of task dictionaries into JSON format and write to the file
    except Exception as e:#Catch and display any error during file writing
        print("Failed to save task! Reason: ",e)
        
#Function to load tasks   
def load_tasks_from_json():
    #Load tasks from the JSON file into the task list when the program starts
    try:
        with open("task.json","r")as file:#open task.json in read mode
            data=json.load(file)#Load JSON data from the file
            task.clear()#Avoid duplication
            task.extend(data)#Add the loaded data into the task list 
    except FileNotFoundError:#If there is not any files
        print("No saved tasks found.Starting fresh.")
        pass
    except json.JSONDecodeError:#If the file contains corrupted or invalid JSON
        print("Invalid format in saved tasks file! New task list will be started.")
        pass
    except Exception as e:#Catch and display unexpected errors
        print("Failed to load tasks! Reason: ",e)
        pass
                
#Main program
if __name__ == "__main__":

    load_tasks_from_json()#Load task from the file to remind previous task list when the program starts

    while True: #Display the main menu in task manager
        print("""
               Task Manager Menu

                1. Add Task
                2. View Task
                3. Update Task
                4. Delete Task
                5. Exit
                """)
        try:
            #Get the choice of user
            choice=int(input("               Enter Your Choice : "))
        except ValueError:
            print("""
Invalid input! Please enter an integer.""")
            continue

        #Check the users choice and do relevent parts
        if choice == 1:
            add_task()
        elif choice == 2:
            view_task()
        elif choice == 3:
            update_task()
        elif choice == 4:
            delete_task()
        elif choice == 5:
            print("""
           Exiting from task manager.....
                  """)
            break
        else:
            print("""
Choice is invalid! Enter one of 1 to 5 choices.""")
