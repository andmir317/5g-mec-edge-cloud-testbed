# System architecture

```mermaid
flowchart LR
    UE[UERANSIM UE\nue-ns / uesimtun0\n10.45.0.3] --> GNB[UERANSIM gNB]
    GNB -->|N2 / SCTP| AMF[Open5GS AMF]
    GNB -->|N3 / GTP-U| UPF[Open5GS UPF]
    AMF --> CORE[Open5GS 5G Core\nNRF / SCP / SMF / UDM / AUSF]
    CORE --> UPF
    UPF -->|N6 / local path| RPI[Raspberry Pi 5\nFastAPI + MobileNetV2]
    UPF -->|N6 / internet| AWS[AWS EC2 t3.small\nFastAPI + MobileNetV2]
```

## Experimental network parameters

| Element | Value |
|---|---|
| PLMN | 999/70 |
| TAC | 1 |
| Slice | SST 1 |
| UE namespace | `ue-ns` |
| UE TUN interface | `uesimtun0` |
| UE IP address | `10.45.0.3` |
| Open5GS gateway | `10.45.0.1` |
| Host veth | `10.200.1.1/24` |
| UE veth | `10.200.1.2/24` |
| API port | 8000 |

The Raspberry Pi acts as a functional MEC-style edge host. The testbed does not implement the complete ETSI MEC orchestration chain (MEO–MEPM–VIM).
