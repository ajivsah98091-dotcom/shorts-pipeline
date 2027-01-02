"""private_check.py     finds private details in the tracked text files and in the newest commit messages before a push. This repo is public.
Names are stored as hashes so that the check itself shows none. Exit 1 = clean it first (CLAUDE.md, section PUBLIC REPO)."""
import hashlib,re,subprocess,sys
NAMES={"d5aaa8fac2d5506a","056d4a0613a60a96","8e7e8901db71e436"}
RULES=[("email",re.compile(r'\b[\w.+-]+@(?!users\.noreply\.github\.com|anthropic\.com)[\w-]+\.(?:com|de|net|org|io|in)\b')),
       ("session link",re.compile(r'claude\.ai/(?:code|chat|share)/\w+|\bsession_0\w{15,}')),
       ("quote of a person",re.compile(r'\b(?:[Oo]wner|[Hh]e|[Uu]ser)(?: said| says| wrote| asked)?(?:,? 20\d\d-\d\d-\d\d[^"\n]{0,20})?: ?["“]'))]
def look(where,text):
    n=0
    for i,l in enumerate(text.split("\n"),1):
        hit=[k for k,r in RULES if r.search(l)]
        if any(hashlib.sha256(w.lower().encode()).hexdigest()[:16] in NAMES for w in set(re.findall(r'[^\W\d_]+',l))): hit.append("name")
        if hit: n+=1; print(f"{where}:{i}: {', '.join(hit)}: {l.strip()[:110]}")
    return n
def git(*a): return subprocess.run(["git",*a],capture_output=True,check=True).stdout
top=git("rev-parse","--show-toplevel").decode().strip(); bad=0
for f in git("-C",top,"ls-files","-z").decode().split("\0"):
    if not f or f.startswith("lab3d/maps/"): continue
    try: b=open(f"{top}/{f}","rb").read()
    except (FileNotFoundError,IsADirectoryError): continue
    if b"\0" not in b[:8000]: bad+=look(f,b.decode("utf-8","replace"))
new=git("log","--no-merges","--format=%H%n%B","origin/main..HEAD").decode() if subprocess.run(["git","rev-parse","-q","--verify","origin/main"],capture_output=True).returncode==0 else ""
bad+=look("commit messages",re.sub(r'(?m)^Claude-Session: .*$','',new))
print("PRIVATE CHECK:","FAIL, %d lines"%bad if bad else "PASS"); sys.exit(bool(bad))
