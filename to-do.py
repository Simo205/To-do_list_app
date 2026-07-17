import tkinter
To_do=[]
#----lire tasks siii -----#
def load_Task():
    global To_do
    
    try:
        with open("task.txt","r") as f:
             To_do = f.read().splitlines()
    except FileNotFoundError:
        To_do=[]           
        
#-----Creer fichier------#
def save_task():
    with open("task.txt", "w") as f: 
        for task in To_do:
            f.write(task + "\n")             
#--1.add Task----------------#
def add_Task():
    Task=input("\n 📝 Entrer Votre Task  :  ")
    To_do.append(Task)
    save_task()
    print(f"\n ✅ Task Ajoutée: {Task}")
    
#--2.remove Task----------------#
def remove_Task():
    task_index=int(input("\n 🗑️ Entrer Nemuro de Task :  "))
    remove=To_do.pop(task_index - 1)
    save_task()
    print(f"\n ❌ Task removed {remove}")

#--3.View List Task----------------#
def View_List_Task():
    print("\n 📋 Les Tasks:")
    if not To_do:
        print("\n ⚠️ Aucune Task Dans la list ")
    for i, task in enumerate(To_do, start=1):
        print(f"\n🔹 {i}. {task}")
      
#------END------------------#
def menu():
    load_Task()
    while True:
        print("**** 📌 Main Menu ****")
        print("\n 1️⃣ Add Task")
        print("\n 2️⃣ Remove Task")
        print("\n 3️⃣ View List Task")
        print("\n 4️⃣ Exit")
        print("\n****  -----  ****")
        
        choice=input("👉 Entrer Nemuro de 1-4 de Task :")
        if choice == "1" :
            add_Task()
        elif choice == "2" :
            remove_Task()
        elif choice == "3" :
            View_List_Task()
        elif choice == "4" :
            print("\n Close !")
            break
        else :
            print("❌ choice NoN-Valid ")
            
       
menu()