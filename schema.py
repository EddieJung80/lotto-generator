from pydantic import BaseModel, Field
from typing import Optional


class LottoNumber(BaseModel):
    numbers: list[int] = Field(..., min_length=6, max_length=6)
    bonus: Optional[int] = None

    def __str__(self) -> str:
        return " ".join(f"{n:02d}" for n in sorted(self.numbers))


class LottoResult(BaseModel):
    rank: int
    match_count: int
    bonus_match: bool = False
    draw_info: Optional[str] = None
    matched_numbers: Optional[list[int]] = None
    winning_numbers: Optional[list[int]] = None


RANK_NAMES = {
    1: "1등",
    2: "2등",
    3: "3등",
    4: "4등",
    5: "5등",
}
