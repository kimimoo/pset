def main():
    plate=input()
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    character=list(s)
    if len(s)>6 or len(s)<2:
            return(False)
    if character[0].isalpha()==False or character[1].isalpha()==False:
        return(False)
    for i in range(2,len(s)):
        if s[i].isdigit()==True:
            if s[i]=="0":
                return(False)
            if s[i:].isdigit()==False:
                return(False)
            else:
                break
    if s.isalnum()==False:
        return(False)
    else:
        return(True)
main()
