"""`prc-client`: A flexible, feature-rich Python API client for the ER:LC private server API."""

from . import v1, v2, utils, exceptions
from .users import FullUser, UsernameUser, IdUser
from .command import cmd, Command
from .policy import CommandPolicy
from .logs import JoinLog, KillLog, CommandLog, ModCall
from .base_client import MapType

__all__ = [
    "v1", "v2", "utils", "exceptions",
    "FullUser", "UsernameUser", "IdUser",
    "JoinLog", "KillLog", "CommandLog", "ModCall",
    "cmd", "Command", "CommandPolicy", "MapType"
]

import logging
logging.getLogger(__name__).addHandler(logging.NullHandler())