#Author: Yahani Chalakshana Abeywickrama Dissanayake
#Date: 18th of April 2025
#Purpose: This program is a personal task manager with a graphical interface that allows users to filter, sort, and manage tasks with persistent storage using a JSON file

import json #For reading from and writing to JSON files
import tkinter as tk #GUI library in python
from tkinter import ttk, messagebox #Themed widgets from tkinter and popup alert boxes to the user
from datetime import datetime #Managing date and time formatting

#A global list to hold all task objects
tasks = []

#Task class

class Task:
    #A class to represent a task with a name, description, priority and due date
    def __init__(self, name, description, priority, due_date):
        self.name = name
        self.description = description
        self.priority = priority
        self.due_date = due_date

    def to_dict(self):
        #Convert the task into a dictionary for easy JSON serialization
        return {
            "name": self.name,
            "description": self.description,
            "priority": self.priority,
            "due_date": self.due_date
        }

#Task Manager Class
    
class TaskManager:
    #Handles loading,saving,filtering and sorting tasks from a JSON file
    
    def __init__(self, json_file='task.json'):
        self.json_file = json_file #JSON file to store tasks
        self.tasks = [] #List of taskobjects
        self.load_tasks_from_json() #Load existing tasks from file

    def load_tasks_from_json(self):
        #Load tasks from a JSON file into memory
        try:
            with open(self.json_file, 'r') as file:
                data = json.load(file)
                #Reconstruct task objects from loaded data 
                self.tasks = [Task(**task) for task in data]
        except (FileNotFoundError, json.JSONDecodeError):
            #If file odes not exist or is corrupted, start with an empty list
            self.tasks = []

    def save_tasks_to_json(self):#Save the list of tasks to a JSON file
        try:
            with open(self.json_file, 'w') as file:
                #Covert each task to a dictionary and write to file
                json.dump([task.to_dict() for task in self.tasks], file, indent=4)
        except Exception as e:
            #display an error message if saving fails
            messagebox.showerror("Save Error", f"Failed to save tasks: {e}")

    def get_filtered_tasks(self, name_filter=None, priority_filter=None, due_date_filter=None):
        filtered = self.tasks #Start with all tasks
        if name_filter:#Filter by task name
            filtered = [t for t in filtered if name_filter.lower() in t.name.lower()]
        if priority_filter:#Filter by exact priority match
            filtered = [t for t in filtered if priority_filter.lower() == t.priority.lower()]
        if due_date_filter:#Filter by exact due date
            filtered = [t for t in filtered if due_date_filter == t.due_date]
        return filtered

    def sort_tasks(self, sort_key='name'):
        #Sort tasks based on the specified attribute key
        return sorted(self.tasks, key=lambda t: getattr(t, sort_key))

#GUI Class
    
class TaskManagerGUI:
    #Graphical interface that allows users to view, filter and sort tasks
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Task Manager")#Window title
        self.task_manager = TaskManager()#Create task manager instance
        self.setup_gui()#Set up the GUI layout and widgets

    def setup_gui(self):#Create and arrange the GUI widgets

        #Filter Section
        filter_frame = tk.Frame(self.root)
        filter_frame.pack(pady=10)

        #Task name filter input
        tk.Label(filter_frame, text="Task Name:").grid(row=0, column=0)
        self.name_filter = tk.Entry(filter_frame)
        self.name_filter.grid(row=0, column=1)

        #Priority filter using a dropdown menu
        tk.Label(filter_frame, text="Priority:").grid(row=0, column=2)
        self.priority_filter = ttk.Combobox(filter_frame, values=["", "low", "medium", "high"])
        self.priority_filter.grid(row=0, column=3)

        #Due date filter input
        tk.Label(filter_frame, text="Due Date (YYYY-MM-DD):").grid(row=0, column=4)
        self.due_date_filter = tk.Entry(filter_frame)
        self.due_date_filter.grid(row=0, column=5)

        #Filter button to apply filters
        tk.Button(filter_frame, text="Filter", command=self.apply_filter).grid(row=0, column=6, padx=10)

        #Treeview Table Section

        #Create a treeview table to display tasks in rows
        self.tree = ttk.Treeview(self.root, columns=("Name", "Description", "Priority", "Due Date"), show="headings")

        #Define heading with clickable sorting
        self.tree.heading("Name", text="Name", command=lambda: self.sort_tasks("name"))
        self.tree.heading("Description", text="Description", command=lambda: self.sort_tasks("description"))
        self.tree.heading("Priority", text="Priority", command=lambda: self.sort_tasks("priority"))
        self.tree.heading("Due Date", text="Due Date", command=lambda: self.sort_tasks("due_date"))

        #Auto expand the treeview area
        self.tree.pack(pady=10, fill=tk.BOTH, expand=True)

        #Load and show all tasks initially
        self.populate_tree(self.task_manager.tasks)

    def populate_tree(self, task_list):#Clear the tree and repopulate it with a new list of tasks
        #clear existing rows
        for row in self.tree.get_children():
            self.tree.delete(row)
        #Insert each task as a row in the area
        for task in task_list:
            self.tree.insert("", "end", values=(task.name, task.description, task.priority, task.due_date))

    def apply_filter(self):#Filter tasks based on user input in the filter fields
        name = self.name_filter.get()
        priority = self.priority_filter.get()
        due_date = self.due_date_filter.get()

        #Get filtered task list and display it
        filtered_tasks = self.task_manager.get_filtered_tasks(name, priority, due_date)
        self.populate_tree(filtered_tasks)

    def sort_tasks(self, key):
        #sort the tasks when the user clicks a column header
        sorted_tasks = self.task_manager.sort_tasks(key)
        self.populate_tree(sorted_tasks)

#Program entry point

if __name__ == "__main__":
    root = tk.Tk() #Create the main window
    root.geometry("1000x500") #Set the window size
    app = TaskManagerGUI(root) #Create and run the GUI app
    root.mainloop() #Start the event loop
