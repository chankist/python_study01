#내장 함수->import 필요 없음

#절대값 함수
print(abs(-100))

#all(리스트)
list01 = [10,20,30]
print(all(list01)) #true
#리스트의 원소 모두가 true->true
list02 = [10,20,30,0]
print(all(list02)) #false
#리스트의 원소 하나라도 false->false
list03 = []
print(all(list03))

#any(리스트)
print(any(list01))#true
print(any(list02))#true->원소 하나라도 true->true

list04 = [0,0,0,0]
print(any(list04)) #모두 false->false

#chr(유니코드(아스키 코드)
print(chr(65))# A출력
print(chr(97))# a출력
print(chr(44032))# 가 출력

#divmod(a,b) ->몫과 나머지를 튜플로 반환
print(divmod(20,3)) #(6,2)

#enumerate - >인덱스 값을 포함하는 객체 반환
for i, num in enumerate([10,20,30,40]):
    print(i)
    print(num)

#eval(문자열)
print(eval("10+20"))#문자열 계산식을 실제 숫자 계산식으로 실행해주는 함수

#filter(f, iterable)
def positive(x):
    return x>0 #true 또는 false를 반환

print(positive(10))

list05=[5,-3,0,10,-7]
print(list(filter(positive,list05)))
print(list(filter(lambda x:x>0,list05)))

#hex(n)
print(hex(55)) #16진수로 변환

#id() ->메모리의 실제 저장된 주소가 반환
print(id(list05))

int(10) #내장 함수 정수로 형변환

#isinstance(object, class)
class Person:
    pass
p1 = Person()
print(isinstance(p1, Person))
#P1 객체(인스턴스)는 Person 클래스로 만든 객체가 맞으므로 true가 출력

len(list05) #리스트의 원소의 객수(리스트의 길이) 반환

list((1,2,3)) # 리스트 자료구조로 형변환

#map(함수, iterable)
def two(number):
    return number*2
print(two(5))#10이 반환

list06 = [10,20,30,40]
# 리스내의 모든 원소를 two 함수에 넣어서 리스트로 반환 -> [20,40,60,80]
print(list(map(two, list06)))
print(list(map(lambda x:x*2,list06)))

#max(iterable)
print(max(list06))
print(min(list06))
print(max("korea"))

#oct 8진수 변환
print(oct(33))

#chr의 반대 ->  아스키코드(유니코드) 값을 출력
print(ord("A"))

#pow(x,y)
print(pow(10,2))#10의 2승

print(list(range(1,20,2)))#1부터 20까지 2씩 띄어서 출력해라

#round(number)->반올림
print(round(10.3)) # 10
print(round(10.7)) # 11

#10.8 ->1의 의미는 소수 첫째자리까지 출력해라 -> 소수 둘째 자리 반올림
print(round(10.7531, 1))

list07 = [10,5,90,8,0]
# list07.sort()#원본 오름차순 정렬 상태로 변경
# print(list07)
list07sorted = sorted(list07)
print(sorted(list07)) #원본이 변경 안됨
print(list07)

print(str(100))# string x -> 문자열 변환

print(sum([10,20,30,40]))

print(tuple([1,2,3]))# tuple로 변환

print(type(list07))

print(list(zip([1,2,3, 4], [10,20,30])))
# 동일한 갯수로 이루어진 데이터들을 묶어서 반환 함수

