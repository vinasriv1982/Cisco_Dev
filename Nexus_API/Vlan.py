import requests
from typing import Any, Dict, List


BASE_URL = "https://sbx-nxos-mgmt.cisco.com"
LOGIN_URL = f"{BASE_URL}/api/aaaLogin.json"
BD_URL = f"{BASE_URL}/api/node/mo/sys/bd.json"

USERNAME = "vinay.srivastava"
PASSWORD = "UEal8_Az-a2gbRR6"


def get_auth_cookie(session: requests.Session) -> Dict[str, str]:
    """
    Authenticate to the Nexus device and return the cookie dict.
    Uses the aaaLogin API and lets 'requests' manage the cookie jar.
    """
    payload = {
        "aaaUser": {
            "attributes": {
                "name": USERNAME,
                "pwd": PASSWORD,
            }
        }
    }

    resp = session.post(LOGIN_URL, json=payload, verify=False)
    resp.raise_for_status()

    # The Nexus API returns a token in the response, but we rely on
    # the HTTP cookie that 'requests' stores in the session.
    return session.cookies.get_dict()


def fetch_vlans_with_cookie(session: requests.Session, cookies: Dict[str, str]) -> List[Dict[str, Any]]:
    """
    Use the previously obtained cookies to query the bridge domains (BDs),
    which correspond to VLAN-related configuration on the Nexus switch.

    The query-target is passed as a query parameter while using the same cookies.
    """
    params = {
        "query-target": "children",
    }

    resp = session.get(BD_URL, params=params, cookies=cookies, verify=False)
    resp.raise_for_status()

    data = resp.json()
    # The exact structure depends on the platform. For NX-OS sandbox,
    # BDs are typically in 'imdata' list.
    return data.get("imdata", [])


def main() -> None:
    # Disable SSL warnings for the sandbox (self-signed cert)
    requests.packages.urllib3.disable_warnings()  # type: ignore[attr-defined]

    with requests.Session() as session:
        # Step 1: authenticate and capture cookie
        cookies = get_auth_cookie(session)

        # Step 2: use the same cookie to query VLAN/BD info
        vlans = fetch_vlans_with_cookie(session, cookies)

        # Simple scaffolded output
        print("Retrieved VLAN / BD entries:")
        for idx, item in enumerate(vlans, start=1):
            attrs = item.get("l2BD", {}).get("attributes", {})
            name = attrs.get("name", "N/A")
            vlan_id = attrs.get("fabEncap", "N/A")
            print(f"{idx:3d}. Name: {name:<20} Encapsulation: {vlan_id}")


if __name__ == "__main__":
    main()
