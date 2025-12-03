import os
import shutil
import time
from datetime import datetime

source = r"\\10.168.155.26\Release\Data\Results\Result\TMCMACLPTC"
destination = r"\\10.168.155.26\Release\Data1\Results\Result\TMCMACLPTC"
log_file = r"C:\Users\war4kor\Desktop\movelogs.txt"

# Create destination if not exists
os.makedirs(destination, exist_ok=True)

with open(log_file, "a") as log:
    log.write("\n---- File Move Log: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " ----\n")

    for file in os.listdir(source):
        if file.lower().endswith(".json"):
            src = os.path.join(source, file)
            dst = os.path.join(destination, file)

            shutil.move(src, dst)
            print(f"Moved: {file}")

            # Log the filename
            log.write(f"Moved: {file}\n")

            # # Add 1 second delay
            # time.sleep(0.)

print("✔️ JSON files moved with 1-second delay and logged!")
