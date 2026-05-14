import re
import xml.etree.ElementTree as ET

tree = ET.parse("modified_sms_v2.xml")
root = tree.getroot()

data = ""
for sms in root.iter("sms"):
    data += sms.get("body", "") + "\n"

sent_patterns = [
    r'Your payment of ([\d,]+) RWF',
    r'([\d,]+) RWF transferred to',
    r'withdrawn ([\d,]+) RWF',
]

received_patterns = [
    r'received ([\d,]+) RWF from',
    r'bank deposit of ([\d,]+) RWF',
    r'transaction of ([\d,]+) RWF by',
]

total_sent = 0.0
sent_matches = []

for pattern in sent_patterns:
    matches = re.findall(pattern, data)
    for m in matches:
        amount = float(m.replace(",", ""))
        total_sent += amount
        sent_matches.append(amount)

total_received = 0.0
received_matches = []

for pattern in received_patterns:
    matches = re.findall(pattern, data)
    for m in matches:
        amount = float(m.replace(",", ""))
        total_received += amount
        received_matches.append(amount)

print(f"Sent transactions     : {len(sent_matches)}")
print(f"Total amount sent     : {total_sent:,.2f} RWF")
print()
print(f"Received transactions : {len(received_matches)}")
print(f"Total amount received : {total_received:,.2f} RWF")