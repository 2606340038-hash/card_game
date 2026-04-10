from collections import Counter

RANK_VALUES = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, '10': 10, 'J': 11, 'Q': 12, 'K': 13, 'A': 14}

def evaluate_hand(hand):
    """
    Evaluates a 5-card poker hand and returns a tuple (score, rank_values_for_tiebreakers, hand_name).
    Higher score wins.
    """
    if len(hand) != 5:
        return (0, [], "잘못된 패")

    ranks = sorted([RANK_VALUES[card.rank] for card in hand], reverse=True)
    suits = [card.suit for card in hand]
    
    is_flush = len(set(suits)) == 1
    
    is_straight = False
    if len(set(ranks)) == 5 and ranks[0] - ranks[-1] == 4:
        is_straight = True
    elif ranks == [14, 5, 4, 3, 2]: # 마운틴/백스트레이트 (A, 5, 4, 3, 2)
        is_straight = True
        ranks = [5, 4, 3, 2, 1] # 타이 브레이커용 조정
        
    rank_counts = Counter(ranks)
    counts = tuple(sorted(rank_counts.values(), reverse=True))
    
    sorted_unique_ranks = sorted(rank_counts.keys(), key=lambda r: (rank_counts[r], r), reverse=True)

    if is_flush and is_straight:
        if ranks[0] == 14 and ranks[1] == 13:
            return (9, sorted_unique_ranks, "로얄 스트레이트 플러시 (Royal Straight Flush)")
        return (8, sorted_unique_ranks, "스트레이트 플러시 (Straight Flush)")
    
    if counts == (4, 1):
        return (7, sorted_unique_ranks, "포카드 (Four of a Kind)")
        
    if counts == (3, 2):
        return (6, sorted_unique_ranks, "풀하우스 (Full House)")
        
    if is_flush:
        return (5, sorted_unique_ranks, "플러시 (Flush)")
        
    if is_straight:
        return (4, sorted_unique_ranks, "스트레이트 (Straight)")
        
    if counts == (3, 1, 1):
        return (3, sorted_unique_ranks, "트리플 (Three of a Kind)")
        
    if counts == (2, 2, 1):
        return (2, sorted_unique_ranks, "투페어 (Two Pair)")
        
    if counts == (2, 1, 1, 1):
        return (1, sorted_unique_ranks, "원페어 (One Pair)")
        
    return (0, sorted_unique_ranks, "탑 (High Card)")

def compare_hands(hand1, hand2):
    """
    Returns 1 if hand1 wins, 2 if hand2 wins, 0 for tie.
    """
    eval1 = evaluate_hand(hand1)
    eval2 = evaluate_hand(hand2)
    
    if eval1[0] > eval2[0]:
        return 1
    elif eval1[0] < eval2[0]:
        return 2
    else:
        for r1, r2 in zip(eval1[1], eval2[1]):
            if r1 > r2:
                return 1
            elif r1 < r2:
                return 2
        return 0

def get_cpu_swap_indices(hand):
    """
    CPU AI for 5 Card Draw.
    Returns a list of indices (0 to 4) of cards to discard and replace.
    """
    if len(hand) != 5:
        return []
        
    ranks = [RANK_VALUES[card.rank] for card in hand]
    rank_counts = Counter(ranks)
    
    keep_indices = []
    
    score, _, _ = evaluate_hand(hand)
    
    # 이미 스트레이트나 플러시, 풀하우스 이상이면 한 장도 바꾸지 않음. (Stay)
    if score >= 4:
        return []
        
    # 그 외의 경우 페어나 트리플에 속하는 카드는 무조건 남김
    for i, rank in enumerate(ranks):
        if rank_counts[rank] >= 2:
            keep_indices.append(i)
            
    # 원페어나 투페어가 아니라 그냥 탑(High Card)인 경우
    if not keep_indices:
        # J 이상 고급 카드는 남김
        for i, rank in enumerate(ranks):
            if rank >= 11:
                keep_indices.append(i)
                
        # 높은 카드가 아예 없으면 가장 숫자가 높은 카드 하나만 남김
        if not keep_indices:
            highest_idx = ranks.index(max(ranks))
            keep_indices.append(highest_idx)
            
    # 전체 5장 중 keep_indices에 없는 카드들의 인덱스가 교체 대상
    swap_indices = [i for i in range(5) if i not in keep_indices]
    
    # 룰에 보통 교체는 최대 4장(혹은 3장)이므로 4장까지만 자름
    return swap_indices[:4]
