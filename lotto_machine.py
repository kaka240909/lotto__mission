import random
from typing import List, Dict
from constants import LOTTO_PRICE, MIN_NUMBER, MAX_NUMBER, NUM_COUNT, PRIZE_RULES
from lotto_ticket import LottoTicket

class LottoMachine:
    """
    로또 발급 및 당첨 확인 로직을 담당하는 클래스 (Service)
    """
    def buy_tickets(self, money: int) -> List[LottoTicket]:
        """금액에 맞춰 로또 티켓 리스트 생성"""
        count = money // LOTTO_PRICE
        tickets = []
        for _ in range(count):
            numbers = self._generate_random_numbers()
            tickets.append(LottoTicket(numbers))
        return tickets

    def _generate_random_numbers(self) -> List[int]:
        """1~45 사이의 중복 없는 랜덤 숫자 6개 생성"""
        return random.sample(range(MIN_NUMBER, MAX_NUMBER + 1), NUM_COUNT)

    def check_results(self, tickets: List[LottoTicket], winning_ticket: LottoTicket) -> Dict[int, int]:
        """모든 티켓을 당첨 번호와 비교하여 결과 집계"""
        results = {k: 0 for k in PRIZE_RULES.keys()}
        
        for ticket in tickets:
            match_count = ticket.count_match(winning_ticket)
            if match_count in results:
                results[match_count] += 1
        return results

    def calculate_profit_rate(self, investment: int, results: Dict[int, int]) -> float:
        """수익률 계산"""
        if investment == 0:
            return 0.0
        
        total_prize = 0
        for match_count, count in results.items():
            prize = PRIZE_RULES[match_count][1]
            total_prize += prize * count
            
        return total_prize / investment