import logging
import random
import time
from pythonjsonlogger import jsonlogger

# Custom formatter to replace 'levelname' with 'status'
class CustomJsonFormatter(jsonlogger.JsonFormatter):
    def add_fields(self, log_record, record, message_dict):
        super().add_fields(log_record, record, message_dict)
        log_record['status'] = getattr(record, 'levelname', 'UNKNOWN')
        # Include A and B if passed in extra
        log_record['datapoint_A'] = getattr(record, 'datapoint_A', None)
        log_record['datapoint_B'] = getattr(record, 'datapoint_B', None)

# Set up logger
logger = logging.getLogger("RandomEventLogger")
logger.setLevel(logging.DEBUG)

# Set up JSON formatter with the custom 'status' field
logHandler = logging.StreamHandler()
formatter = CustomJsonFormatter('%(asctime)s %(message)s')
logHandler.setFormatter(formatter)
logger.addHandler(logHandler)

# Log levels and messages
log_levels = {
    'info': logger.info,
    'warning': logger.warning,
    'error': logger.error
}

log_messages = {
    'info': "This is an informational message.",
    'warning': "This is a warning message.",
    'error': "This is an error message."
}

# Log a random message every 1 second
try:
    while True:
        level = random.choice(list(log_levels.keys()))
        datapoint_A = random.randint(1, 1000)
        datapoint_B = round(random.uniform(1, 10), 2)  # 2 decimal precision

        log_levels[level](
            log_messages[level],
            extra={
                'datapoint_A': datapoint_A,
                'datapoint_B': datapoint_B
            }
        )
        time.sleep(1)
except KeyboardInterrupt:
    print("Logging stopped by user...")
