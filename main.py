from pathlib import Path
from tools import generate_lotto_numbers, check_all_draws
from config import logger, DATA_DIR
from schema import RANK_NAMES


DATA_DIR.mkdir(exist_ok=True)


def main() -> None:
    """메인 실행 함수"""
    logger.info("로또 생성기 시작")

    # 로또 번호 생성 (중복 없는 6개 번호)
    lotto = generate_lotto_numbers()
    print(f"\n오늘의 로또 번호: {lotto}\n")

    # 과거 당첨 기록과 대조
    results = check_all_draws(lotto.numbers)

    # 결과 출력
    if results:
        print("=== 과거 당첨 기록과 매칭 결과 ===\n")
        for r in results:
            # 회차 정보
            print(f"[{r.draw_info}]")
            # 과거 당첨번호
            print(
                f"  - 과거 당첨번호: {' '.join(f'{n:02d}' for n in sorted(r.winning_numbers))}"
            )
            # 오늘 생성된 번호
            print(
                f"  - 생성된 번호:   {' '.join(f'{n:02d}' for n in sorted(lotto.numbers))}"
            )
            # 일치한 번호
            print(
                f"  - 일치번호:     {' '.join(f'{n:02d}' for n in r.matched_numbers)} ({r.match_count}개 일치)"
            )
            # 등수
            print(f"  - 등수: {RANK_NAMES.get(r.rank, r.rank)}")
            # 보너스 번호 일치 여부
            if r.bonus_match:
                print("  - 보너스 번호 일치!")
            print()
    else:
        print("아쉽게도 과거 당첨 기록과 매칭되는 번호가 없습니다.")

    logger.info("로또 생성기 종료")


if __name__ == "__main__":
    main()
