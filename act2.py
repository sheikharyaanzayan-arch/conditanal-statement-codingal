print("welcome to the even and odd cheaker game")

name = input("enter ur name: ")
n = int(input("hi " + name + "! Enter a number: "))

if n % 2 == 0:
    print(n, "even number")
else:
    print(n, "is an ODD number")