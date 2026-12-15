f = open("test1.txt", "w", encoding="utf-8")
# w모드->기존 내용 삭제, 다시 쓰기
# a모드->기존 내용 뒤에 추가

for i in range(10):
    f.write(f"{i}번째 추가입니다!!!\n")

f.close()

f = open("test2.txt", "w", encoding="utf-8")

f.write("안녕하세요.\n")
f.write("반갑습니다.\n")
f.close()

f = open("test2.txt", "a", encoding="utf-8")
f.write("이 내용은 추가된 내용입니다.")
f.close()