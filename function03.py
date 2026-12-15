def double1(a):
    return a*2

result = double1(10)
print(result)

double2 = lambda a : a*2
print(double2(10))

square = lambda a: a**2
print(square(10))

max_number = lambda a,b: a if a > b else b
print(max_number(10,20))

def max_number2(a,b):
    if a > b:
        return a
    else:
        return b

text_len = lambda text:len(text)
print(text_len('hello'))

def check_num(number):
    if number % 2 ==0:
        return "짝수"
    else:
        return "홀수"

check_num2 = lambda number:"짝수" if number % 2 == 0 else "홀수"

print(check_num2(10))