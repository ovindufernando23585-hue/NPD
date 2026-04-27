ips = ["10.1.1.1", "10.1.1.2", "10.1.1.3"]

print("starting sweep...")

for ip in ips:
    print(f"pinging {ip}...")

print("sweep complete!")