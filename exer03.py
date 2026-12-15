
#1
def is_odd(number):
    if number % 2 == 1:
        return True
    else:
        return False
print(is_odd(3))

#2
def avg_numbers(*args):
    result = 0
    for i in args:
        result += i
    return result / len(args)
print(avg_numbers(1,2))
print(avg_numbers(1,2,3,4,5))

#3
input1 = input("첫 번째 숫자를 입력하세요:")
input2 = input("두 번째 숫자를 입력하세요:")

total = int(input1) + int(input2)
print("두 수의 합은 %s입니다" % total)

#4 3

#5
f1 = open("test.txt","w")
f1.write("Life is too short")
f1.close()

f2 = open("test.txt","r")
data = f2.read()
print(data)
f2.close()

#6
user_input = input("저장할 내용을 입력하세요:")
f = open('test.txt', 'a', encoding='utf-8')
f.write(user_input)
f.write('\n')
f.close()
#7
f = open('test.txt', 'r')
body = f.read()
f.close()
body = body.replace("java", "python")
f = open('test.txt', 'w')
f.write(body)
f.close()
#8


