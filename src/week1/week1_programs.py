# Domain 2 - Sparkathon India (Week 1)
# Five Conditional & Loop Programs

print("=== Program 1: Input Validation (Conditionals) ===")
user_inputs = ["42", "-5", "abc", "100", "0"]
for raw in user_inputs:
    try:
        val = int(raw)
        if val > 0:
            print(f"Input '{raw}': VALID positive integer ({val})")
        else:
            print(f"Input '{raw}': INVALID (must be > 0)")
    except ValueError:
        print(f"Input '{raw}': INVALID (not an integer)")

print("\n=== Program 2: HTTP Status Code Classifier (Conditionals) ===")
status_codes = [200, 201, 400, 404, 500, 503]
for code in status_codes:
    if 200 <= code < 300:
        label = "SUCCESS"
    elif 400 <= code < 500:
        label = "CLIENT ERROR"
    elif 500 <= code < 600:
        label = "SERVER ERROR"
    else:
        label = "OTHER"
    print(f"HTTP {code} -> {label}")

print("\n=== Program 3: Pagination Loop (While Loop) ===")
total_items = 23
page_size = 10
page = 1
start = 0
while start < total_items:
    end = min(start + page_size, total_items)
    print(f"Page {page}: showing items {start + 1} to {end} of {total_items}")
    start += page_size
    page += 1

print("\n=== Program 4: API Rate-Limit Counter (For Loop) ===")
limit = 3
requests = ["GET /users", "GET /orders", "POST /login", "GET /profile", "DELETE /item"]
for i, req in enumerate(requests, start=1):
    if i <= limit:
        print(f"Req {i} ({req}): 200 OK ({i}/{limit})")
    else:
        print(f"Req {i} ({req}): 429 Too Many Requests (blocked)")

print("\n=== Program 5: Summary Report (Loop + Aggregation) ===")
latencies_ms = [120, 85, 210, 95, 340, 110]
slow_count = 0
for ms in latencies_ms:
    if ms > 200:
        slow_count += 1
avg_ms = sum(latencies_ms) / len(latencies_ms)
print(f"Total calls: {len(latencies_ms)} | Avg latency: {avg_ms:.1f} ms | Slow (>200ms): {slow_count}")
