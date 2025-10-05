import re
from collections import Counter

# Path to your log file
log_file_path = "/home/alex/log_analyzer/nginx/access.log"

# Regular expression for Nginx combined log format
log_pattern = re.compile(
    r'(?P<ip>\d+\.\d+\.\d+\.\d+) - - \[(?P<date>.*?)\] "(?P<method>\S+) (?P<url>\S+) \S+" (?P<status>\d{3}) (?P<size>\d+) "(?P<referrer>.*?)" "(?P<agent>.*?)"'
)

# Counters
status_counter = Counter()
page_counter = Counter()
ip_counter = Counter()
total_requests = 0

# Read and analyze log file
with open(log_file_path, 'r') as f:
    for line in f:
        match = log_pattern.match(line)
        if match:
            total_requests += 1
            data = match.groupdict()
            status_counter[data['status']] += 1
            page_counter[data['url']] += 1
            ip_counter[data['ip']] += 1

# Print report
print(f"Total requests: {total_requests}")
print(f"404 errors: {status_counter.get('404', 0)}")
print(f"500 errors: {status_counter.get('500', 0)}\n")

print("Top 5 requested pages:")
for page, count in page_counter.most_common(5):
    print(f"{page}: {count} times")

print("\nTop 5 IP addresses making requests:")
for ip, count in ip_counter.most_common(5):
    print(f"{ip}: {count} requests")





