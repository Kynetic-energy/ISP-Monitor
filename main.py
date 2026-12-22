import csv_manager
import monitor
import server
import threading

if __name__ == "__main__":

    stop_event = threading.Event()

    csv_manager.initialize_csv()

    http_server = server.create_server(stop_event)

    monitor_thread = threading.Thread(target = monitor.monitor_loop, args = (stop_event,))
    server_thread = threading.Thread(target = http_server.serve_forever)

    monitor_thread.start()
    server_thread.start()
    stop_event.wait()

    http_server.shutdown()
    monitor_thread.join()
    server_thread.join()
    http_server.server_close()



