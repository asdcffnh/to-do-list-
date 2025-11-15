import array as arr
tasks = []

if __name__ == "__task__":
    print("welcome")

while True:
    print("/n")
    print("select one")
    print("-------------------------")
    print("1. add new task")

    print("2.delete task")
    print("3.list tasks")
    print("4.quit")

    choice = input(str())

    if(choice == str(1)):
        tasks.append(input(int))
    elif(choice == str(2)):
        tasks.remove(input(int))
    elif(choice == str(3)):
        print(tasks)
    elif(choice == str(4)):
        break
    else:
        print("try again idiot")
print("see ya")