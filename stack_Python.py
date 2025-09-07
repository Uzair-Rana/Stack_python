

l = []
while True:
    c = int(input('''
        1 for push element
        2 for pop element
        3 for peak element
        4 for display stack
        5 for exit
        '''))
    if c == 1:
        n = input("enter the value: ")
        l.append(n)
        print(l)
    elif c == 2:
        if len(l) == 0:
            print("List in empty")
        else:
            p = l.pop()
            print(p)
            print(l)
    elif c == 3:
        if len(l) == 0:
            print("List in empty")
        else:
            print(l[-1])
            print(l)
    elif c == 4:
        if len(l) == 0:
            print("List is empty")
        else:
            print("display stacck", l)
else:
    print("you entered an invalid option")
11
