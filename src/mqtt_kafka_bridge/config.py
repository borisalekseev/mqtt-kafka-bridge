from pydantic_settings import BaseSettings
import yaml_rs


class KafkaConfig(BaseSettings):
    bootstrap_servers: str = "localhost:9092"


class MQTTConfig(BaseSettings):
    host: str = "localhost"
    port: int = 1883


class TopicConfig(BaseSettings):
    source: str
    destination: str


class Settings(BaseSettings):
    kafka: KafkaConfig = KafkaConfig()
    mqtt: MQTTConfig = MQTTConfig()
    topics: list[TopicConfig]

    @classmethod
    def from_yaml(cls, file_path: str = "config.yaml") -> "Settings":
        with open(file_path, "rb") as f:
            config = yaml_rs.load(f.read())
        if not isinstance(config, dict):
            raise ValueError("Invalid configuration format")
        return cls(**config)
