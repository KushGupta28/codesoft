import json

class TODO:
    def __init__(self):
        try:
            with open("todos.json",'r') as file:
                self.todos = json.load(file)
        except FileNotFoundError:
            self.todos = []
            with open('todos.json','w') as file:
                json.dump(self.todos,file)
    
    def add(self):
        try:
            item = input("Enter the todo: ")
            self.todos.append(item)
            with open('todos.json','w') as file:
                json.dump(self.todos,file)
            print("Todo added!")
        except:
            print("Something went wrong!")
    
    def display_todo(self):
        try:
            if len(self.todos) == 0:
                print("Todo is empity")
                return
            for i in range(len(self.todos)):
                print(f"{i+1}. {self.todos[i]}\n")
        except:
            print("Something went wrong!")
    
    def remove(self):
        try:
            self.display_todo()
            i = int(input("Enter the number you want to remove "))
            if i > len(self.todos) or i<0:
                print("invalid input")
                return
            self.todos.remove(self.todos[i-1])
            with open('todos.json','w') as file:
                json.dump(self.todos,file)
            print("Removed!")
        except:
            print("Something Went wrong")

todo = TODO()

print("Select options")
print("1. save")
print("2. display")
print("3. remove")

while True:
    i = int(input("Enter the number: "))
    if i == 1:
        todo.add()
    if i == 2:
        todo.display_todo()
    if i == 3:
        todo.remove()