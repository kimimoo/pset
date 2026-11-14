text=input()
mylist=text.split()
first_word=mylist[0]
if first_word=="hello":
    print("0$")
elif first_word.startswith("h")==True:
    print("20$")
else:
    print("100$")