a = [1, 2, 3, ['a', 'b', 'c']]

print(a[3][1])

b = [1,2,3]

print([b] * 3)

print(len(b))

b[1] = 20
print(b)

del b[1]#인덱스 1의 원소값 삭제
print(b)

#리스트 원소를 새로 추가[
b.append(100)#리스트의 맨 뒤 순서에 새로운 원소가 추가
print(b)

b.append([20,30])
print(b)

list01 = [ 3,56,30,10,22]
list01.sort()#오름차순 정렬 -> 원본이 수정됨
print(list01)

list02 = ['kor', 'jap', 'chn', 'usa']
list02.sort()#알파벳 순으로 오름차순 정렬
print(list02)

list01.sort(reverse=True)#내림차순 정렬
print(list01)

list03 = [20,30,70,40]
list03.reverse()#리스트의 순서 뒤집기
print(list03)

list04 = [10,40,50,80, 40]
#해당 값을 리스트내에서 찾아서 인덱스를 반환 -> 없으면 오류발생
print(list04.index(40))
list04.insert(2,30)#원하는 위치에 원하는 값을 추가 ->원하는 위치의 인덱스 사용
print(list04)
list04.remove(40)#값으로 지우기
print(list04)

list05 = [10,40,50,80, 40]
print(list05.pop())#리스트의 제일 마지막 요소를 꺼냄고 해당 요소가 삭제
print(list05.pop(2))#리스트의 인덱스 2인 요소를 꺼내고 해당 요소가 삭제
print(list05)

list06 = [10,40,50,80, 40]
print(list06.count(40))#리스트 내에 40이 몇개 있는지 샘

list07 = [1,2,3]
list07.extend([10,20])#리스트 확장 ->인수로 리스트만 들어올수 있음
print(list07)

tuple01 = (1,2,3)#최초 선언후 요소값 변경 불가