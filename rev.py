n=int(input("enter a number:"))
t=n
rev=0
while t>0:
    d=t%10
    rev=rev*10+d
    t//=10
print("Reverse order of" ,n,"is",rev)