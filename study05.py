dic01 = {1:'a',2:'b',3:'c'}
print(dic01[1])

dic01[4] = 'd'#딕셔너리 내에 없는 key값으로 값을 지정하면 새로추가

print(dic01)

dic01["name"] = "홍길동"
print(dic01)

dic01["score"] = [90,80,70]

print(dic01)

#삭제
del dic01[2]
print(dic01)

dic01[1] = 100 #이미 존재하는 key값으로 value값을 지정하면 해당 value값 변경
print(dic01)

dic02 = {1:'a', 1:'b', 1:'c'}#key값이 같으면 마지막 key에 해당하는 value만 인정
print(dic02)

dic04 = {1:'a', 2:'b', 3:'c'}
print(dic04.keys())
#key만 모아서 dict_keys[] 객체 형태로 반환-> 리스트랑 비슷 -> 삽입, 삭제, 수정 불가
dic04.keys()

keylist = list(dic04.keys())#리스트로 변환
print(keylist)

print(list(dic04.values()))
print(dic04.items())

dic05 = {1:'a', 2:'b', 3:'c'}

if 1 in dic05: #key in 딕셔너리
    print("1이 존재합니다")
else:
    print("1이 존재하지 않습니다")

print(dic05.get(3))#key값으로 value 반환 받기
print(dic05.get(5))#key값으로 value 반환 받기->key값이 존재하지 않으면 none

#print(dic05[5])없어서 에러

