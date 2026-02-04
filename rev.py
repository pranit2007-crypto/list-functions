lst = list(input("Enter list"))
while True:
    print("ENter 1 for display list")
    print("Enter 2 fro adding 1/more element")
    print("Enter 3 for displaying list in ascending/desc ordr")
    print("Enter 4 for Max/Min element")
    print("Enter 5 to exit")
    ch = int(input("Enter choice"))
    if ch == 1:
        print(lst)
    if ch == 2:
        print("Enter 1 for adding only one element")
        print("ENter 2 for adding multiple elements")
        choice = int(input("Enter choice"))
        if choice == 1:
            a = int(input("ENter element to be added"))
            lst.append(a)
            print(lst)
        if choice == 2:
            a = list(input("Enter list"))
            lst.extend(a)
            print(lst)
    if ch == 3:
        print("Enter 1 for ascending order")
        print("ENter 2 for descending order")
        choice = int(input("ENter choice"))
        if choice == 1:
            print(lst)
            g = len(lst)
            for i in range (g):
                for j in range(0,g-i-1):
                    if lst[j]>lst[j+1]:
                        lst[j],lst[j+1]=lst[j+1],lst[j]
            print("The list is arranged in ascending order as",lst)
        if choice == 2:
            print(lst)
            g = len(lst)
            for i in range (g):
                for j in range(0,g-i-1):
                    if lst[j]<lst[j+1]:
                        lst[j],lst[j+1]=lst[j+1],lst[j]
            print("The list is arranged in descending order as",lst)
    if ch == 4:
        print("ENter 1 for max element")
        print("Enter 2 for min element")
        choice = int(input("Enter choice"))
        if choice == 1:
            print("The maximum element of the list is",max(lst))
        if choice == 2:
            print("The minimum element of the list is",min(lst))
    if ch == 5:
        print("EXIT!")
        break
