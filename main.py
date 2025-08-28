import random 
n= random.randint(1,100)

a=1
guess =1
while a!=n:
    a= int(input("guess a number :"))
    if(a>n):
        print("lower no. please")
    elif(a<n):
        print("higher no. please")
    guess+=1

print(f"you guessed it is {n} right in {guess} attempts")