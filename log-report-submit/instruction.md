An Apache-style access log is stored at `/app/access.log`. Each line begins with the
client IP address as its first whitespace-separated field and contains a quoted request
line such as `"GET /index.html HTTP/1.1"`.

Analyze the log and write a summary report to `/app/report.json`. The report must be a
single JSON object containing these three keys:

- `total_requests` (integer): the total number of request lines in the log.
- `unique_ips` (integer): the number of distinct client IP addresses, where the client
  IP is the first whitespace-separated field on each line.
- `top_path` (string): the request path that appears most often. The request path is the
  path portion of the quoted request line (for example, `/index.html` in
  `"GET /index.html HTTP/1.1"`).

Save the JSON object to `/app/report.json`.
