import threading
import time

def download():
    print("파일 다운로드 시작!")
    time.sleep(10)#10초 동안 다운로드 작업 진행
    print("파일 다운로드 완료!")

t1 = threading.Thread(target=download)
t1.start()
print("메인 프로그램이 실행 중")
t1.join()
print("다운로드 프로그램으로 작업해서 모든 작업이 끝났습니다.")

