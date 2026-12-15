f = open("text2.txt","r", encoding="utf-8")
#r은 읽기 전용모드
data = f.read()

print(data)

f.close()

f = open("text2.txt","r", encoding="utf-8")

line1 = f.readline() #readline() 한줄씩 가르치는 줄이 변경
print(line1)

line2 = f.readline()
print(line2)

line3 = f.readline()
print(line3)

f.close()

f = open("text2.txt","r", encoding="utf-8")
data = f.readline()
#한줄씩 가져와서 한줄당 요소 1개로 하는 리스트로 반환
print(data)
f.close()



# f.close() 반드시 해줘야 함->with문 파일 불러오기-> 파일 닫기 불필요
with open("test5.txt","r", encoding="utf-8") as f:
    data = f.readlines()
print(data)

with open("test3.txt","w", encoding="utf-8") as f:
    f.write("hello world")
