---
name: can-dbc-matrix
description: "Convert CAN .dbc files to canmatrix JSON and analyse messages, signals, ECUs, arbitration IDs and frame decoding from that JSON only. Use when a .dbc/CANdb/CAN matrix, candump or vehicle bus database is mentioned. Not for live bus capture hardware setup or modifying vehicle safety messages."
---

# CAN DBC Matrix Analysis

Source: kitdy/automotive-agent-skills can-dbc-matrix (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use for any analysis of a CAN database file or decoding frames against it.
Not for injecting frames into a live vehicle or altering safety-related
messages; analysis and bench decoding only.

## Mandatory workflow
1. Verify canmatrix is available before conversion; note version.
2. Convert the .dbc to JSON with full export (ECUs, attributes, value
   tables, defines): canconvert with --jsonExportAll.
3. Analyse only the resulting JSON. Raw .dbc text is not the analysis
   source: parsing it ad hoc misses multiplexing, value tables and
   extended IDs.

## JSON structure to use
- messages: frames with arbitration ID, DLC, cycle time, transmitter,
  signals (start bit, length, byte order, signedness, factor, offset,
  min/max, unit, receivers, multiplexor role).
- ecus: nodes and their transmitted/received messages.
- value_tables: named enumerations for signal raw values.
- attributes/defines: baudrate, CAN FD data baudrate, network attributes.

## Core tasks
- List messages sorted by ID with transmitter and cycle time; flag
  duplicate IDs and overlapping signal bit ranges within a frame.
- Look up a signal: full scaling physical = raw*factor + offset, unit,
  valid range, value table, which ECUs send/receive it.
- Decode a candump frame: match ID, extract bits honouring Intel
  (little-endian) vs Motorola (big-endian) start-bit conventions,
  apply factor/offset, map value tables, handle multiplexed signals by
  reading the multiplexor first.
- Bus load estimate: sum over messages of frame bits (overhead + DLC*8,
  plus stuff bits estimate) * frequency / baudrate.
- Diff two DBC versions: added/removed messages and signals, changed
  scaling or IDs: report as a table, these break loggers silently.

## Bit extraction discipline
- State byte order per signal; Motorola start bit is the MSB position,
  a classic off-by-convention bug source.
- Signed signals: two's complement after extraction, before scaling.
- Verify decode against a known frame/value pair when available.
- Extended (29-bit) vs standard (11-bit) IDs: keep the flag separate
  from the numeric ID.

## Example decode
Frame ID 0x316, data 00 00 5A 1E ...; signal EngineSpeed start bit 16,
length 16, Intel, factor 0.25 rpm/bit: raw 0x1E5A = 7770, physical
1942.5 rpm. Report raw, factor, offset and unit with every decode.

## Output format
Tables for messages/signals; for decodes show ID, raw bytes, each signal
raw and physical value with unit. State DBC filename/version and baudrate
assumptions. Flag signals whose physical value exceeds DBC min/max.

## Pitfalls
- Analysing raw .dbc with regex and missing multiplexed signal groups.
- Forgetting factor/offset or applying offset before sign extension.
- Assuming 500 kbit/s: read baudrate from the database/attributes.
- Treating a DBC from one model year as valid for another.
