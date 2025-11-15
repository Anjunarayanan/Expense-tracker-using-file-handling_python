# Expense tracker using file handling 
while True:

    try:
        print("EXPENSE TRACKER")
        l = ["1:ADD", "2:TOTAL", "3:VIEW", "4:EXIT"]
        print(l)
        x = int(input("ENTER YOUR CHOICE:"))
        if x == 1:
            a = input("Expense:")
            b = float(input("Amount:"))
            c = input("Date:")
            f = open("exp.txt", "a")
            f.write(f'{a} {b} {c}\n')
            f.close()
        elif x == 2:
            f = open("exp.txt", "r")
            t = 0
            for i in f:
                y = i.split()
                print(y[1])
                t = t + float(y[1])

            print("The total expenses is", t)
            f.close()
        elif x == 3:
            v = ["1:FULL LIST", "2:EXPENSE", "3:AMOUNT", "4:DATE"]
            print(v)
            q = int(input("ENTER YOUR CHOICE:"))
            if q == 1:
                f = open("exp.txt", "r")
                print(f.read())
                f.close()
            if q == 2:
                f = open("exp.txt", "r")
                for i in f:
                    x = i.split()
                    print(x[0])
                f.close()
            if q == 3:
                f = open("exp.txt", "r")
                for i in f:
                    x = i.split()
                    print(x[1])
                f.close()
            if q == 4:
                f = open("exp.txt", "r")
                for i in f:
                    x = i.split()
                    print(x[2])
                f.close()
        elif x == 4:
            print("EXITING")
            break

        else:
            print("INVALID INPUT")
    except:
        print("Error....Enter a valid amount")
