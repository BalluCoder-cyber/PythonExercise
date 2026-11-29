#Functions
# def avg():
#     a = int(input("enter your number :"))
#     b = int(input("enter your number :"))
#     c = int(input("enter your number :"))
#     average = a+b+c / 3
#     print(average)
#     print("THANKS...")

# avg()    

#Greeting...
# def greet():
#     name = input("Enter you name : ")
#     print(f"Good Morning {name}")
# greet()    

# def greet(name,thank):
#     print(f"Good Morning {name} {thank}")
# greet("Ballu","thank_You")    

#Recursion
#factorial by recursion...
def fact(n):
    if(n==1):
      return 1 
    return n*fact(n-1)

a = fact(5)
print(a)