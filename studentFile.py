import os

while True:
    print("\n ===== 학생 정보 관리 =====")
    print("1. 학생 정보 추가")
    print("2. 학생 정보 전체 보기")
    print("3. 프로그램 종료")

    menu = input("메뉴를 선택하세요:")

    if menu == "1":
        name = input("학생 이름:")
        age = input("학생 나이")

        with open("students.txt", "a", encoding="utf-8") as f:
            f.write(f"이름 : {name}, 나이 : {age}\n")

        print("학생 정보 저장 완료!")

    elif menu == "2":
        if(os.path.exists("students.txt")):
            with open("students.txt", "r", encoding="utf-8") as f:
                data = f.read()
            print("\n ===== 학생 목록 =====\n")
            print(data)
        else:
            print("저장된 학생 정보파일이 없습니다.")

    elif menu == "3":
        print("프로그램을 종료합니다.")
        break
    else:
        print("잘못된 메뉴입니다. 다시 확인하세요.")


