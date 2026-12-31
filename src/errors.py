class DataError(Exception):
    """Raised when the cleaned dataset is missing or invalid."""


class ModelError(Exception):
    """Raised when model artifacts are missing or invalid."""