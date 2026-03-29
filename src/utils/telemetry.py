import logging
import json
import uuid
from datetime import datetime
from functools import wraps

class JSONFormatter(logging.Formatter):
    """
    JSON Formatter for distributed tracing and structured logging.
    FAANG-level observability pattern.
    """
    def format(self, record):
        log_record = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat() + "Z",
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "funcName": record.funcName,
            "lineNo": record.lineno,
            "trace_id": getattr(record, 'trace_id', 'N/A')
        }
        if record.exc_info:
            log_record["exception"] = self.formatException(record.exc_info)
        return json.dumps(log_record)

def setup_telemetry(log_level="INFO"):
    logger = logging.getLogger()
    logger.setLevel(log_level)
    
    # Remove existing handlers
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(JSONFormatter())
    logger.addHandler(console_handler)
    return logger

def trace_execution(func):
    """Decorator to inject a trace ID and log execution lifecycle."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        trace_id = str(uuid.uuid4())
        logger = logging.getLogger(func.__module__)
        # Inject trace_id into log records
        adapter = logging.LoggerAdapter(logger, {'trace_id': trace_id})
        
        adapter.info(f"Execution started for {func.__name__}")
        try:
            result = func(*args, **kwargs)
            adapter.info(f"Execution completed for {func.__name__} successfully")
            return result
        except Exception as e:
            adapter.error(f"Execution failed for {func.__name__}: {str(e)}")
            raise e
    return wrapper
