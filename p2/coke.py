num=50

while True:
    coin=int(input())
    if num-coin>0:
        num-=coin
        print(f"Amount due: {num}")
    elif num-coin<0:
        num-=coin
        print(f"Change owed: {abs(num)}")
        break
    else:
        print("Change owed: 0")
        break

