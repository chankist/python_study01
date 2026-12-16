import random

# num1 = random.randint(1,9)
# num2 = random.randint(1,9)
# num3 = random.randint(1,9)
# # num1 = num1 * 100
# # num2 = num2 * 10
# # num3 = num3 * 1
# print([num1, num2, num3])

nums = random.sample(range(1,10),3)
#3개의 숫자(1~9)원소를 가지는 리스트
# print(nums)#정답 출력

count = 0

while True:
    #게이머가 3자리 숫자를 입력
    question = input("3자리 숫자를 입력하시오(단 0은 사용되지 않습니다) :")
    print(question)
    if question == '0':
        print("프로그램을 종료합니다.")
        break

    guess = [int(question[0]),int(question[1]),int(question[2]) ]
    # 게이머가 입력한 3자 숫자를 1개씩 원소로 가지는 3개의 원소 리스트로 반환
    if len(set(guess)) != 3:
        print("중복되는 숫자는 입력할수 없습니다. 다시 입력하세요")
        continue


    #게이머가 입력한 3자리 숫자 -> 리스트 변환
    # quess = list(map(int,question))
    #map -> 정수 한자리씩 가져와서 리스트에 추가 -> 리스트가 반환
    # print(guess)

    count += 1 # 시도 횟수

    #스트라이크와 볼 출력
    strike = 0
    ball = 0

    # if nums[0] == quess[0]:
    #     strike = strike + 1
    # if nums[1] == quess[1]:
    #     strike = strike + 1
    # if nums[2] == quess[2]:
    #     strike = strike + 1

    # if quess[0] in nums:
    #     ball += 1
    # if quess[2] in nums:
    #     ball += 1
    # if quess[2] in nums:
    #     ball += 1

    for i in range(3):#i=0,1,2
        if nums[i] == guess[i]:
            strike += 1

        elif guess[i] in nums:
            ball += 1

    if strike == 3:
        print(f"{nums[0],nums[1],nums[2]}정답입니다! {count}번 만에 맞추셨습니다.")
        break

    print(f"스트라이크 : {strike}")
    print(f"볼 : {ball}")

