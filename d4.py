# to get number hallow triangle
n = int(input())
for i in range(1,n+1):
    if i == 1 or i ==n:
        str1=""
        for j in range(1,i+1):
            str1+=str(j)+" "
        print(" "*(n-1) +str1)
    else:
        str2=""
        for k in range(1,i+1):
            if k==1 or k==i:
                str2+=str(k)+" "
            else:
                str2+=" "+" "
        print(" "*(n-1)+str2)

# function declaration and calling
def greet(name):
    print("Hello",name)
name = input()
greet(name)

def greet(name,age):
    print("Hello",name,"Iam",age,"Years Old")
name = input()
age = int(input())
greet(name,age)

#named arguements
# assume name=arg1, age=arg2
def greet(arg1,arg2):
    print("Hello",arg1,"Iam",arg2,"Years Old")
name = input()
age = int(input())
greet(arg1=name,arg2=age)

# to check whether given no is amstrong no
n=str(input())
s = 0
power = len(n)
for i in n:
    s += int(i)**power
if s ==int(n):
    print("is amstrong")
else:
    print("not amstrong")
    
# to check whether given no is perfect number
n = int(input("Enter a number: "))
s = 0
for i in range(1, n):
    if n % i == 0:
        s += i
if s == n:
    print("is perfect")
else:
    print("not perfect") 
    
# to check whether given no is prime
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

num = int(input("Enter a number: "))
if is_prime(num):
    print("is prime")
else:
    print("not prime")  #is prime

