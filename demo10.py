host = "127.0.0.1"
port = 80
auth = False

if host == "127.0.0.1" and port == 80 and auth:
    print("Localhost access granted!")
elif port == 80 and auth:
    print("Guest access granted!")
else:
    print("Access denied.")

primary_up = False
secondary_up = True

if primary_up and secondary_up:
    print("Both servers are up.")
else:
    print("One or both servers are down.")