scores = [80,70,60,100]

for score in scores:
    print(score)

number = 0
for score in scores:
    number = number + 1
    if score > 70:
        print("%d번 학생은 합격입니다" % number)
    else:
        print("%d번 학생은 불합격입니다" % number)

