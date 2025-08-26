import re

def detect_anomalies(text:str):
    return {
        'errors': re.findall(r'^ERROR.*', text, flags=re.MULTILINE),
        'warnings': re.findall(r'^WARNING.*', text, flags=re.MULTILINE),
        'total_lines': len(text.splitlines())
    }
