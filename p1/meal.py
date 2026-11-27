def main():
    time=input()
    num=convert(time)
    if 7<=num<=8:
        print("breakfast time")
    elif 12<=num<=13:
        print("lunch time")
    elif 18<=num<=19:
        print("dinner time")
    else:
        return

def convert(time):
    hour,minute=time.split(":")
    minute=float(minute)/60
    num=float(hour)+minute
    return(num)

if __name__=="__main__":
    main()
