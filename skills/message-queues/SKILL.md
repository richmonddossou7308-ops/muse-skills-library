---
name: message-queues
description: Design, diagnose, and safely operate brokered delivery with Kafka, RabbitMQ, and compatible queues: acknowledgements, retries, dead letters, ordering, lag, and replay.
---

# Message Queues

Design and diagnose asynchronous delivery without inventing guarantees the broker or application does not provide. Make the delivery contract explicit: who owns a message, when an effect is safe to repeat, how poison messages stop blocking progress, and how recovery avoids replaying more than intended.
Source: iuliandita/skills (MIT), text-only recovery 2026-12-11. Target versions (October 2026): Apache Kafka 4.3.1 (KRaft-only), RabbitMQ 4.3.6 / 4.2.10.

## When to use
- Designing Kafka, RabbitMQ, or compatible producer and consumer delivery behavior
- Investigating consumer lag, growing queues, duplicate effects, redeliveries, or stuck messages
- Choosing acknowledgement, retry, dead-letter, ordering, backpressure, retention, or replay rules
- Reviewing an event-driven workflow for idempotency, observability, and failure recovery

## When NOT to use
- The failing layer is unknown during a live outage; localize it first
- Building generic telemetry pipelines, alerts, SLOs, or dashboards
- Modeling a database transaction, schema, or outbox table
- Designing HTTP, GraphQL, or gRPC request contracts
- Editing Kubernetes, Terraform, or broker deployment configuration

## Workflow
### 1. State the contract before changing settings
Record producer success, broker durability, consumer acknowledgement point, retry limit, ordering scope, retention, and the permitted duplicate/loss window. "Exactly once" only applies to a stated broker-to-consumer boundary; an external side effect still needs an idempotency key or a transactional outbox/inbox protocol.

### 2. Trace one message through normal and failure paths
Trace publish -> broker acceptance -> delivery -> durable business effect -> acknowledgement/offset commit. Then trace process crash after the effect, timeout, malformed payload, dependency outage, and retry exhaustion. Place the acknowledgement only after the durable effect, and make duplicate delivery harmless.

### 3. Bound pressure and failure handling
- Limit in-flight work to consumer capacity. RabbitMQ prefetch bounds unacknowledged deliveries; Kafka consumers need bounded poll/worker handoff within the group timeout.
- Retry only transient, classified failures with capped attempts and delayed backoff. Do not immediate-requeue every failure: it can create a hot redelivery loop.
- Send exhausted, malformed, or permanently rejected messages to a dead-letter destination with original payload, stable message ID, failure reason, attempt count, and source location. A DLQ is a recovery queue: assign ownership, alerting, and a repair/replay procedure.
- Preserve order only where the broker can: Kafka orders within a partition; competing consumers, priorities, requeues, and retries can disturb RabbitMQ order. Never claim global order by default.

### 4. Diagnose from read-only evidence
Compare ingress rate, egress/ack rate, consumer count, in-flight messages, retry/redelivery rate, oldest-message age, DLQ rate, and Kafka consumer-group lag. Inspect one correlation/message ID across producer, broker, consumer, and effect records before changing prefetch, scaling consumers, resetting offsets, purging queues, or replaying data.
Read-only starting points: `kafka-consumer-groups.sh --bootstrap-server <host:port> --describe --group <group>` and `rabbitmqctl list_queues name messages_ready messages_unacknowledged consumers`.

### 5. Recover with a scoped, measurable plan
Offset reset, purge, requeue, and broad replay change delivery state. Require: scoped finite range and stop condition; baselined lag/backlog with current offsets captured; rehearsed replay with Kafka `--dry-run`; explicit approval of exact command and rollback; executed unchanged (`--dry-run` swapped for `--execute`, group with no active members); verified by re-measuring lag/backlog.

```bash
kafka-consumer-groups.sh --bootstrap-server <host:port> --describe --group <group> > offsets-before.txt
kafka-consumer-groups.sh --bootstrap-server <host:port> --group <group> \
  --topic <topic>:<partitions> --reset-offsets --to-offset <offset> --dry-run
```

## AI Self-Check
- Delivery guarantee names match the chosen producer, broker, consumer, and side-effect boundary
- Acknowledgement/offset commit follows the durable effect and a crash can safely redeliver
- Retryable and terminal errors are classified; attempts, backoff, and DLQ ownership are explicit
- Message identity and idempotency cover producer retry, redelivery, and replay
- Ordering claim is limited to the actual partition, queue, key, and consumer topology
- Backpressure limits in-flight work rather than hiding saturation with unbounded buffers
- Lag/backlog diagnosis includes ingress, egress, age, retries, and downstream latency
- Any destructive recovery action has an exact scope, expected effects, measurement, and approval

## Rules
1. Assume at-least-once delivery unless the complete boundary proves otherwise. Consumers must tolerate duplicates; producer retries need stable message IDs.
2. Make retries bounded and observable, with jitter/delay where supported; route poison messages away from the hot path.
3. Measure age as well as count.
4. Do not alter live broker state during diagnosis. Read metrics, logs, and configuration first; request approval for offset resets, purges, requeues, topology edits, or production replay.

## Broker choice notes
- Kafka: log-based, replayable, partition ordering, consumer-group lag as primary health signal.
- RabbitMQ: routing/exchanges, per-queue ordering constraints, prefetch as primary backpressure control.
- Either way: stable message IDs, bounded retries, DLQ ownership, and age-based alerting are non-negotiable.
