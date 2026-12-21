import json
import urllib.error
import urllib.request

def fetch_ip_info():
    response = urllib.request.urlopen("https://ipinfo.io/json", timeout = 30)
    data = json.load(response)
    if not(data.get("ip") in [None, ""] or data.get("org") in [None, ""]):
        separate = data["org"].split(" ", 1)

        if len(separate) == 2:
            return {"ip": data["ip"],"asn": separate[0],"network": separate[1], "org": data["org"]}
        else:
            raise ValueError("Missing network name")
    else:
        raise ValueError("Missing key or value")


a = fetch_ip_info()
print(f"ip: {a['ip']}\nasn: {a['asn']}\nnetwork: {a['network']}\norg: {a['org']}")