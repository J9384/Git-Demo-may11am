#n=int(input("enter number:"))
#a,b=0,1
#for i in range(n):
 #   print(a,end="")
 #   break
  #  a,b=b,a+b


def fibonacci(n):
    a,b=0,1
    for i in range(n):
        print(a,end="")
        a,b=b,a+b

num=int(input("enter number terms:"))

fibonacci(num)