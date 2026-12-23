from pathlib import Path
import csv_manager
import logger
import logging
import monitor
import os
import server
import setup
import socket
import threading

def is_server_running():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        return sock.connect_ex(("127.0.0.1", 8000)) == 0

if __name__ == "__main__":
    
    os.chdir(Path(__file__).resolve().parent)

    logger.configure_logging()
    logging.info("ISP Monitor starting")

    if is_server_running():
        print("ISP Monitor is already running.")
        raise SystemExit

    stop_event = threading.Event()

    csv_manager.initialize_csv()

    http_server = server.create_server(stop_event)

    monitor_thread = threading.Thread(target = monitor.monitor_loop, args = (stop_event,))
    server_thread = threading.Thread(target = http_server.serve_forever)

    monitor_thread.start()
    server_thread.start()
    stop_event.wait()
    logging.info("ISP Monitor stopping")

    setup.remove_startup_shortcut()

    http_server.shutdown()
    monitor_thread.join()
    server_thread.join()
    http_server.server_close()



