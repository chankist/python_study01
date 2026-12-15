a=[10,20,30,40,50]

#a 리스트의 각 요소에 3을 곱한 결과를 result 리스트에 저장하시오
result = []
for number in a:
    result.append(number * 3)
print(result)

#리스트 컴프리현션  list comprehension
#[표현식 for 변수  in 반복가능한 객체(리스트, 튜플, 문자열)]
#[number * 3 for number in a]
result = [number * 3 for number in a]
print(result)

list01 = [1,2,3,4,5]
#list01 리스트에서 짝수에만 3을 곱하여 result 리스트에 저장하시오
result = []
for number in list01:
    if number % 2 == 0:
        result.append(number * 3)
print(result)

#리스트 컴프리헨견으로 변환
result = [number * 3 for number in list01 if number % 2 == 0]
print(result)

numbers = [ i*2 for i in range(1,11) ]
print(numbers)

numbers2 = [ i*2 for i in range(1,11) if i % 2 == 0 ]
print(numbers2)

#문자열 words 리스트에서 문자열의 길이가 3이상인 단어만 result 리스트에 저장하시오
# 컴프리헨션으로 만들기
words = ["apple", "banana", "cherry", "hi", "hello", "world"]

result = [word for word in words if len(word) >=3]
print(result)


for index, word in enumerate (words):
    print(word)
    print(index)

