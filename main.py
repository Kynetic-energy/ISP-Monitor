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

def main():

    os.chdir(Path(__file__).resolve().parent)
    
    logger.configure_logging()

    if is_server_running():
        logging.warning("ISP Monitor is already running.")
        raise SystemExit("ISP Monitor is already running.")

    stop_event = threading.Event()

    http_server = None
    monitor_thread = None
    server_thread = None
    monitor_started = False
    server_started = False

    try:
        csv_manager.initialize_csv()
        
        http_server = server.create_server(stop_event)
    
        monitor_thread = threading.Thread(target=monitor.monitor_loop, args=(stop_event,))
        server_thread = threading.Thread(target=http_server.serve_forever)

        logging.info("ISP Monitor starting")
        monitor_thread.start()
        monitor_started = True
        server_thread.start()
        server_started = True
        stop_event.wait()
        setup.remove_startup_shortcut()

    finally:
        stop_event.set()
        logging.info("ISP Monitor stopping")
        try:
            try:
                if server_started:
                    try:
                        http_server.shutdown()
                    finally:
                        server_thread.join()
            finally:
                if monitor_started:
                    monitor_thread.join()
        finally:
            if http_server is not None:
                http_server.server_close()

if __name__ == "__main__":
    main()