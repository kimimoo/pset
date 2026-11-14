text=input()
newtext=""
for i in text:
    if i.islower()==True:
        print(i,end="")
    elif i.isupper()==True:
        i=i.lower()
        print(f"_{i}",end="")
    