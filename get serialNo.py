import os
import xml.etree.ElementTree as ET

XML_FOLDER = r"\\10.168.155.18\alr\LogFiles\DirectDataLink_TMC8Machining\XML_Sorted\Line_10\2025\11\09\0050_1_1_2_1\partProcessed\ES -1"

# XML_FOLDER = r"C:\Users\war4kor\Desktop"


# # Read the complete XML content as plain text
# xml_path = r"C:\Users\war4kor\Desktop\My Files\LP\Request\Request_10.168.155.72_3f66526e-85ea-4a1e-ade0-ce5de48a3ccf.xml"
textfilepath = r"C:\Users\war4kor\Desktop\My Files\LP\Request\Identifier.txt"


def writeData(data):
    with open(textfilepath, "a", encoding="utf-8") as file:
        file.write(data + "\n")


def getData(xml_path, xml_file):
    with open(xml_path, "r", encoding="utf-8") as file:
        xml_content = file.read()
        # print(xml_content)  # ✅ Prints full XML

        # Parse the XML file
        tree = ET.parse(xml_path)
        root = tree.getroot()

        # Find the 'partProcessed' element
        part_processed = root.find(".//event/partProcessed")
        part_result = root.find(".//structs/resHead")

        if part_processed is not None:
            identifier = part_processed.get("identifier")
            result = part_result.get("result")
            print("Identifier value:", identifier)
        else:
            print("partProcessed tag not found.")
        data = xml_file +":"+identifier+":"+result
        writeData(data)


# === MAIN SCRIPT ===
def main():
    xml_files = [f for f in os.listdir(XML_FOLDER)if f.startswith("Request_") if f.endswith(".xml")]

    if not xml_files:
        print("No XML files found in folder.")
        return

    for xml_file in xml_files:
        full_path = os.path.join(XML_FOLDER, xml_file)
        print (full_path)
        getData(full_path,xml_file)


if __name__ == "__main__":
    main()