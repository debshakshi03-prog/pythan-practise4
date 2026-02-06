numofwords=0
numofletter=0
numofdigit=0
n=input("enter the text")
for x in n:
    if x>='a' and x<='z':
        numofletter=numofletter+1
    elif x>='0' and x<='9':
         numofdigit=numofdigit+1
    elif x==" " :
        numofwords=numofwords+1
print(numofwords+1)
print(numofletter)
print(numofdigit)

