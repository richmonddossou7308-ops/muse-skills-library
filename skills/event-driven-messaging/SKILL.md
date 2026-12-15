---
name: event-driven-messaging
description: Use when implementing Kafka, RabbitMQ, Pulsar, or JMS producers and consumers in Spring Boot 3. Covers event contracts, idempotency, retries, dead-letter handling, ordering, and outbox delivery.
---

# Event-Driven Messaging

Design for at-least-once delivery unless the complete system proves stronger semantics.
Source: rrezartprebreza/spring-boot-skills (MIT), text-only recovery 2026-12-11.

## When to use
Implementing Kafka, RabbitMQ, Pulsar, or JMS producers and consumers in Spring Boot 3; designing event contracts; adding idempotency, retries, dead-letter handling, ordering guarantees, or transactional outbox delivery.
When NOT to use: synchronous HTTP APIs, generic broker administration/deployment, or non-Spring stacks where the framework specifics do not apply (the contract/idempotency principles still transfer).

## Event contract
- Use an immutable event envelope with `eventId`, `eventType`, `occurredAt`, `schemaVersion`, and payload.
- Treat published schemas as APIs. Add fields compatibly and never silently change meaning.
- Put correlation and causation IDs in headers or the envelope.
- Do not publish JPA entities or framework-specific serialization shapes.

## Producer rules
- Publish only after the originating state change is durable.
- Use a transactional outbox when database state and broker publication must agree.
- Use deterministic partition keys when per-aggregate ordering matters.
- Configure delivery timeout and acknowledgements explicitly.

## Consumer rules
- Make handlers idempotent with a durable processed-event record or naturally idempotent write.
- Keep the transaction boundary around the state change and idempotency marker.
- Classify transient and permanent failures before configuring retries.
- Bound retries with backoff, then route poison messages to a dead-letter destination.
- Preserve the original event, failure reason, and attempt count for replay.

## Testing
- Test serialization compatibility and handler idempotency.
- Use Testcontainers for broker integration tests.
- Test duplicate, reordered, delayed, and poison messages.

## Verification scope (from source)
The workflow fixture compiles the example consumer directly and checks duplicate delivery, concurrent invocation, and claim/effect rollback against PostgreSQL. A separate embedded KRaft test delivers duplicate records and verifies bounded poison retry, dead-letter publication, and committed offsets. The fixture wire format does not verify production JSON/schema or annotation discovery — verify those in the real application.

## Gotchas
- Assuming exactly-once because the broker supports transactions — end-to-end side effects still need idempotency.
- Retrying validation failures forever — dead-letter permanent failures promptly.
- Publishing inside a database transaction without an outbox — a crash can split state and event delivery.
- Random partition key — ordering for one aggregate is then lost.
- Deserializing directly into a JPA entity — use a versioned event contract.

## Workflow
1. Define the envelope and schema version before producer/consumer code; decide ordering scope and partition key.
2. Choose publication path: outbox if DB state and event must agree, otherwise publish after durable commit with explicit acks/timeouts.
3. Implement consumer idempotency first (processed-event record in the same transaction as the effect), then retry classification and DLQ routing.
4. Test duplicates, reordering, delays, and poison messages with Testcontainers; verify offsets/acks only advance after durable effects.

## Success criteria
Duplicate delivery produces one effect, permanent failures reach the DLQ promptly with replay metadata, per-aggregate ordering holds under the chosen key, and a crash between DB commit and publish cannot lose or split the event.

## Operational notes
- Monitor consumer lag, DLQ depth, retry rate, and oldest unprocessed event age; alert on age, not only count.
- Replay from the DLQ only after fixing the cause, with the original eventId preserved so idempotency still protects effects.
- Schema changes: add optional fields first, deploy consumers, then producers; never repurpose an existing field.
- Keep handler transactions short; external calls belong outside the DB transaction, guarded by the idempotency record.
- Correlation IDs must survive producer -> broker -> consumer -> DLQ -> replay for traceability.
- Consumer concurrency must respect ordering scope: parallelize across aggregates, serialize within one aggregate.
- Backpressure: bound prefetch/poll size so a slow downstream does not turn into unbounded in-flight work.
- Poison-message drills: periodically verify DLQ routing with a deliberately invalid event in a test environment.
- Document the delivery contract (guarantee, ordering, retry, DLQ owner) next to the event schema.
