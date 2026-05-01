import os
import time
import platform
current_os = platform.system()
minutes = int(input("AFter how many minutes you want to shut dowm: "))
seconds = minutes * 60

print(f"Computer will shut down in {minutes} minute(s)...")
time.sleep(seconds)
if current_os == "Windows":
    os.system("shutdown /s /t 0")
elif current_os == "Linux":
    os.system("sudo shutdown now")
elif current_os == "Darwin":  # Darwin = Mac
    os.system("sudo shutdown -h now")
else:
    print("Unknown OS — could not shut down.")