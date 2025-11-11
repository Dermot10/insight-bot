from prometheus_client import Counter, Histogram

FILE_PROCESSING_FAILURES = Counter(
    "file_processing_failures_total", "Number of files failing processing"
)
FILE_EXTRACTION_ERRORS = Counter(
    "file_extraction_errors_total", "Number of file failing file extraction"
) 

OPENAI_ERRORS = Counter(
    "openai_errors_total", "Number of OpenAI processing errors"
)

FILE_PROCESSING_TIME = Histogram(
    "file_processing_seconds", "Time taken to process a file"
)
OPENAI_REQUEST_TIME = Histogram(
    "openai_request_seconds", "Time spent calling OpenAI API"
)
