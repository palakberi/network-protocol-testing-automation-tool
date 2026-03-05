import logging

logging.basicConfig(
    filename="network_test.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def log_result(message):
    logging.info(message)