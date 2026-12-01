# You can remove 'pass' if you written code in the function
# Every exercise must use exception handling: try / except


# Exercise 1
def ReadFile(FileName):
    # Write your code here
    try:
        file = open(FileName,"r")
        t=file.read()
        file.close()
        return t
    except FileNotFoundError:
        print("File not found")
        return False
    pass


# Exercise 2
def ReadNumber(FileName):
    # Write your code here
    try:
        f=open(FileName,"r")
        l=f.readline().strip()
        f.close()
        n=int(l)
        return n
    except FileNotFoundError:
        print("File not found")
        return False
    except ValueError:
        print("Not a number")
        return False
    pass


# Exercise 3
def SaveMessage(FileName, Message):
    # Write your code here
    try:
        f=open(FileName,"w")
        f.write(Message)
        f.close()
        return True
    except OSError:
        print("Cannot save")
        return False
    pass

# Exercise 4
def TotalOfFile(FileName):
    # Write your code here
    try:
        f=open(FileName,"r")
        t=0
        for l in f:
            try:
                t=t+int(l.strip())
            except ValueError:
                pass
        f.close()
        return t
    except FileNotFoundError:
        print("File not found")
        return -1
    pass
