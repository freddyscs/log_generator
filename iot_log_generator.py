import logging
import random
import time
from pythonjsonlogger import jsonlogger

# Custom formatter to replace 'levelname' with 'status'
class CustomJsonFormatter(jsonlogger.JsonFormatter):
    def add_fields(self, log_record, record, message_dict):
        super().add_fields(log_record, record, message_dict)
        log_record['status'] = getattr(record, 'levelname', 'UNKNOWN')
        log_record['device_id'] = getattr(record, 'device_id', None)
        log_record['battery_level'] = getattr(record, 'battery_level', None)

# Set up logger
logger = logging.getLogger("RandomEventLogger")
logger.setLevel(logging.DEBUG)

logHandler = logging.StreamHandler()
formatter = CustomJsonFormatter('%(asctime)s %(message)s')
logHandler.setFormatter(formatter)
logger.addHandler(logHandler)

log_message = "This is an informational message."

# Ensure device_id=100 only gets logged at most once every 30 minutes
COOLDOWN_SECONDS = 30 * 60
last_device_100_time = 0.0  # epoch seconds; 0 means "never logged yet"

try:
    while True:
        now = time.time()

        if (now - last_device_100_time) >= COOLDOWN_SECONDS:
            device_id = 100
            last_device_100_time = now
        else:
            device_id = random.randint(2, 99)

        battery_level = random.randint(1, 100)  # integer percent from 1 to 100

        logger.info(
            log_message,
            extra={
                'device_id': device_id,
                'battery_level': battery_level
            }
        )
        time.sleep(1)
except KeyboardInterrupt:
    print("Logging stopped by user...")
