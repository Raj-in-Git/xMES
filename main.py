import socket
import os
import struct

# === CONFIGURATION ===
SERVER_IP = "10.168.155.18"     # <-- change to your server IP
SERVER_PORT = 55565              # <-- change to your server TCP port
XML_FOLDER = r"C:\Users\war4kor\Desktop\My Files\LP\Request"


# === FUNCTION TO SEND XML ===
def send_xml_to_server(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        xml_data = f.read()
        # print(f"\n--- XML Content from {file_path} ---")
        # print(xml_data)
        # print("-----------------------------------")

    xml_bytes = xml_data.encode("utf-8")

    # Create 4-byte length header (little-endian)
    length_prefix = struct.pack("<I", len(xml_bytes))

    # Combine header + XML
    message = length_prefix + xml_bytes
    # Optional: some servers require null terminator
    # message += b'\x00'

    print(f"📤 Sending {os.path.basename(file_path)} "
          f"({len(xml_bytes)} bytes) to {SERVER_IP}:{SERVER_PORT} ...")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.settimeout(10)
        try:
            client.connect((SERVER_IP, SERVER_PORT))
            client.sendall(message)
            print("✅ XML sent successfully.")

            # Try reading a response (if server sends one)
            try:
                response = client.recv(4096)
                if response:
                    print("💬 Response from server:")
                    print(response.decode("utf-8", errors="ignore"))
                else:
                    print("⚠️ No response from server.")
            except socket.timeout:
                print("⏱️ No response (timeout).")

        except Exception as e:
            print(f"❌ Failed to send {file_path}: {e}")


# === MAIN SCRIPT ===
def main():
    xml_files = [f for f in os.listdir(XML_FOLDER) if f.endswith(".xml")]
    if not xml_files:
        print("No XML files found in folder.")
        return

    for xml_file in xml_files:
        send_xml_to_server(os.path.join(XML_FOLDER, xml_file))


if __name__ == "__main__":
    main()






# # Read the complete XML content as plain text
# xml_path = r"C:\Users\war4kor\Desktop\My Files\LP\Request\Request_10.168.155.72_3f66526e-85ea-4a1e-ade0-ce5de48a3ccf.xml"

# with open(xml_path, "r", encoding="utf-8") as file:
#     xml_content = file.read()

# print(xml_content)  # ✅ Prints full XML
