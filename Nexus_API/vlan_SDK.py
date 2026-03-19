"""
SDK-style script to retrieve VLAN (bridge-domain) details from a Nexus switch
via NX-API REST, using the same credentials and endpoints as `Vlan.py`.

This uses a small `NexusSdkClient` wrapper so you can later swap the
implementation to a real Nexus SDK object if desired.
"""

from typing import Any, Dict, List, Optional

import requests

# Same details used in `Vlan.py`
BASE_URL = "https://sbx-nxos-mgmt.cisco.com"
LOGIN_URL = f"{BASE_URL}/api/aaaLogin.json"
BD_URL = f"{BASE_URL}/api/node/mo/sys/bd.json"

USERNAME = "vinay.srivastava"
PASSWORD = "UEal8_Az-a2gbRR6"


class NexusSdkClient:
    """
    Minimal REST-based Nexus client.

    If you have an official Nexus SDK, you can:
    - keep this interface (`get_vlans`) the same
    - replace the internals with SDK calls instead of `requests`.
    """

    def __init__(
        self,
        base_url: str,
        username: str,
        password: str,
        verify: bool = False,
        session: Optional[requests.Session] = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.username = username
        self.password = password
        self.verify = verify
        self._session = session or requests.Session()

    def login(self) -> Dict[str, str]:
        """
        Perform aaaLogin and return the cookies dictionary.
        """
        payload = {
            "aaaUser": {
                "attributes": {
                    "name": self.username,
                    "pwd": self.password,
                }
            }
        }

        resp = self._session.post(LOGIN_URL, json=payload, verify=self.verify)
        resp.raise_for_status()
        return self._session.cookies.get_dict()

    def get_vlans(self) -> List[Dict[str, Any]]:
        """
        Retrieve VLAN / Bridge Domain information via NX-API REST.
        """
        cookies = self.login()

        params = {"query-target": "children"}
        resp = self._session.get(
            BD_URL,
            params=params,
            cookies=cookies,
            verify=self.verify,
        )
        resp.raise_for_status()

        data = resp.json()
        return data.get("imdata", [])


def format_vlan_output(vlans: List[Dict[str, Any]]) -> None:
    """
    Pretty-print VLAN / BD entries.
    """
    print("Retrieved VLAN / BD entries from Nexus SDK client:")
    for idx, item in enumerate(vlans, start=1):
        attrs = item.get("l2BD", {}).get("attributes", {})
        name = attrs.get("name", "N/A")
        vlan_id = attrs.get("fabEncap", "N/A")
        print(f"{idx:3d}. Name: {name:<20} Encapsulation: {vlan_id}")


def main() -> None:
    # Disable SSL warnings for the sandbox (self-signed certificate)
    requests.packages.urllib3.disable_warnings()  # type: ignore[attr-defined]

    client = NexusSdkClient(
        base_url=BASE_URL,
        username=USERNAME,
        password=PASSWORD,
        verify=False,
    )

    vlans = client.get_vlans()
    format_vlan_output(vlans)


if __name__ == "__main__":
    main()

