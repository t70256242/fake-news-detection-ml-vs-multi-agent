

from enum import Enum, auto


class ExperimentStatus(Enum):

    INITIALIZED = auto()

    RUNNING = auto()

    COMPLETED = auto()

    FAILED = auto()


class StageStatus(Enum):

    PENDING = auto()

    RUNNING = auto()

    COMPLETED = auto()

    FAILED = auto()
