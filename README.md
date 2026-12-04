# network-dhcp-scope-utilization-reporter

Report DHCP scope utilisation from a CSV: FULL at 95%, HIGH at 85%, highest first.

Sample input is included (sample-scopes.csv).

## How to run

```sh
python3 main.py sample-scopes.csv
```

## Example output

```
DHCP scope utilization: 4 scopes
Server VLAN (10.0.5.0/24): 250 of 254 leased (98%) - FULL
Office LAN (192.168.1.0/24): 240 of 254 leased (94%) - HIGH
Guest Wi-Fi (192.168.10.0/24): 120 of 254 leased (47%) - OK
Lab Network (192.168.20.0/24): 60 of 254 leased (24%) - OK
1 scope(s) FULL, 1 HIGH.
```

Standard library only. Run the tests with `python3 -m unittest discover`.
