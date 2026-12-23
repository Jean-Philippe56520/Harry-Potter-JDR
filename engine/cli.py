"""Interface JSON locale; le registre doit etre sauvegarde avant narration."""
import json
import sys
from dataclasses import asdict
from .ledger import Ledger
from .checks import resolve
from .magic import threshold

def execute(request, ledger):
    action=request["action"]
    if action=="roll":
        entry=ledger.resolve(request["id"],request.get("sides",100),secret=request.get("secret",False))
        return asdict(entry)
    if action in ("check","spell"):
        target=request["threshold"] if action=="check" else threshold(**request["spell"])
        if type(target) is not int:
            raise ValueError("Seuil invalide")
        entry=ledger.resolve(request["id"],100,secret=request.get("secret",False))
        return asdict(resolve(target,entry.result))
    raise ValueError("Action inconnue")

def main():
    request=json.load(sys.stdin)
    ledger=Ledger.load(json.dumps(request["ledger"]))
    result=execute(request["request"],ledger)
    json.dump({"result":result,"ledger":json.loads(ledger.serialize())},sys.stdout)

if __name__=="__main__":
    main()
