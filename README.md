# IoT Device Forensics Investigation

## Project Overview

A simulated forensic investigation involving a suspected
residential burglary and suspicious IoT device activity.

## Evidence Sources

- Amazon Alexa activity logs
- Video doorbell event logs
- Smart home automation logs

## Tools and Technologies

- Python
- jq
- JSON
- Linux

## Investigation Methodology

- JSON data examination
- Security event filtering
- User activity analysis
- Timeline reconstruction
- Multi-source evidence correlation
- Timestamp discrepancy analysis

## Key Findings

- Alarm disarm command at 02:14:33 UTC.
- Smart lock unlocked at 02:15:01 UTC.
- Doorbell motion detected at 02:15:22 UTC.
- Live camera accessed at 02:16:01 UTC.
- Smart lock re-locked at 02:44:33 UTC.
- Recorded access window of 29 minutes and 32 seconds.
- Access events associated with User1's PIN.

## Investigation Limitations

Original timestamps were retained.
Independent device clock offsets were not verified.
Credential usage does not establish personal identity.

## Related Projects

- [Evidence Collection](https://github.com/Kha-cyber-IT/digital-forensics-evidence-collection-case)
- [Mobile Device Forensics](https://github.com/Kha-cyber-IT/mobile-device-forensics-investigation)

## Disclaimer

This is a simulated educational forensic investigation.

## Evidence Screenshots

### Alexa JSON Examination
![Alexa JSON](screenshots/01_iot_alexa_json_log_examination.png)

### Timeline Reconstruction
![Timeline](screenshots/02_iot_timeline_reconstruction.png)

### Doorbell Event Analysis
![Doorbell](screenshots/03_iot_doorbell_event_analysis.png)

### Multi-Source Evidence Correlation
![Combined Timeline](screenshots/04_iot_combined_evidence_timeline.png)

## Technical Documentation

- [Investigation Report](reports/investigation-report.md)
- [Technical Commands](reports/technical-commands.md)
- [Python Script](scripts/combined-timeline.py)
