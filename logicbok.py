while True:
    print("welcome to the pattern generator and number analyze")
    print("select an option")
    print("1. ringht angle is tringle")
    print("2. pyramid")
    print("3. left anglr tringle")
    print("4. analyze a  number ")
    print("5. exit")
    choise = int(input("enter your choise :")) 
    if choise==1:
        rows = int(input("enter the number of rows :"))
        print("1. ringht angle is tringle") 
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print("*", end=" ")
            print()
    elif choise ==2:
     rows = int(input("enter the number of rows :"))
    if rows <= 0:
            print("invaild choice")
            continue
            print("2. pyramid")
            for i in range(rows):
                for space in range(rows - i - 1):
                    print("*", end=" ")
                for j in range(2 * i - 1):
                    print("*", end=" ")
            print()


    
