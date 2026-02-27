import random
import json
from pathlib import Path
from typing import Optional
from config import logger, DATA_DIR
from schema import LottoNumber, LottoResult


def generate_lotto_numbers() -> LottoNumber:
    """1~45 사이의 중복 없는 6개 번호를 무작위로 생성"""
    numbers = random.sample(range(1, 46), 6)
    logger.info(f"생성된 로또 번호: {numbers}")
    return LottoNumber(numbers=numbers)


def load_past_results() -> list[dict]:
    """JSON 파일에서 과거 당첨 결과를 불러옴"""
    data_file = DATA_DIR / "past_results.json"
    if data_file.exists():
        with open(data_file, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def check_winning(numbers: list[int], draw: dict) -> Optional[LottoResult]:
    """
    생성된 번호와 특정 회차의 당첨 번호를 비교
    4개 이상 일치하면 등수 반환 (그 미만은 None 반환)
    """
    winning_numbers = draw.get("numbers", [])
    bonus = draw.get("bonus")

    # 생성된 번호와 당첨번호의交集 (공통 번호)
    matched = set(numbers) & set(winning_numbers)
    match_count = len(matched)

    # 보너스 번호 일치 여부
    bonus_match = bonus in numbers if bonus else False

    # 등수判定
    if match_count == 6:
        # 1등: 6개 번호 모두 일치
        return LottoResult(
            rank=1,
            match_count=6,
            matched_numbers=sorted(matched),
            winning_numbers=winning_numbers,
        )
    elif match_count == 5 and bonus_match:
        # 2등: 5개 번호 + 보너스 번호 일치
        return LottoResult(
            rank=2,
            match_count=5,
            bonus_match=True,
            matched_numbers=sorted(matched),
            winning_numbers=winning_numbers,
        )
    elif match_count == 5:
        # 3등: 5개 번호 일치 (보너스 제외)
        return LottoResult(
            rank=3,
            match_count=5,
            matched_numbers=sorted(matched),
            winning_numbers=winning_numbers,
        )
    elif match_count == 4:
        # 4등: 4개 번호 일치
        return LottoResult(
            rank=4,
            match_count=4,
            matched_numbers=sorted(matched),
            winning_numbers=winning_numbers,
        )

    # 3개 이하는 표시하지 않음
    return None


def check_all_draws(numbers: list[int]) -> list[LottoResult]:
    """모든 과거 당첨 기록과 대조하여 매칭 결과 리스트 반환"""
    past_results = load_past_results()
    results = []

    for draw in past_results:
        result = check_winning(numbers, draw)
        if result:
            # 회차 정보 저장
            result.draw_info = draw.get("draw_no", "unknown")
            results.append(result)

    return results
