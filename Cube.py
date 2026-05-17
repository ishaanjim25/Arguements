def cube(n):
    return n*n*n
def div(num):
    if num % 3==0:
        print("Cube of ",num,"is:")
        return cube(num)
    else:
        return "Not divisible by 3"
    
number=int(input("Enter number: "))
print(div(number))

