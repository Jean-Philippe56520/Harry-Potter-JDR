"""Transactional gateway for public, ordinary d100 fougue checks."""
import re
from .checks import Check
from .session import prepare_general_fougue, prepare_general_fougue_application

def reserve(document):
    values = re.findall(r"\bfougue\s*([0-5])/5\b", document, re.IGNORECASE)
    if len(values) != 1:
        raise ValueError("Unique active reserve required")
    return int(values[0])

prepare_fougue = prepare_general_fougue

def apply_fougue(request, expected_head, previous, old_ledger, old_operations, **options):
    result, tx = prepare_general_fougue_application(
        request, expected_head, previous, old_ledger=old_ledger,
        old_operations=old_operations, **options)
    return Check(**result), tx
