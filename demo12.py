device_info = { 
    "device_name": "Router1",
    "model": 123,
    "up_time": "5 days,"
}

model_num = 456

if model_num not in device_info:
    print("access denied")

else:
    print("access granted")    
