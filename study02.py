str1 = "Korea Fighting!!!"
print(str1[3:5])
print(str1[:5])
print(str1[6:])

str2 = "홍길동"
print("나의 이름은 " + str2 + "입니다.")
print("나의 이름은 %s입니다" % str2)

age = 27
print("나의 이름은 홍길동이고, 나이는 %d입니다." % age)
print("나의 이름은 %s이고, 나이는 %d입니다." % (str2, age))
print(f"나의 이름은 {str2}이고, 나이는 {age}입니다.")

height = 150.6

print("나의 키는 %fcm 입니다" % height)
print("%-10sTom" % "hi")
print("나의 키는 %02f cm 입니다" % height)
print(f"나의 키는 {height} cm 입니다.")
print("나의 키는 {0} cm 입니다.".format(160))
print("나의 이름은 {0}이고, 나이는 {1}살이고, 키는 {2}cm입니다.".format(str2, age, height))