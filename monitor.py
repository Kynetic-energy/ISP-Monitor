import csv_manager
import ip_fetcher
import logging
from datetime import datetime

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
    formatted = {
        "Timestamp" : datetime.now().astimezone().isoformat(sep=" ", timespec="seconds"),
        "PublicIP" : record["ip"],
        "ASN" : record["asn"],
        "Network" : record["network"],
        "Event" : "Current"
    }
    return formatted

def process_observation(latest):
    data = csv_manager.read_csv()
    previous = {}
    current_index = None
    current_exists = False
    for index in range(len(data) - 1, -1, -1):
        if data[index]["Event"] == "Current":
            current_exists = True
            current_index = index
            previous = data[index]
            break

    if len(data) < 1:
        logging.info("Initial observation: %s (%s)", latest["ip"], latest["org"])
        latest = format_record(latest)
        value = latest.copy()
        value["Event"] = "Initial observation"
        csv_manager.append_csv(value)
        csv_manager.append_csv(latest)
        return

    if not current_exists:
        previous = data[-1]
    change = detect_change(previous, latest)
    latest = format_record(latest)

    if current_exists:
        if change is None:
            csv_manager.update_current(latest)

        else:
            logging.info("%s: %s (%s)", change, latest["PublicIP"], latest["Network"])
            value = latest.copy()
            value["Event"] = change
            data [current_index] = value
            csv_manager.write_csv(data)
            csv_manager.append_csv(latest)

    else:
        if change is None:
            csv_manager.append_csv(latest)

        else:
            logging.info("%s: %s (%s)", change, latest["PublicIP"], latest["Network"])
            value = latest.copy()
            value["Event"] = change
            csv_manager.append_csv(value)
            csv_manager.append_csv(latest)

def monitor_loop(stop_event):
    while not stop_event.is_set():
        try:
            data = ip_fetcher.fetch_ip_info()
            process_observation(data)
        except Exception:
            logging.exception("Monitoring error")
        stop_event.wait(300)