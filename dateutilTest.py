from dateutil.relativedelta import *
from datetime import datetime # 내장 표준 라이브러리

today = datetime.now()#오늘 날짜
print(today)

#30일 후
future30 = today + relativedelta(days=30) #오늘 날짜로 부터 30일 후
print(future30)

future3mon = today + relativedelta(months=3)
print(future3mon)



