import random
import itertools

ran1 = random.random() #0.0~1.0 사이의 숫자가 랜덤으로 반환
print(ran1)
ran2 = random.randint(1,6) #1~6 정수값 랜덤으로 반환
print(ran2)

list01 = [10,20,30,40]
print(random.choice(list01))#list01 원소 중에서 랜덤으로 반환

print(random.sample(list01, 3))
#리스트 내의 원소 중에서 랜덤으로 선택해서 K개 만큼 선택해서 리스트로 반환

students = ["한민서", "황지민", "이영철", "이광수", "김승민"]
snacks = ["사탕", "초콜릿", "젤리"]

#유치원생 5명에게 간식을 나누어 주는 코드
result = itertools.zip_longest(students, snacks, fillvalue="새우깡")
print(list(result))

result1 = itertools.permutations([10,20,30],2)
print(list(result1))
result2 = itertools.combinations(range(1,46),6)
print(len(list(result2)))
