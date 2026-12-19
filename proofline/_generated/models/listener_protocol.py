from enum import StrEnum


class ListenerProtocol(StrEnum):
    HTTP = "HTTP"
    HTTPS = "HTTPS"
    TCP = "TCP"
    TCP_UDP = "TCP_UDP"
    TLS = "TLS"
    UDP = "UDP"

    def __str__(self) -> str:
        return str(self.value)
