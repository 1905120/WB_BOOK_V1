from enum import IntEnum

class ErrorLevel(IntEnum):
    SOFT_ERROR = 0
    MEDIUM_ERROR = 1
    HARD_ERROR = 2

class Error(ErrorLevel):

    def __init__(self):
        self.errors = {}

    def store_errors(self, error, error_level: ErrorLevel):
        self.errors[f'{error_level.name}-{error_level.value}'] = error


        


