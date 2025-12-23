from typing import List, Dict
from constants import PRIZE_RULES
from lotto_ticket import LottoTicket

class OutputView:
    """
    결과 출력을 담당하는 클래스 (View)
    """
    @staticmethod
    def print_tickets(tickets: List[LottoTicket]):
        count = len(tickets)
        print(f"> {count}장의 로또를 구입하셨습니다.")
        for ticket in tickets:
            print(ticket)
        print() 

    @staticmethod
    def print_results(results: Dict[int, int]):
        print("\n> 로또 당첨 결과")
        for match_count in sorted(PRIZE_RULES.keys()):
            rank_name, prize = PRIZE_RULES[match_count]
            count = results[match_count]
            print(f"{rank_name}({match_count}개가 맞을 때) - {prize}원 - {count}개")

    @staticmethod
    def print_profit_rate(rate: float):
        print(f"\n> 수익률\n{rate:.2f} 배")