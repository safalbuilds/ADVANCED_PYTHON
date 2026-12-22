import logging
import time
logging.basicConfig(
    level = logging.WARNING,
    format="%(asctime)s %(levelname)s %(message)s",
    filename="a.log",
    filemode='a'
)

while True:
    print("...")
    time.sleep(3)
    logging.debug("This is debug message")
    logging.info("This is info message")
    logging.warning("This is warning message")
    logging.error("This is error message")
    logging.critical("This is critical message")
