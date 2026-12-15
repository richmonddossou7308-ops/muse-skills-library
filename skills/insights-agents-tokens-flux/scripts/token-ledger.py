#!/usr/bin/env python3
"""Agrege un registre CSV d'activite agents: tokens par activite/modele/projet."""
import csv, sys, argparse, json
from collections import defaultdict
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("csv"); ap.add_argument("--projet"); ap.add_argument("--depuis"); ap.add_argument("--json",action="store_true")
    a=ap.parse_args()
    rows=list(csv.DictReader(open(a.csv,encoding="utf-8")))
    rows=[r for r in rows if (not a.projet or r.get("projet")==a.projet) and (not a.depuis or r.get("date","")>=a.depuis)]
    def tok(r): return int(r.get("tokens_entree") or 0)+int(r.get("tokens_sortie") or 0)
    by_act=defaultdict(int); by_mod=defaultdict(int); total=0; lignes=0; fermes=0
    for r in rows:
        t=tok(r); total+=t; by_act[r.get("activite","?")]+=t; by_mod[r.get("modele","?")]+=t
        lignes+=int(r.get("lignes_changees") or 0); fermes+=int(r.get("findings_fermes") or 0)
    reprise=by_act.get("reprise",0); explo=by_act.get("exploration",0)
    res={"taches":len(rows),"tokens_total":total,"par_activite":dict(by_act),"par_modele":dict(by_mod),
         "reprise_pct":round(100*reprise/total,1) if total else 0,
         "exploration_pct":round(100*explo/total,1) if total else 0,
         "tokens_par_ligne":round(total/lignes) if lignes else None,
         "tokens_par_finding_ferme":round(total/fermes) if fermes else None}
    if a.json: print(json.dumps(res,ensure_ascii=False,indent=1))
    else:
        print(f"taches: {res['taches']}  tokens: {total}")
        for k,v in sorted(by_act.items(),key=lambda x:-x[1]): print(f"  {k}: {v} ({100*v//max(total,1)}%)")
        print(f"reprise: {res['reprise_pct']}% (alerte >25)  exploration: {res['exploration_pct']}% (alerte >40)")
        print(f"tokens/ligne nette: {res['tokens_par_ligne']}  tokens/finding ferme: {res['tokens_par_finding_ferme']}")
    return 0
if __name__=="__main__": sys.exit(main())
