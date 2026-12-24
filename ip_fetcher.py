import json
import urllib.request

def fetch_ip_info():
    response = urllib.request.urlopen("https://ipinfo.io/json", timeout = 30)
    data = json.load(response)
    ip = data.get("ip")
    org = data.get("org")
    if ip is not None and org is not None and bool(ip.strip()) and bool(org.strip()):
        separate = data["org"].split(" ", 1)

        if len(separate) == 2:
            return {"ip": data["ip"],"asn": separate[0],"network": separate[1], "org": data["org"]}
        else:
            raise ValueError("Missing network name")
    else:
        raise ValueError("Missing key or value")