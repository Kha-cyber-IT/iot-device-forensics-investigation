import json

sources = [
    ('alexa-activity-log.json', 'Alexa', 'utterance'),
    ('doorbell-events.json', 'Doorbell', 'event_type'),
    ('smart-home-events.json', 'Smart Home', 'event')
]

timeline = []

for filename, source, field in sources:
    with open(filename) as f:
        for event in json.load(f):
            if event['timestamp'].startswith('2025-03-16T02'):
                timeline.append((
                    event['timestamp'],
                    source,
                    event[field]
                ))

print("COMBINED IoT FORENSIC TIMELINE (UTC)")
print("=" * 75)

for timestamp, source, event in sorted(timeline):
    print(f"{timestamp} | {source:12} | {event}")

print("=" * 75)
print("Original timestamps retained.")
print("Device clock offsets may affect event ordering.")
