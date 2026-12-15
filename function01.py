def add(a, b):
    sum = a + b
    return sum

result = add(10,20)
print(result)

def add_mul(choice, *args):
    if choice == "add":
        result = 0
        for i in args:
            result = result + i
    elif choice == "mul":
        result = 1
        for i in args:
            result = result * i
    return result

result = add_mul("add", 1,3,5,7,9)
print(result)
result = add_mul("mul", 10,20,30)
print(result)

