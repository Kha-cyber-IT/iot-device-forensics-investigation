# IoT Forensics Technical Commands

## JSON Evidence Examination

python3 -m json.tool alexa-activity-log.json

python3 -m json.tool doorbell-events.json

python3 -m json.tool smart-home-events.json

## Security Command Filtering

jq -r '.[] | select(.utterance | test("lights|door|lock|alarm";"i")) | .utterance' alexa-activity-log.json

## User Access Analysis

jq -r '.[] | select(.device | test("door|lock";"i")) | [.timestamp, .device, .event, .method, .user] | @tsv' smart-home-events.json

## Combined Timeline Reconstruction

python3 scripts/combined-timeline.py

## Evidence Preservation

Source evidence files are read without modification.
Original UTC timestamps are retained.

The original lab JSON files are required to execute
these commands and are not included in this repository.
