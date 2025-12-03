import socket
import sys

def send_xml_to_server(host: str, port: int, xml_content: str):
    """Connects to a TCP server and sends XML content."""
    try:
        # Create a TCP/IP socket
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(5)  # 5 seconds timeout for connection
            print(f"Connecting to {host}:{port}...")
            sock.connect((host, port))
            print("Connected.")

            # Encode XML to bytes and send
            data_bytes = xml_content.encode('utf-8')
            sock.sendall(data_bytes)
            print(f"Sent {len(data_bytes)} bytes of XML data.")

            # Optional: receive server response
            try:
                response = sock.recv(4096)
                if response:
                    print("Server response:", response.decode('utf-8', errors='replace'))
            except socket.timeout:
                print("No response received (timeout).")

    except socket.gaierror:
        print("Error: Invalid host address.")
    except ConnectionRefusedError:
        print("Error: Connection refused by the server.")
    except socket.timeout:
        print("Error: Connection timed out.")
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    # Example XML content
    xml_data = """
        <?xml version="1.0" encoding="utf-8" standalone="yes"?>
        <root>
        <header eventId="0" eventName="partProcessed" version="1.0" eventSwitch="-1" contentType="3" timeStamp="2025-11-09T13:44:22.5190808+05:30">
            <location lineNo="10" statNo="50" statIdx="1" fuNo="1" workPos="2" toolPos="1" application="PLC" processName="Low pressure testing1" processNo="500" />
        </header>
        <event>
            <partProcessed identifier="JL5YDE0456" />
        </event>
        <body>
            <structArrays>
            <array name="processStringData">
                <structDef>
                <item name="name" dataType="8" />
                <item name="value" dataType="8" />
                </structDef>
                <values>
                <item name="DATA_ATEQ" value="8 Pa" />
                </values>
            </array>
            </structArrays>
            <structs>
            <resHead nioBits="0" result="1" typeNo="YFGLH     " typeVar="" />
            </structs>
        </body>
        </root>"""

    # Replace with your server's IP and port
    SERVER_HOST = "10.168.155.18"
    SERVER_PORT = 55565

    send_xml_to_server(SERVER_HOST, SERVER_PORT, xml_data)
