username = input("Enter user:")
   
if username == "admin" :
    print("Full access Granted")

elif username =="guest" :
    print("Read-Only Access Mode")

else:
    print("Access Denied")