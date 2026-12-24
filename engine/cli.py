"""Interface JSON locale; le registre doit etre sauvegarde avant narration."""
import json
import sys
from dataclasses import asdict
from .ledger import Ledger
from .checks import resolve
from .magic import threshold

def execute(request, ledger):
    action=request["action"]
    if action=="arbitrated_effect":
        from .arbitrated_rules import (glue_release_threshold, fog_effect, titillando,
            charm_available, rounded_gain, resistance_interval, duel_practice_bonus,
            animagus_creation_cost, nonnegative_gain)
        effects = {"glue": glue_release_threshold, "fog": fog_effect,
                   "titillando": titillando, "charm_available": charm_available,
                   "rounded_gain": rounded_gain, "resistance_interval": resistance_interval,
                   "duel_practice_bonus": duel_practice_bonus, "animagus_cost": animagus_creation_cost,
                   "nonnegative_gain": nonnegative_gain}
        effect = request["effect"]
        if effect not in effects:
            raise ValueError("Unknown arbitrated effect")
        result = effects[effect](**request.get("options", {}))
        return {"effect": effect, "value": list(result) if isinstance(result, tuple) else result}
    if action=="potion_check":
        from .potions import potion_threshold
        target = potion_threshold(request["skill"], request["malus"], request.get("modifier", 0))
        entry = ledger.resolve(request["id"], 100, secret=request.get("secret", False))
        return asdict(resolve(target, entry.result))
    if action=="purchase_quote":
        from .economy import to_noises, from_noises, purchase_balance
        wallet = request["wallet"]
        if set(wallet) != {"G", "M", "N"}:
            raise ValueError("Portefeuille invalide")
        balance = to_noises(gallion=wallet["G"], mornille=wallet["M"], noise=wallet["N"])
        price = request["confirmed_price_noises"]
        remaining = purchase_balance(balance, price)
        coins = from_noises(remaining)
        return {"before_noises": balance, "price_noises": price,
                "after_noises": remaining, "wallet": {"G": coins["gallion"],
                "M": coins["mornille"], "N": coins["noise"]}}
    if action=="plan_window":
        from .timeline import Event, campaign_window
        plan = campaign_window(request["state"], request["start"], request["end"],
                               confirmed_events=[Event(**event) for event in request.get("events", [])],
                               calendar=request.get("calendar"))
        return {**plan, "planned":[asdict(event) for event in plan["planned"]],
                "stop":asdict(plan["stop"]) if plan["stop"] else None}
    if action=="roll":
        entry=ledger.resolve(request["id"],request.get("sides",100),secret=request.get("secret",False))
        return asdict(entry)
    if action in ("check","spell"):
        target=request["threshold"] if action=="check" else threshold(**request["spell"])
        if type(target) is not int:
            raise ValueError("Seuil invalide")
        entry=ledger.resolve(request["id"],100,secret=request.get("secret",False))
        return asdict(resolve(target,entry.result))
    if action=="opposition":
        from .opposition import compare
        first, second = request["first_threshold"], request["second_threshold"]
        tie = request.get("tie", "unresolved")
        if type(first) is not int or type(second) is not int:
            raise ValueError("Seuil invalide")
        if tie not in ("first", "second", "unresolved"):
            raise ValueError("Departage invalide")
        key = request["id"]
        secret = request.get("secret", False)
        a = resolve(first, ledger.resolve(key+"/first",100,secret=secret).result)
        b = resolve(second, ledger.resolve(key+"/second",100,secret=secret).result)
        return {"first":asdict(a),"second":asdict(b),"winner":compare(a,b,tie=tie)}
    if action=="innate":
        from .magic import innate
        skill=request["skill"]
        opposed=request.get("opposed",False)
        if type(opposed) is not bool:
            raise ValueError("Opposition invalide")
        innate(skill,opposed=opposed,value=1 if opposed else None)
        value=ledger.resolve(request["id"],100,secret=request.get("secret",False)).result if opposed else None
        return innate(skill,opposed=opposed,value=value)
    if action=="silent":
        options=dict(request["spell"])
        options["modifier"]=options.get("modifier",0)-30
        return execute({**request,"action":"spell","spell":options},ledger)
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
    if action=="fougue":
        from .fougue import validate, reverse_d100
        points=request["points"]
        validate(points)
        if not points:
            raise ValueError("Fougue insuffisante")
        value=ledger.resolve(request["id"],100,secret=request.get("secret",False)).result
        return {"remaining":points-1,"original":value,"reversed":reverse_d100(value)}
    if action=="experience":
        score,intelligence,cap=(request[k] for k in ("score","intelligence","cap"))
        eligible=request["eligible"]
        if any(type(x) is not int for x in (score,intelligence,cap)) or not 0<=score<=cap<=100 or not 0<=intelligence<=100 or type(eligible) is not bool:
            raise ValueError("Parametres invalides")
        if not eligible or score==cap:
            return {"roll":None,"gain":0,"score":score}
        key=request["id"]
        secret=request.get("secret",False)
        value=ledger.resolve(key+"/check",100,secret=secret).result
        success=value<=intelligence if score>=90 else value>score
        gain=min(cap-score,1 if score>=90 else ledger.resolve(key+"/gain",6,secret=secret).result+1) if success else 0
        return {"roll":value,"gain":gain,"score":score+gain}
    if action=="school_period":
        year=request["years_taught"]
        if type(year) is not int or not 1<=year<=7:
            raise ValueError("Annee invalide")
        value=ledger.resolve(request["id"],6 if year<=2 else 4,secret=request.get("secret",False)).result
        return {"gain":value+int(year<=4)}
    if action=="extreme":
        from .extreme import Formula
        penalty=Formula(**request["formula"]).penalty(**request.get("mastery",{}))
        return execute({**request,"action":"spell","spell":{**request["spell"],"penalty":penalty}},ledger)
    if action=="initiative_fougue":
        from .duel import Initiative
        from .fougue import validate
        points=request["points"]
        validate(points)
        if not points:
            raise ValueError("Fougue insuffisante")
        previous=Initiative(**request["previous"])
        value=ledger.resolve(request["id"],6,secret=request.get("secret",False)).result
        return {"initiative":asdict(Initiative(previous.priority,previous.score-previous.die+value+2,value)),"remaining":points-1}
    if action in ("damage","recover","weekly_recovery"):
        from .health import Health,damage,recover
        from dataclasses import replace
        state=Health(**request["health"])
        if action=="damage":
            state,shock=damage(state,**request["options"])
            return {"health":asdict(state),"shock":shock,"status":state.status}
        if action=="recover":
            state=recover(state,**request["options"])
        else:
            mode=request["mode"]
            if mode not in ("normal","bed","hospital"):
                raise ValueError("Mode invalide")
            if state.status!="dead" and state.hp<state.maximum:
                key=request["id"]
                secret=request.get("secret",False)
                gain=ledger.resolve(key+"/1",6 if mode=="bed" else 3,secret=secret).result
                if mode=="hospital":
                    gain+=ledger.resolve(key+"/2",3,secret=secret).result
                state=replace(state,hp=min(state.maximum,state.hp+gain))
        return {"health":asdict(state),"status":state.status}
    if action=="protection_duration":
        value=ledger.resolve(request["id"],8,secret=request.get("secret",False)).result
        return {"hours":value+(4 if request.get("extreme",False) else 2)}
    if action=="brawl_damage":
        from .combat import brawl_damage
        from itertools import count
        index=count(1)
        def roller(sides):
            return ledger.resolve(request["id"]+"/damage/"+str(next(index)),sides,secret=request.get("secret",False)).result
        return {"damage":brawl_damage(**request["combat"],roller=roller),"nonlethal":True}
    raise ValueError("Action inconnue")

def public_result(request, result, ledger):
    """Only explicitly public, non-planning results may reach the player."""
    if request.get("secret", False) is not False or request["action"] == "plan_window":
        return None
    key = request["id"]
    if any(e["secret"] for e in json.loads(ledger.serialize())
           if e["id"] == key or e["id"].startswith(key + "/")):
        return None
    return result

def main():
    request=json.load(sys.stdin)
    ledger=Ledger.load(json.dumps(request["ledger"]))
    from .operations import resolve_once
    operations=request["operations"]
    result=resolve_once(request["request"],ledger,operations)
    json.dump({"result":result,"ledger":json.loads(ledger.serialize()),"operations":operations,"public_result":public_result(request["request"],result,ledger)},sys.stdout,allow_nan=False)

if __name__=="__main__":
    main()
