#!/usr/bin/env python3
"""Motifs a risque sur lignes ajoutees d'un diff. Sortie expurgee: jamais de valeur."""
import subprocess, sys, re
PATTERNS=[
 ("secret-en-dur", re.compile(r'(api[_-]?key|secret|password|passwd|token)\s*[:=]\s*["\'][^"\']{8,}["\']',re.I)),
 ("cle-privee", re.compile(r'BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY')),
 ("sql-concatene", re.compile(r'(SELECT|INSERT|UPDATE|DELETE)\b[^"\']*["\']\s*\+',re.I)),
 ("html-non-echappe", re.compile(r'(dangerouslySetInnerHTML|innerHTML\s*=|v-html)')),
 ("shell-avec-entree", re.compile(r'(exec|execSync|os\.system|subprocess\.[a-z]+)\s*\([^)]*(\+|%|format\(|f["\'])')),
 ("cors-ouvert", re.compile(r'Access-Control-Allow-Origin["\']?\s*[:=]\s*["\']\*')),
 ("eval", re.compile(r'\beval\s*\(')),
 ("verification-desactivee", re.compile(r'(verify\s*[:=]\s*false|rejectUnauthorized\s*:\s*false|insecureSkipVerify\s*:\s*true)',re.I)),
]
def main():
    if len(sys.argv)!=3: print("usage: scan-added-lines.py <base> <tete>"); return 2
    out=subprocess.run(["git","diff","-U0",f"{sys.argv[1]}...{sys.argv[2]}"],capture_output=True,text=True)
    if out.returncode: print(out.stderr.strip()); return 1
    cur=""; lineno=0; hits=0
    for line in out.stdout.splitlines():
        if line.startswith("+++ b/"): cur=line[6:]
        elif line.startswith("@@"):
            m=re.search(r'\+(\d+)',line); lineno=int(m.group(1)) if m else 0
        elif line.startswith("+") and not line.startswith("+++"):
            for name,pat in PATTERNS:
                if pat.search(line[1:]): print(f"{cur}:{lineno} [{name}] (valeur expurgee)"); hits+=1
            lineno+=1
    print(f"total motifs: {hits} (a confirmer par lecture, faux positifs possibles)")
    return 0
if __name__=="__main__": sys.exit(main())
