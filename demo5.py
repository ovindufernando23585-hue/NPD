port = input("Enter the port number: ")

if not port.isdigit():
    print("This is a string, please enter a number")
else:
    port = int(port)


    if port == 80:
        print("HTTP Port")
    elif port == 443:
        print("HTTPS Port")
    else:
        print("Other Port")    
