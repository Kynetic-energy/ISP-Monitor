import csv
import os

def initialize_csv():
    try:
        with open("./data/isp_history.csv",mode = "r") as file:
            pass
        if os.path.getsize("./data/isp_history.csv") == 0:
            with open("./data/isp_history.csv",mode = "w", newline = "") as file:
                    w = csv.DictWriter(file, fieldnames = ["Timestamp", "PublicIP", "ASN", "Network", "Event"] )
                    w.writeheader()

    except FileNotFoundError:
        os.makedirs("./data", exist_ok=True)
        with open("./data/isp_history.csv",mode = "x", newline = "") as file:
            w = csv.writer(file)
            w.writerow(["Timestamp", "PublicIP", "ASN", "Network", "Event"])
    with open("./data/isp_history.csv", "r") as file:
        print(repr(file.readline()))

def read_csv():
    with open("./data/isp_history.csv",mode = "r") as file:
        r = csv.DictReader(file)
        data = list(r)
        return data

def append_csv(record):
    with open("./data/isp_history.csv",mode = "a", newline = "") as file:
        w = csv.DictWriter(file, fieldnames = ["Timestamp", "PublicIP", "ASN", "Network", "Event"] )
        w.writerow(record)

def write_csv(record):
    with open("./data/isp_history.csv",mode = "w", newline = "") as file:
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
    pass