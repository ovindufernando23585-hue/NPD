ips = ['192.168.10.1', "192.168.10.2"]
source_ip = "192.168.10.5"
if source_ip in ips:
    print("Source IP is allowed.")
else:
    print("Source IP is not allowed.")
