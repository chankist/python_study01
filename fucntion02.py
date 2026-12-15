def add(a,b):
    return a+b

result = add(10,20)
print(result)

def print_number(*args):#인수의 갯수가 정해져 잇찌 않은 경우
    print(args[1])

#args -> 입력된 인수들을 tuple
print_number(10,20,30, 100)

def sum(*args):
    sum = 0
    for i in args:
        sum += i
    return sum

result = sum(10,20,30)
print(result)
result = sum(10,20,30,40,50)
print(result)

def intro(name, *args):
    print(name)
    sum = 0
    for i in args:
        sum += i
        print(f"총점수: {sum} 점")

intro("홍길동", 80,30,100)
intro("김유신", 70,60)

#**kwargs -> 입력된 인수들을 딕셔너리로 만들어 줌
def intro_print(**kwargs):
    print(kwargs)

intro_print(name="홍길동", score=80)

def add_mul(a,b):
    return a+b, a*b

print(add_mul(10,20))#2개 이상의 리턴값도 가능 -> 튜플타입으로 반환!!

