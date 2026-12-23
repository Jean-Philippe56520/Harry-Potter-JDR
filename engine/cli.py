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
    if action=="resistance":
        from .resistance import resistance
        a,p=request["active"],request["passive"]
        if type(a) is not int or type(p) is not int:
            raise ValueError("Caracteristiques invalides")
        target=50+5*(a-p)
        value=None if target<=0 or target>=100 else ledger.resolve(request["id"],100,secret=request.get("secret",False)).result
        return asdict(resistance(a,p,value))
    if action=="initiative":
        from .duel import initiative
        options=request["initiative"]
        initiative(**options,value=1)
        value=ledger.resolve(request["id"],6,secret=request.get("secret",False)).result
        return asdict(initiative(**options,value=value))
    if action=="learning":
        from .progression import learning
        options=request["learning"]
        learning(**options,value=1)
        value=ledger.resolve(request["id"],100,secret=request.get("secret",False)).result
        return asdict(learning(**options,value=value))
    raise ValueError("Action inconnue")

def main():
    request=json.load(sys.stdin)
    ledger=Ledger.load(json.dumps(request["ledger"]))
    result=execute(request["request"],ledger)
    json.dump({"result":result,"ledger":json.loads(ledger.serialize())},sys.stdout)

if __name__=="__main__":
    main()
