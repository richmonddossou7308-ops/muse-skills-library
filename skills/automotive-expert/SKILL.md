---
name: automotive-expert
description: Expert guidance for automotive systems, connected vehicles, fleet management, telematics, advanced driver assistance systems (ADAS), electric vehicles, and automotive software development. Use when the user mentions connected car, fleet, telematics, ADAS, CAN bus, OBD-II diagnostics, OTA updates, EV range or charging, or vehicle data platforms. Do not use for hands-on mechanical repair diagnosis; that is auto-repair-technician.
---

# Automotive Expert
Source: personamanagmentlayer/pcl automotive-expert via skills.sh (Apache-2.0, 2026), text-only adaptation; simplified examples are labelled as such.
## Core concepts
- Telematics and fleet management: position, speed, odometer, fuel/energy, driver behaviour, maintenance alerts.
- Connected car platforms: device identity, secure transport, data pipeline, storage, APIs, OTA campaign management.
- ADAS: perception, sensor fusion, driver monitoring, actuation limits, validation scenarios.
- Electric vehicles: battery management, state of charge/health, charging, thermal management, range estimation.
- V2X communication, infotainment, diagnostic systems (OBD-II and UDS).
## Technologies and standards
- Networks: CAN, LIN, FlexRay, automotive Ethernet; SOME/IP service-oriented middleware.
- Architecture: AUTOSAR Classic/Adaptive, domain and zonal controllers, central compute.
- Protocols: UDS diagnostics, J1939 heavy-duty, MQTT for telematics backends.
- Safety and security: ISO 26262 functional safety, ISO/SAE 21434 cybersecurity, secure boot and signed OTA.
- Battery management systems, computer vision for ADAS, edge computing in vehicles.
## Telemetry design pattern
- Record fields: vehicle id, timestamp, location, speed, rpm or motor speed, temperatures, battery voltage/SOC, fuel level, odometer, DTC list.
- Alert rules with thresholds and hysteresis, for example coolant above 110 C warning, 12 V battery below 12.0 V warning, any DTC critical until classified.
- Harsh driving from acceleration derivative needs filtering; raw GPS speed differences create false events.
- Health score: start 100, subtract weighted penalties, clamp at zero; publish the weights, never present the score as a physical measurement.
- Store raw events plus aggregates; fleet decisions need auditability when a driver disputes an alert.
## DTC handling
- Lookup gives description, severity and possible causes; examples P0171 system too lean, P0300 random misfire.
- Unknown codes are reported as unknown with a scan recommendation, never invented.
- Severity drives service recommendation; flashing malfunction lamp means stop and protect the catalyst.
- Freeze-frame and pending vs confirmed status belong in any serious diagnostic data model.
## EV range and charging
- Available energy = capacity kWh x SOC fraction; nominal range = energy / consumption kWh per km.
- Adjust for temperature, speed, terrain, HVAC and battery degradation; a single fixed factor is a screening estimate only.
- Charging time = energy needed / average charging power; taper above about 80 percent SOC makes peak-power math optimistic.
- Schedule optimization needs tariff windows, departure time, target SOC and charger power, with completion time checked.
- Distance between points: haversine for screening; road distance and charger availability decide real trips.
## OTA and fleet operations
- Signed packages, version compatibility matrix, staged rollout, rollback plan, battery and connectivity preconditions.
- Predictive maintenance from trends (voltage, temperature, DTC recurrence), validated against workshop outcomes.
- Route and fuel optimization must respect driver hours, payload and service windows.
- Privacy: location data minimization, retention limits, driver consent and access control.
## Best practices
- Track metrics in real time but alert on sustained conditions, not single samples.
- Separate safety-critical vehicle networks from infotainment and telematics domains.
- Test diagnostics and OTA on bench/HIL before fleet rollout.
- State simplifications: demo DTC tables and range factors are not production data.
## Success criteria
- Architecture names standards correctly, thresholds justified, EV math shows assumptions, safety/security and privacy addressed, simplifications labelled.
## Data quality and validation
- Timestamp synchronization across CAN, GPS and backend; clock drift corrupts harsh-event detection.
- Sensor plausibility ranges and stuck-value detection before analytics.
- Sampling rate matched to phenomenon: crash and dynamics need high rate, fuel level does not.
- Missing data flagged, never silently interpolated in safety or billing contexts.
## ADAS validation notes
- Scenario catalogue: cut-in, pedestrian crossing, occluded cyclist, degraded lane markings, sensor blockage.
- Metrics: false positive braking rate, detection range by object class, takeover time, operational design domain limits.
- Simulation, closed track and shadow-mode road data each answer different questions.
## Fleet example
- Delivery fleet: geofence alerts, idle time, harsh events, maintenance by odometer and DTC recurrence, charger scheduling for EV vans.
- KPIs defined before dashboards: cost per km, downtime hours, energy per delivery, incident rate.
## Reporting template
- Use case, architecture, standards, data model, alert/validation logic, safety-security-privacy, simplifications.
