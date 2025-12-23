from typing import List
from constants import NUM_COUNT, MIN_NUMBER, MAX_NUMBER

class LottoTicket:
    """
    단일 로또 티켓을 표현하는 클래스 (Model)
    """
    def __init__(self, numbers: List[int]):
        self.__numbers = numbers
        self.__numbers.sort()  # 생성 시 정렬 보장
        self._validate()

    def _validate(self):
        """로또 번호 유효성 검사"""
        if len(self.__numbers) != NUM_COUNT:
            raise ValueError(f"로또는 {NUM_COUNT}개의 숫자로 이루어집니다.")
        if len(set(self.__numbers)) != NUM_COUNT:
            raise ValueError("중복된 숫자가 있습니다.")
        for num in self.__numbers:
            if not (MIN_NUMBER <= num <= MAX_NUMBER):
                raise ValueError(f"로또 번호는 {MIN_NUMBER}~{MAX_NUMBER} 사이여야 합니다.")

    def count_match(self, winning_ticket: 'LottoTicket') -> int:
        """당첨 번호와 비교하여 일치하는 개수 반환"""
        return len(set(self.__numbers) & set(winning_ticket.get_numbers()))

    def get_numbers(self) -> List[int]:
        """Getter for numbers"""
        return self.__numbers

    def __str__(self):
        return str(self.__numbers)