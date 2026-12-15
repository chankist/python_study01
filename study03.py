str1 = "Korea Japan"
print(str1.count("a"))#문자열 내에 a가 몇 개 들어있는지

str2 = "Korea"
print("-".join(str2))

print(str1.find("a"))#4-> 첫번째 나온 a의 인덱스 값 ->없는 문자는 -1

str3 = "   Korea   "

print(str3.strip())#양쪽 공백 제거
print(str3.lstrip())#왼쪽 공백 제거
print(str3.rstrip())#오른쪽 공백 제거

str4 = "Japan Fighting"
print(str4.replace("Japan", "Korea"))#문자열 바꾸기

str5 = "Kor Jap Chn USA"

#문자열을 나눠서 리스트로 만들어줌
list1 = str5.split(" ")
print(list1)

str6 = "Kor/Jap/Chn/USA"
list2 = str6.split("/")
print(list2)
print(list2[0])