from enum import StrEnum


class CloudWatchAlarmType(StrEnum):
    COMPOSITEALARM = "CompositeAlarm"
    METRICALARM = "MetricAlarm"

    def __str__(self) -> str:
        return str(self.value)
