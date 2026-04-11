import csv
import requests

CSV_FILE = "Task 2 - Intern.csv"


def get_status_codes(csv_file: str) -> None:
    with open(csv_file, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            url = row[0].strip()
            if not url:
                continue
            try:
                response = requests.get(url, timeout=10, allow_redirects=True)
                print(f"({response.status_code}) {url}")
            except requests.exceptions.RequestException as e:
                print(f"(ERROR: {type(e).__name__}) {url}")


if __name__ == "__main__":
    get_status_codes(CSV_FILE)
