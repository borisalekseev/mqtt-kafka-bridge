from typing import Any

from aiomqtt.message import Message as MQTTMessage
from pydantic import BaseModel


class KafkaMQTTMessage(BaseModel):
    topic: str
    value: Any

    @classmethod
    def from_mqtt(cls, message: MQTTMessage) -> "KafkaMQTTMessage":
        return cls(
            topic=message.topic
            if isinstance(message.topic, str)
            else message.topic.value,
            value=message.payload,
        )
