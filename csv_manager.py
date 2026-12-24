from pathlib import Path
import csv

PROJECT_DIR = Path(__file__).resolve().parent
CSV_PATH = PROJECT_DIR / "data" / "isp_history.csv"

def initialize_csv():
    try:
        with open(CSV_PATH,mode = "r") as file:
            pass
        if CSV_PATH.stat().st_size == 0:
            with open(CSV_PATH,mode = "w", newline = "") as file:
                    w = csv.DictWriter(file, fieldnames = ["Timestamp", "PublicIP", "ASN", "Network", "Event"] )
                    w.writeheader()

    except FileNotFoundError:
        CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(CSV_PATH,mode = "x", newline = "") as file:
            w = csv.writer(file)
            w.writerow(["Timestamp", "PublicIP", "ASN", "Network", "Event"])


def read_csv():
    with open(CSV_PATH,mode = "r") as file:
        r = csv.DictReader(file)
        data = list(r)
        return data

def append_csv(record):
    with open(CSV_PATH,mode = "a", newline = "") as file:
        w = csv.DictWriter(file, fieldnames = ["Timestamp", "PublicIP", "ASN", "Network", "Event"] )
        w.writerow(record)

def write_csv(record):
    with open(CSV_PATH,mode = "w", newline = "") as file:
        w = csv.DictWriter(file, fieldnames = ["Timestamp", "PublicIP", "ASN", "Network", "Event"] )
        w.writeheader()
        w.writerows(record)

def update_current(record):
    data = read_csv()
    found = False
    for i in range(len(data) - 1, -1, -1):
        if data[i]["Event"] == "Current":
            found = True
            data[i] = record
            break
    if not found:
        data.append(record)
    write_csv(data)


