import csv_manager
import ip_fetcher
import logging
import time
from datetime import datetime, UTC

def detect_change(previous, latest):
    ip_changed = latest["ip"] != previous["PublicIP"]
    isp_changed = latest ["asn"] != previous["ASN"] or latest["network"] != previous["Network"]
    if ip_changed and isp_changed:
        return "Public IP and ISP changed"
    elif ip_changed:
        return "Public IP changed"
    elif isp_changed:
        return "ISP changed"
    else :
        return None

def format_record(record):
    formated = {
        "Timestamp" : datetime.now().astimezone().isoformat(sep=" ", timespec="seconds"),
        "PublicIP" : record["ip"],
        "ASN" : record["asn"],
        "Network" : record["network"],
        "Event" : "Current"
    }
    return formated

def process_observation(latest):
    data = csv_manager.read_csv()
    previous = {}
    current_exists = False
    for i in data[::-1]:
        if i["Event"] == "Current":
            current_exists = True
            previous = i
            break

    if len(data) < 1:
        latest = format_record(latest)
        value = latest.copy()
        value["Event"] = "Initial observation"
        csv_manager.append_csv(value)
        csv_manager.append_csv(latest)
        logging.info("Initial observation: %s (%s)", latest["ip"], latest["org"])
        return

    if not current_exists:
        previous = data[-1]
    change = detect_change(previous, latest)
    latest = format_record(latest)

    if current_exists:
        if change == None:
            csv_manager.update_current(latest)

        else:
            logging.info("%s: %s (%s)", change, latest["ip"], latest["org"])
            value = latest.copy()
            value["Event"] = change
            data [-1] = value
            csv_manager.write_csv(data)
            csv_manager.append_csv(latest)

    else:
        if change == None:
            csv_manager.append_csv(latest)

        else:
            logging.info("%s: %s (%s)", change, latest["ip"], latest["org"])
            value = latest.copy()
            value["Event"] = change
            data [-1] = value
            csv_manager.write_csv(data)
            csv_manager.append_csv(latest)

def monitor_loop(stop_event):
    while not stop_event.is_set():
        try:
            data = ip_fetcher.fetch_ip_info()
            process_observation(data)
        except Exception:
            logging.exception("Monitoring error")
        stop_event.wait(300)

if __name__ == "__main__":
    csv_manager.initialize_csv()
    monitor_loop()