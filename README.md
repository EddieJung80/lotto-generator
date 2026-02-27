# 한국 로또 추첨기

랜덤으로 6개의 로또 번호를 추출하고, 과거 당첨 기록과 대조하여 등수와 당첨금액을 보여줍니다.

## 설치 방법

```bash
cd lotto-generator
uv sync
```

## 실행 방법

```bash
python main.py
```

## 데이터 파일

`data/past_results.json` 파일에 과거 당첨 번호를 추가할 수 있습니다:

```json
[
  {
    "draw_no": "1회",
    "numbers": [1, 2, 3, 4, 5, 6],
    "bonus": 7
  }
]
```
