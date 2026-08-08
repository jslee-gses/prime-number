import math

def is_prime(n: int) -> bool:
    """정수 n이 소수인지 판별하는 함수"""
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, math.isqrt(n) + 1, 2):
        if n % i == 0:
            return False
    return True

def run_prime_app():
    """소수 판별기 애플리케이션 실행 함수"""
    print("=" * 45)
    print("      소수 판별기 애플리케이션 (Prime App)")
    print("=" * 45)
    
    while True:
        try:
            user_input = input("\n정수를 입력하세요 (종료: 'q'): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n앱을 종료합니다.")
            break
            
        # 종료 조건
        if user_input.lower() in ('q', 'quit', 'exit'):
            print("앱을 종료합니다. 이용해 주셔서 감사합니다!")
            break
        
        # 1. 실수 체크 (소수점 '.' 이 들어간 경우)
        if '.' in user_input:
            try:
                float(user_input)
                print(">> [입력 오류] 실수(소수점)가 입력되었습니다. 정수로 입력해 주세요!")
                continue
            except ValueError:
                pass # 문자가 섞인 경우 아래 문자로 처리됨

        # 2. 정수 입력 검증
        try:
            val = int(user_input)
        except ValueError:
            print(">> [입력 오류] 문자가 입력되었습니다. 정수로 입력해 주세요!")
            continue

        # 3. 소수 여부 판별
        if is_prime(val):
            print(f"[결과] {val}은(는) 소수입니다. (Prime Number)")
        else:
            print(f"[결과] {val}은(는) 소수가 아닙니다. (Not a Prime Number)")

if __name__ == "__main__":
    run_prime_app()
