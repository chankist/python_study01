for i in range(5):#range(5) -> 0 1 2 3 4
    print(i)

#for(int=i;i<11;i++)
for i in range(1,11):
    print(i)

#1~100의 합을 구하시오
sum = 0
for i in range(1,101):
    sum = sum + i
print(sum)

print("================================")

for i in range(2,10):#i ->2~9단을 나타냄
    for j in range(1,10):#ㅓ->1~9
        print(i*j, end=" ")
    print('')

