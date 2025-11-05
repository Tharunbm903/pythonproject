def todo_list():
    print("welcom to the my todolist")
    tasks = []
    while True:
        print("todo list:")
        print("1.add task")
        print("2.view task")
        print("3.delet task")
        print("4.exite")
    
        choice=input("enter the number of choice(1-4)")
        if choice=="1":
            task=input("enter the taks:")
            tasks.append(task)
            print("taks is added")
        elif choice=="2":
            if not tasks:
                print("there is no task")
            else:
                for i,task in enumerate(tasks,start=1):
                    print(f"{i}.{task}")
        elif choice=="3":
            if not tasks:
                print("there i no delet a taks")
            else:
                for i,task in enumerate(tasks,star=1):
                     print(f"{i}.{task}")
                t=int(input("enter the delet the task"))
                if 1<=t <= len(tasks):
                    remove=tasks.pop(t-1)
                    print(f"delete:{remove}")
                else:
                    print("invalid pls try again:")
        elif choice=="4":
            print("thak for using this:")
            break
        print("invalid enter the taks of(1-4)")

todo_list()


        





            
            
    
    
    
    