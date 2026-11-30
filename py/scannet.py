import subprocess
result = subprocess.check_output("netsh wlan show network mode=bssid", shell=True).decode(errors="ignore")
print(result)