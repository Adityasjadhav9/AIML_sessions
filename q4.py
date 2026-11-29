list1= [1,2,3,4,5,6,7,8,9]
list1.extend([4,5])
print(list1)

using recursion
def factorial(n):
    if n == 0 or n == 1:     # base case
        return 1
    return n * factorial(n - 1)

num = int(input("Enter a number: "))
print("Factorial of", num, "is", factorial(num))


using loops

num = int(input("Enter a number: "))
fact = 1

for i in range(1, num + 1):
    fact *= i

print("Factorial of", num, "is", fact)
