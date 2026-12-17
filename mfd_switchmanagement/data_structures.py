# Copyright (C) 2025 Intel Corporation
# SPDX-License-Identifier: MIT
"""Data structures."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, Optional


class State(Enum):
    """States."""

    ENABLE = "enable"
    DISABLE = "disable"


class ETSMode(Enum):
    """ETS Modes."""

    WRR = "wrr"
    STRICT = "strict"


class PortChannelProtocol(Enum):
    """Protocols of port-channel aggregation."""

    STATIC = "static"
    LACP = "lacp"


@dataclass
class PortChannelMember:
    """Member port of a port-channel.

    :param name: port name as reported by the switch
    :param active: True when the port is bundled and actively used by the port-channel
    :param flags: raw state flags reported by the switch for this member
    """

    name: str
    active: bool
    flags: str


@dataclass
class PortChannel:
    """Port-channel configured on a switch.

    :param id: port-channel number
    :param is_up: True when the port-channel is up
    :param protocol: aggregation protocol, None when the switch does not report it (e.g. no members)
    :param members: member ports by name
    """

    id: int
    is_up: bool
    protocol: Optional[PortChannelProtocol] = None
    members: Dict[str, PortChannelMember] = field(default_factory=dict)


@dataclass
class PortOctets:
    """Octet counters of a port."""

    in_octets: int
    out_octets: int
