#hello world

#a="hello world"
#print(a)

#odd or even
#for i in range(5):
# b=int(input("enter a number:"))
# if b%2==0:
#    print("even")
 #else:
#    print("odd")


#eligble to vote
#age = int(input("Enter the age: "))
#for i in range(3):
#    age = int(input("Enter the age: "))
#    if age >= 18:
#        print("Eligible to vote")
#    else:
#        print("Not eligible to vote")


e = 0

# Using a for loop to iterate from 1 to 100
#for i in range(1, 101):
    # Checking if the number is even
#    if i % 2 == 0:
        # Incrementing the count of even numbers
#        e += 1

# Printing the count of even numbers from 1 to 100
#print("The count of even numbers from 1 to 100 is:", e)

#swaptwo numbers

#a=5
#b=10

#a,b=b,a
#print("a=",a)
#print("b=",b)


#prime number


#n=int(input("enter prime number;"))
n=int(input("enter prime number;"))

a=1
for i in range(a,n+1):
     if a%i==0:
        print("prime")
        break
     else:
        print("not prime")


#factorial
n=int (input ("Enter the value:"))
c=1
for i in range(1,n+1):
    c=c*i
print("factorial:",c)


#leap year

#y=int(input("enter the year:"))
for i in range(3):
    y = int(input("enter the year:"))
    if y%4==0:
         print("leap year")

    else:
         print("not leap year")



#fibonacci
n=int(input("Enter the number :" ))
def fibonacci(n):
    for i in range(n):
        a=0
        b=1
    print(a,end="")
    a,b=b,a+b

fibonacci(n)


