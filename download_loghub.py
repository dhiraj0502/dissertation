import os
import requests

url = "https://raw.githubusercontent.com/logpai/loghub/master/HDFS/HDFS_2k.log"
filename = "HDFS_2k.log"

if not os.path.exists(filename):
    print("Downloading dataset...")
    r = requests.get(url)
    r.raise_for_status()
    with open(filename, 'wb') as f:
        f.write(r.content)
    print(f"Downloaded {filename}")
else:
    print(f"{filename} already exists.")
