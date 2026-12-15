#1번
kor =85
eng = 75
math = 55
print((kor+eng+math)/3)

#2번
a = 13
if(a%2 == 0):
    print("짝수입니다.")
else:
    print("홀수입니다.")

#3번
pin = "881120-1068234"
print(pin[:6])
print(pin[7:])

#4번
pin = "881120-1068234"
print(pin[7])

#5번
a="a:b:c:d"
b = a.replace(":","#")
print(b)

#6번
c = [1,3,5,4,2]
c.sort()
c.reverse()
print(c)

#7번
a = ['Life', 'is', 'too', 'short']
result = " ".join(a)
print(result)

#8번
a = (1,2,3)
a = a + (4,)
print(a)

#10번
a = {'A':90, 'B':80, 'C':70}
result = a.pop('B')
print(a)
print(result)

#11번
a = [1,1,1,2,2,3,3,3,4,4,5]
aSet = set(a)
b = aSet
print(b)

