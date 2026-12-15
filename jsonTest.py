import json

with open("myinfo.json", "r", encoding="utf-8") as f:
    info = json.load(f)
    #json 타입 파일을 딕셔너리로 변환

print(info)
print(type(info))

#딕셔너리 -> json
dic01 = {"name":"이순신","kor":90,"eng":80,"math":65}

with open("myinfo.json", "w", encoding="utf-8") as f:
    json.dump(dic01, f, ensure_ascii=False, indent=4)
    #아스키 형태의 문자로 출력을 방지하고 각 항목의 들여쓰기 4칸을 적용하고 줄바꿈 적용

json01 = json.dumps(dic01, ensure_ascii=False)# json
print(json01)

