from aiomqtt import Client as MQTTClient
from faststream.kafka import KafkaBroker

from mqtt_kafka_bridge.kafka_message import KafkaMQTTMessage


class Bridge:
    def __init__(
        self,
        *,
        kafka_broker: KafkaBroker,
        mqtt_topic: str,
        kafka_topic: str,
        mqtt_host: str,
        mqtt_port: int,
    ) -> None:
        self.kafka_broker = kafka_broker
        self.mqtt_topic = mqtt_topic
        self.kafka_topic = kafka_topic
        self.mqtt_host = mqtt_host
        self.mqtt_port = mqtt_port

    async def run(self) -> None:
        async with MQTTClient(self.mqtt_host, self.mqtt_port) as mqtt_client:
            await mqtt_client.subscribe(self.mqtt_topic)
            async for message in mqtt_client.messages:
                await self.kafka_broker.publish(
                    KafkaMQTTMessage.from_mqtt(message),
                    self.kafka_topic,
                )
