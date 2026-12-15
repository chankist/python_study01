import datetime
import time
import math

day1 = datetime.date(2026,12,15)
print(day1)
day2 = datetime.date(2026,12,25)
print(day2)
day3 = day2 - day1
print(day3.days)#정수형으로 10이 출력 days->날짜값만 추출

print(day1.weekday()) #월요일 0, 화요일 1, 수요일 2, ... 일요일 6
print(day1.isoformat()) #월요일 1, 화요일 2, ... 일요일 7

today1 = datetime.date.today() #오늘 날짜

print(time.time()) #1970년 1월 1일 0시0분0초를 기준으로 지금까지 몇초가 지났는지

print(time.asctime(time.localtime(time.time())))

print(time.ctime())#항상 현재 시간 반환

print(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time())))

#time.sleep(10) ->10초 동안 컴퓨터가 쉬게 하는 코드

for i in range(1,11):
    print(i)
    #time.sleep(1)

print(math.gcd(25,40))#최대 공약수 ->5
print(math.lcm(25,40))#최소 공배수 -> 200

print(math.ceil(10.789)) #올림


