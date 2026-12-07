from enum import IntEnum


class AuditCadenceCreateIntervalMinutesType1(IntEnum):
    VALUE_15 = 15
    VALUE_60 = 60

    def __str__(self) -> str:
        return str(self.value)
