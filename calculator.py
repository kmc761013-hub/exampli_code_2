def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다.")
    return a / b
def modulo(a, b):
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다.")
    return a % b

def main():
    print("=== 간단한 계산기 ===")
    print("연산자: + - * / %  |  종료: q")
    while True:
        expr = input("\n계산식 입력 (예: 3 + 5): ").strip()
        if expr.lower() == 'q':
            print("종료합니다.")
            break
        try:
            a, op, b = expr.split()
            a, b = float(a), float(b)
            ops = {'+': add, '-': subtract, '*': multiply, '/': divide, '%': modulo}
            if op not in ops:
                print("지원하지 않는 연산자입니다.")
                continue
            result = ops[op](a, b)
            print(f"결과: {result:g}")
        except ValueError as e:
            print(f"오류: {e}")
        except Exception:
            print("올바른 형식으로 입력하세요. 예: 3 + 5")

if __name__ == "__main__":
    main()
