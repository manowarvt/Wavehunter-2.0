
# Prefect / Background worker placeholder
import time
from loguru import logger

def main():
    logger.info("Worker started")
    while True:
        # TODO: consume redis streams, run pipelines, emit to API
        time.sleep(5)

if __name__ == "__main__":
    main()
