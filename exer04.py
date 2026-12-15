import datetime
import time
import random
import math
import itertools

#1
from function01 import add
from standardLibrary02 import students


class Calculator:
    def __init__(self):
        self.value = 0

    def add(self, val):
        self.value += val

class UpgradeCalculator(Calculator):
    def minus(self, val):
        self.value -= val

cal = UpgradeCalculator()
cal.add(10)
cal.minus(7)
print(cal.value)

#2
class Calculator:
    def __init__(self):
        self.value = 0

    def add(self, val):
        self.value += val

class MaxLimitCalculator(Calculator):
    def add(self, val):
        self.value += val
        if self.value > 100:
            self.value = 100

cal = MaxLimitCalculator()
cal.add(50)
cal.add(60)
print(cal.value)

#3

#4
list01 = [1,-2,3,-5,8,-3]
print(list(filter(lambda x: x > 0, list01)))

#5
print(int(0xea))

#6
list01 = [1,2,3,4]
print(list(map(lambda x: x * 3, list01)))

#7
list01 = [-8,2,7,5,-3,5,0,1]
result = add(min(list01),max(list01))
print(result)

#8
result = 17/3
print(round(result,4))

#11
print(time.strftime("%Y/%m/%d %H:%M:%S", time.localtime(time.time())))

#12
result = []
while len(result) < 6:
    number = random.randint(1,45)
    if number not in result:
        result.append(number)

print(result)
print(random.sample(range(1, 46), 6))

#13
day1 = datetime.date(1995,11,20)
print(day1)
day2 = datetime.date(1998,10,6)
print(day2)
day3 = day2 - day1
print(day3.days)

#14


#15
students = ["나지혜","성성민", "윤지현", "김정숙"]
print(list(itertools.combinations(students, 2)))

#16
result = list(itertools.permutations("abcd",4))

for str in result:
    print("".join(str), end=",")

#18
width = 200
height = 80

tile_size = math.gcd(width, height)
print("\n")
print(f"타일 한 변의 길이: ", tile_size)
print(f"필요한 타일의 개수: {width/tile_size * height/tile_size}개")