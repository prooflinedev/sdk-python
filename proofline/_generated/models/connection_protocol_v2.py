from enum import StrEnum


class ConnectionProtocolV2(StrEnum):
    TCP = "tcp"
    UDP = "udp"

    def __str__(self) -> str:
        return str(self.value)
