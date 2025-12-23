from typing import List
from constants import LOTTO_PRICE, MIN_NUMBER, MAX_NUMBER, NUM_COUNT

class InputView:
    """
    사용자 입력을 담당하는 클래스 (View)
    """
    @staticmethod
    def get_money() -> int:
        while True:
            try:
                print("> 구입금액을 입력해 주세요.")
                user_input = input()
                if not user_input.isdigit():
                    raise ValueError("숫자를 입력해주세요")
                
                money = int(user_input)
                
                if money == 0:
                    raise ValueError(f"로또의 최소 가격은 {LOTTO_PRICE}원입니다")
                if money < LOTTO_PRICE:
                    raise ValueError(f"금액이 부족합니다. 최소 {LOTTO_PRICE}원 이상이어야 합니다.")
                
                return money
            except ValueError as e:
                print(f"[ERROR] {e}")

    @staticmethod
    def get_winning_numbers() -> List[int]:
        while True:
            try:
                print("> 지난주 당첨 번호를 입력해주세요")
                user_input = input()
                parts = [p.strip() for p in user_input.split(',')]
                
                numbers = []
                for p in parts:
                    if not p.isdigit():
                        raise ValueError("숫자를 입력해주세요")
                    numbers.append(int(p))
                
                if len(numbers) != NUM_COUNT:
                    raise ValueError(f"로또는 {NUM_COUNT}개의 숫자로 이루어집니다.")
                
                for num in numbers:
                    if not (MIN_NUMBER <= num <= MAX_NUMBER):
                        raise ValueError(f"{MIN_NUMBER}~{MAX_NUMBER}까지의 숫자를 입력해주세요")
                
                if len(set(numbers)) != len(numbers):
                    raise ValueError("중복된 숫자를 입력하실 수 없습니다.")

                return numbers
            except ValueError as e:
                print(f"[ERROR] {e}")