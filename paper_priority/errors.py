class DataError(ValueError):
    code = 2


class StateError(RuntimeError):
    code = 3
