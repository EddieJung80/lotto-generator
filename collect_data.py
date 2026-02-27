import requests
import json
import logging
from pathlib import Path
from bs4 import BeautifulSoup
import time


logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).parent
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)


def scrape_from_superkts() -> list[dict]:
    results = []
    page = 1

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    while True:
        url = f"https://superkts.com/lotto/list/?pg={page}"
        logger.info(f"Fetching page {page}...")

        try:
            response = requests.get(url, headers=headers, timeout=15)
            soup = BeautifulSoup(response.text, "lxml")

            table = soup.find("table")
            if not table:
                logger.warning(f"No table found on page {page}")
                break

            rows = table.find_all("tr")[1:]

            if not rows:
                break

            for row in rows:
                cells = row.find_all("td")
                if len(cells) < 7:
                    continue

                try:
                    draw_no = cells[0].get_text(strip=True)
                    numbers = [
                        int(cells[1].get_text(strip=True)),
                        int(cells[2].get_text(strip=True)),
                        int(cells[3].get_text(strip=True)),
                        int(cells[4].get_text(strip=True)),
                        int(cells[5].get_text(strip=True)),
                        int(cells[6].get_text(strip=True)),
                    ]
                    bonus = (
                        int(cells[7].get_text(strip=True))
                        if cells[7].get_text(strip=True)
                        else 0
                    )

                    results.append(
                        {
                            "draw_no": f"{draw_no}회",
                            "numbers": numbers,
                            "bonus": bonus,
                        }
                    )
                except (ValueError, IndexError) as e:
                    logger.warning(f"Error parsing row: {e}")
                    continue

            page += 1
            time.sleep(0.5)

        except Exception as e:
            logger.error(f"Error fetching page {page}: {e}")
            break

    return results


def main():
    logger.info("Starting lotto data collection from superkts.com...")

    all_data = scrape_from_superkts()

    output_file = DATA_DIR / "past_results.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(all_data, f, ensure_ascii=False, indent=2)

    logger.info(f"Collected {len(all_data)} draws. Saved to {output_file}")


if __name__ == "__main__":
    main()
