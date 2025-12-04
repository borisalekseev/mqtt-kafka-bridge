# MQTT-Kafka Bridge

Async Python bridge for MQTT to Kafka message forwarding.

## Example Usage

### Configuration
`config.yaml`
```yaml
kafka:
  bootstrap_servers: "localhost:9092"
mqtt:
  host: "localhost"
  port: 1883
topics:
  - source: "sensors/#"
    destination: "iot-data"
```

### Installation
```
not published yet
```

### Usage
```
mqtt-kafka-bridge
```
