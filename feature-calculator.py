# 간단한 사칙 계산기

print("===== 파이썬 계산기 =====")

# 숫자 입력
num1 = float(input("첫 번째 숫자를 입력하세요: "))
num2 = float(input("두 번째 숫자를 입력하세요: "))

#*연산자 입력*
operator = input("연산자를 입력하세요 (+, -,*, /): ")

# 사칙계산
if operator == "+":
    result = num1 + num2

elif operator == "-":
    result = num1 - num2

elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 == 0:
        print("오류: 0으로 나눌 수 없습니다.")
        exit()
    result = num1 /num2

else:
    print("잘못된 연산자입니다.")
    exit()

# 결과 출력
print("계산 결과:", result)