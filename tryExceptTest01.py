# try {
#
# } catch(Exception e){
#
# }

try:
    4/0
except ZeroDivisionError as e:
    print("모든 수는 0으로 나눌 수 없습니다.")
    print(e)
finally:
    print("에러 발생 여부와 상관 없이 실행되는 문장!!")

try:
    f = open("test.txt", "r", encoding="utf-8")
    #실행
except Exception as e:
    print(e)
finally:
    try:
        f.close()
    except Exception as e:
        print(e)


try:
    f = open("test445.txt", "r", encoding="utf-8")
    #실행
except:
    pass
    #오류 발생 시 아무 일도 하지 않고 다음 문장으로 진행 시킬때 pass

print("마지막 문장")