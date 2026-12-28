import json
import urllib.request

def fetch_ip_info():
    with urllib.request.urlopen("https://ipinfo.io/json", timeout = 30) as response:
        data = json.load(response)
    ip = data.get("ip")
    org = data.get("org")
    if ip is not None and org is not None and isinstance(ip, str) and isinstance(org, str) and bool(ip.strip()) and bool(org.strip()):
        ip = ip.strip()
        org = org.strip()
        separate = org.split(" ", 1)

        if len(separate) == 2:
            return {"ip": ip,"asn": separate[0],"network": separate[1], "org": org}
        else:
            raise ValueError("Missing network name")
    else:
        raise ValueError("Missing key or value")