from pathlib import Path
import logging

PROJECT_DIR = Path(__file__).resolve().parent
LOG_PATH = PROJECT_DIR / "data" / "isp_monitor.log"

def configure_logging():
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=LOG_PATH,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8"
    )