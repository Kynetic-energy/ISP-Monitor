from pathlib import Path
import csv

PROJECT_DIR = Path(__file__).resolve().parent
CSV_PATH = PROJECT_DIR / "data" / "isp_history.csv"

def initialize_csv():
    if CSV_PATH.exists():
        if CSV_PATH.stat().st_size == 0:
            with open(CSV_PATH,mode = "w", newline = "") as file:
                    w = csv.DictWriter(file, fieldnames = ["Timestamp", "PublicIP", "ASN", "Network", "Event"] )
                    w.writeheader()
    else:
        CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(CSV_PATH,mode = "x", newline = "") as file:
            w = csv.DictWriter(file, fieldnames = ["Timestamp", "PublicIP", "ASN", "Network", "Event"])
            w.writeheader()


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


if __name__ == "__main__":
    import tempfile

    original_path = CSV_PATH

    with tempfile.TemporaryDirectory() as temp_dir:
        CSV_PATH = Path(temp_dir) / "data" / "test.csv"

        # Test 1: Existing CSV with data
        print("\nTEST 1: Existing CSV with data")

        CSV_PATH.parent.mkdir(parents=True)
        with open(CSV_PATH, "w", newline="") as file:
            w = csv.writer(file)
            w.writerow(["Timestamp", "PublicIP", "ASN", "Network", "Event"])
            w.writerow(["2026-12-28", "1.2.3.4", "AS123", "Test ISP", "Current"])

        initialize_csv()

        with open(CSV_PATH, "r") as file:
            print(file.read())

        # Test 2: Existing empty CSV
        print("\nTEST 2: Existing empty CSV")

        CSV_PATH.write_text("")
        initialize_csv()

        with open(CSV_PATH, "r") as file:
            print(file.read())

        # Test 3: Missing CSV and directory
        print("\nTEST 3: Missing CSV and directory")

        CSV_PATH.unlink()
        CSV_PATH.parent.rmdir()

        initialize_csv()

        with open(CSV_PATH, "r") as file:
            print(file.read())

    CSV_PATH = original_path

