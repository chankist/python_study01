import os


with open("../test2.txt","r", encoding="utf-8") as f:
    data = f.readlines()
print(data)

print(os.getcwd()) # 현재 본 파일이 위치하고 있는 경로 출력