text=input()
vowels=["A","a","E","e","O","o","U","u","I","i"]
result=""

for i in text:
    if i in vowels:
        result+=""
    else:
        result+=i

print(result)