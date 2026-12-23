import logging

def configure_logging():
    logging.basicConfig(
        filename="data/isp_monitor.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )