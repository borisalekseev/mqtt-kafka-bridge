import asyncio
import logging

from faststream.kafka import KafkaBroker

from mqtt_kafka_bridge.bridge import Bridge
from mqtt_kafka_bridge.config import Settings

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


async def stream_bridge(kafka: KafkaBroker, mqtt) -> None: ...


async def main():
    settings = Settings.from_yaml()
    kafka_broker = KafkaBroker(settings.kafka.bootstrap_servers)

    bridges = [
        Bridge(
            kafka_broker=kafka_broker,
            mqtt_topic=topic.source,
            kafka_topic=topic.destination,
            mqtt_host=settings.mqtt.host,
            mqtt_port=settings.mqtt.port
        )
        for topic in settings.topics]

    async with kafka_broker, asyncio.TaskGroup() as tg:
        for bridge in bridges:
            tg.create_task(bridge.run())
        logger.info("MQTT-Kafka Bridge started")

if __name__ == "__main__":
    asyncio.run(main())
