import os
import json







class Task:
    def __init__(self,context):
        self.context = context
        self.completed = False




    def mark_complete(self):
        self.completed = True



    def mark_incomplete(self):
        self.completed = False


    def __str__(self):
        status = "[#]" if self.completed else "[ ]"
        return f"{status} {self.context}"
    



class ToDoList:
    def __init__(self, filename = "tasks.json"):
        self.tasks = []
        self.filename = filename
        self.loading_from_file()


    def adding_task(self, context):
        task = Task(context)
        self.tasks.append(task)
        print(f"added: {context}")

    def viewing_task(self):
        if not self.tasks:
            print("\nNo tasks yet")
            return
        
        print("\n" +  "="*40)
        for i, task in enumerate(self.tasks):
            print(f"{i+1}. {task}")
        print("="*40)

    def mark_done(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].mark_complete()
            print(f"Marked as complete: {self.tasks[index].context}")
        else:
            print("Invalid task number!")


    def deleting_task(self, index):
        if 0 <= index < len(self.tasks):
            removed = self.tasks.pop(index)
            print(f"Deleted: {removed.context}")
        else:
            print("Invalid task number!")

    def saving_to_file(self):

        data = []
        for task in self.tasks:
            data.append({
                "context": task.context,
                "completed": task.completed
            })

        with open(self.filename, "w") as file:
            json.dump(data, file, indent= 4)
        print("task saved successfuly")



    def loading_from_file(self):
        if not os.path.exists(self.filename):
            return
        
        try:
            with open(self.filename, "r") as file:
                data = json.load(file)

            self.tasks = []
            for item in data:
                task = Task(item["context"])
                if item["completed"]:
                    task.mark_complete()
                self.tasks.append(task)
            print("Tasks loaded from file!")
        except:
            print("Error loading file. Starting fresh.")


        
            
   

class Main():
    '''this is where the main menu starts'''
    def __init__(self):
        self.todo = ToDoList() 
    
    def run(self):
        while True:

            print("\n" + "="*40)
            print("TO DO LIST")
            print("welcome, please select what you are planning on doing.\t")
            print("1.view List")
            print("2.add task")
            print("3.mark a task as done")
            print("4.remove task")
            print("5.exit")
            print("="*40)


            choice = input("choose what to do(1-5)")

            if choice == "1":
                self.todo.viewing_task()

            elif choice == "2":
                context = input("enter task context: ")
                if context.strip():
                    self.todo.adding_task(context)
                else:
                    print("task cannot be empty")

            elif choice == "3":
                self.todo.viewing_task()
                if self.todo.tasks:
                    try:
                        num = int(input("enter a task's number to mark complete:" ))
                        self.todo.mark_done(num - 1)
                    except ValueError:
                        print("please enter a valid number")

            elif choice == "4":
                self.todo.viewing_task()
                if self.todo.tasks:
                    try:
                        num = int(input("Enter task number to delete: "))
                        self.todo.deleting_task(num - 1)
                    except ValueError:
                        print("Please enter a valid number!")

            elif choice == "5":
                self.todo.saving_to_file()
                print("Goodbye!")
                break
            
            else:
                print("Invalid choice! Please enter 1-5.")


if __name__ == "__main__":
    app = Main()
    app.run()            


                












