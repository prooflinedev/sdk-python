from enum import IntEnum


class AuditCadenceConfigIntervalMinutesType3Type1(IntEnum):
    VALUE_15 = 15
    VALUE_60 = 60

    def __str__(self) -> str:
        return str(self.value)
