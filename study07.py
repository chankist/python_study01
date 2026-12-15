score = 80
#70점을 넘으면 통과 출력

if score >= 70:
    print("통과")
    print("축합니다")
else:
    print("불통")
    print("공부를 더하세요")

math = 70
kor = 80

#수학 점수가 60점 이상이고, 국어 점수가 70점 이상이면 통과, 아니면 불통

if math >=80 and kor >=70:
    print("통과")
else:
    print("불통")

if math >=60 or kor >=70:
    print("통과")
else:
    print("불통")

if not math >=60:
    print("통과")
else:
    print("불통")

list = [10,20,30,40,50]

if 10 in list:
    print("10이 포함됨")
else:
    print("10이 포합되있지 않음")

if 10 not in list:
    print("10이 포함됨")
else:
    print("10이 포합되있지 않음")


# 수 우 미 양 가

if score >= 90:
    print("수")
elif score >= 80:
    print("우")
elif score >= 70:
    print("미")
elif score >= 60:
    print("양")
else:
    print("가")


day = "월요일"

match day:
    case "월요일":
        print("월요일!")
    case "화요일":
        print("화요일!")
    case "수요일":
        print("수요일!")
    case _:
        print("잘못된 요일입니다.")

score = 65

#score가 50점 이상이고 80점 미만이면 우수상
if 50 <= score <= 70:
    print("우수상")


num = 0

while num <5:
    num += 1
    print(num)

number = input("좋아하는 숫자를 입력하세요")
print(number)
print(type(number))