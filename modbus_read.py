from pymodbus.client import ModbusTcpClient

client = ModbusTcpClient("192.168.50.10", port=502)

if client.connect():
    print("[+] Connected to OpenPLC Modbus TCP")

    result = client.read_coils(
        address=0,
        count=9,
        device_id=1
    )

    if not result.isError():
        print("\n[*] PLC Coil Status:")
        print("Pump output:", result.bits[0])
        print("Valve output:", result.bits[1])
        print("Unauthorized access flag:", result.bits[8])
    else:
        print("[-] Modbus read error:", result)

    client.close()
else:
    print("[-] Connection failed")

