"""Read campaign transaction inputs at one immutable Git revision."""
import json
import re
from .persistence import PATHS
from .save import LEDGER_PATH
from .complete_save import OPERATIONS_PATH
from .ledger import Ledger
from .operations import validate_operations

def load_snapshot(sha, read):
    if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Immutable Git SHA required")
    files = {path: read(path, sha) for path in (*PATHS, LEDGER_PATH, OPERATIONS_PATH)}
    if any(not isinstance(value, str) or not value.strip() for value in files.values()):
        raise ValueError("Incomplete campaign snapshot")
    ledger = files[LEDGER_PATH]
    Ledger.load(ledger)
    operations = json.loads(files[OPERATIONS_PATH])
    validate_operations(operations)
    return sha, {path: files[path] for path in PATHS}, ledger, operations
