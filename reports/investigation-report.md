# IoT Forensic Investigation Report

## Case Background

Simulated investigation of a suspected residential
burglary on 16 March 2025.

## Investigation Objectives

- Examine IoT device activity.
- Identify anomalous security events.
- Reconstruct the incident timeline.
- Correlate multiple evidence sources.

## Combined Evidence Timeline

All timestamps are recorded in UTC.

| Timestamp | Source | Activity |
|---|---|---|
| 02:14:33 | Alexa | Alarm disarm command |
| 02:15:01 | Smart Lock | Unlocked |
| 02:15:08 | Alexa | Door unlock command |
| 02:15:22 | Doorbell | Motion detected |
| 02:16:01 | Doorbell | Live view accessed |
| 02:16:05 | Smart Home | Device turned on |
| 02:44:15 | Doorbell | Motion detected |
| 02:44:33 | Smart Lock | Locked |
| 02:44:51 | Alexa | Door lock command |
| 02:45:12 | Smart Home | Device turned off |
| 02:45:18 | Alexa | Lights off command |

## Temporal Analysis

The smart lock recorded an access window of
29 minutes and 32 seconds.

Timestamp discrepancies were identified between
independent IoT platforms.

Original timestamps were preserved because exact
clock offsets were not independently verified.

## User Activity Analysis

User1's PIN was associated with the door access
events. Credential usage does not conclusively
identify the individual responsible.

## Conclusion

All three evidence sources corroborate anomalous
activity around 02:15 UTC.

The findings establish a potential incident window
but do not prove criminal responsibility.

## Limitations

- Simulated educational evidence.
- Clock offsets not independently verified.
- Personal identity not conclusively established.
- Original JSON evidence not included in repository.
