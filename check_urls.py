import csv
import requests

CSV_FILE = "Task 2 - Intern.csv"


def get_status_codes(csv_file: str) -> None:
    with open(csv_file, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            url = row["urls"].strip()
            if not url:
                continue
            try:
                response = requests.get(url, timeout=10, allow_redirects=True)
                status_code = response.status_code
            except requests.exceptions.RequestException:
                status_code = "ERROR"
            print(f"({status_code}) {url}")


if __name__ == "__main__":
    get_status_codes(CSV_FILE)
