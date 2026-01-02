import requests

def getIPDetails(ip_input):
    try:
        r = requests.get(f"http://ip-api.com/json/{ip_input}", timeout=5)
        r.raise_for_status()
        data = r.json()
        if data.get("status") == "fail":
            print("Lookup failed:", data.get("message"))
            return
        for key, value in data.items():
            print(f"{key}: {value}")

    except requests.exceptions.RequestException as e:
        print("Network/API error:", e)

if __name__ == "__main__":
    ip_input = input("Enter IP or domain: ").strip()
    if not ip_input:
        print("Empty input")
    else:
        getIPDetails(ip_input)
