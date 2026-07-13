Analyze the Apache-style access log located at /app/access.log.

Generate a JSON report and save it to:

/app/report.json

The report must contain exactly these fields:

- total_requests: the total number of non-empty log entries.
- unique_ips: the number of distinct client IP addresses.
- top_path: the path requested most frequently.

Success criteria:

1. Create /app/report.json. The file must contain valid JSON with exactly the fields total_requests, unique_ips, and top_path.
2. The value of total_requests must be 6.
3. The value of unique_ips must be 3.
4. The value of top_path must be "/index.html".

You have 120 seconds to complete this task.