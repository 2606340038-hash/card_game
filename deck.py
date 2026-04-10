import random

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f"{self.suit} {self.rank}"

class Deck:
    def __init__(self):
        # 4가지 기호와 13개의 랭크를 바탕으로 기본 덱 52장 생성
        suits = ['♠️', '♥️', '♦️', '♣️']
        ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
        self.cards = [Card(suit, rank) for suit in suits for rank in ranks]

    def shuffle(self):
        """카드 덱을 무작위로 섞습니다."""
        random.shuffle(self.cards)

    def draw(self):
        """덱에서 카드 1장 맨 위에서 뽑습니다. 카드가 없으면 None을 반환합니다."""
        if not self.cards:
            return None
        return self.cards.pop()
    
    def count(self):
        """현재 덱에 남은 카드 숫자를 반환합니다."""
        return len(self.cards)
