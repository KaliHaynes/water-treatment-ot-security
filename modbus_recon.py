from pymodbus.client import ModbusTcpClient

client = ModbusTcpClient("192.168.50.10", port=502)

if client.connect():
    print("[+] Connected to OpenPLC")

    result = client.read_coils(
        address=0,
        count=2,
        device_id=1
    )

    if not result.isError():
        print("[*] PLC Information Retrieved")
        print("Pump output:", result.bits[0])
        print("Valve output:", result.bits[1])
    else:
        print("[-] Read failed:", result)

    client.close()
else:
    print("[-] Connection failed")
