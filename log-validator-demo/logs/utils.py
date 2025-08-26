import re

def detect_anomalies(log_content: str):
    errors = re.findall(r'ERROR.*', log_content)
    warnings = re.findall(r'WARNING.*', log_content)
    return {'errors': errors, 'warnings': warnings, 'total_lines': len(log_content.splitlines())}
