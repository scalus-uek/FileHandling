import re

def email_sender(text):
    pattern = r"From:\s*.*<(.+)>"
    match = re.search(pattern, text)
    if match:
        return match.group(1)
    return None

def email_recipient(text):
    pattern = r"To:\s*.*<(.+)>"
    match = re.search(pattern, text)
    if match:
        return match.group(1)
    return None

def email_subject(text):
    pattern = r"Subject:\s*(.+)"
    match = re.search(pattern, text)
    if match:
        return match.group(1)
    return None

def email_body(text):
    pattern = r"\n\n([\s\S]*)"
    match = re.search(pattern, text)
    if match:
        return match.group(1).strip()
    return None

with open('email.txt', 'r', encoding='utf-8') as file:
    content = file.read()

print("Sender:", email_sender(content))
print("Recipient:", email_recipient(content))
print("Subject:", email_subject(content))
print("Body:", email_body(content))
