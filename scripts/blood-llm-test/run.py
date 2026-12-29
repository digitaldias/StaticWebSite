"""Can a local model write Blood? Evidence for the post 2026-12-29-ai-agent-programming-language.
Runs against llama-server on 127.0.0.1:8089. "run.py" = python/blood-manual/blood-none, "run.py examples" = manual + examples."""
import json, os, re, subprocess, sys, time, shutil, pathlib, urllib.request
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(__file__).resolve().parent
BLOOD = os.path.expanduser("~/.blood/bin/blood")
SKILL_DIR = pathlib.Path(os.path.expanduser("~/.blood/default/share/skill"))
SKILL = "\n\n".join(f"# File: {n}\n\n" + (SKILL_DIR / n).read_text() for n in ["SKILL.md", "references/language.md", "references/errors.md", "references/traps.md"])
EXAMPLES = "\n\n".join(f"# File: examples/{f.relative_to(SKILL_DIR / 'examples')}\n\n" + f.read_text() for f in sorted((SKILL_DIR / "examples").rglob("*.blood")))
PY = "/opt/homebrew/bin/python3" if os.path.exists("/opt/homebrew/bin/python3") else "/usr/bin/python3"
MAX_ROUNDS, RUNS = 8, 3

def ref_config(text):
    if text is None: return "no input\n", 2
    kv = {}
    for n, line in enumerate(text.splitlines(), 1):
        t = line.strip()
        if not t or t.startswith("#"): continue
        k, sep, v = t.partition("=")
        if not sep or not k.strip(): return f"error line {n}\n", 1
        kv[k.strip()] = v.strip()
    return "".join(f"{k}={kv[k]}\n" for k in sorted(kv)), 0

def ref_mandel(text):
    if text is None: return "no input\n", 2
    w, h, m = (int(x) for x in text.split())
    out = []
    for row in range(h):
        cy = -1.2 + 2.4 * row / (h - 1); line = ""
        for col in range(w):
            cx = -2.0 + 3.0 * col / (w - 1); x = y = 0.0; n = 0
            while n < m and x*x + y*y <= 4.0:
                x, y = x*x - y*y + cx, 2.0*x*y + cy; n += 1
            line += "#" if n == m else ".:-=+*"[n % 6]
        out.append(line + "\n")
    return "".join(out), 0

def ref_bank(text):
    if text is None: return "no input\n", 2
    bal, out = {}, []
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip(): continue
        p = line.split(" ")
        need = {"deposit": 3, "withdraw": 3, "transfer": 4}.get(p[0])
        if need != len(p) or not re.fullmatch(r"[0-9]+", p[-1]) or int(p[-1]) == 0 or not all(p[1:-1]):
            out.append(f"bad line {n}"); continue
        a = int(p[-1])
        if p[0] == "deposit": bal[p[1]] = bal.get(p[1], 0) + a
        elif bal.get(p[1], 0) < a: out.append(f"rejected line {n}")
        elif p[0] == "withdraw": bal[p[1]] -= a
        else:
            bal[p[1]] -= a; bal[p[2]] = bal.get(p[2], 0) + a
    out += [f"{k} {bal[k]}" for k in sorted(bal)]
    return "".join(x + "\n" for x in out), 0

COMMON = "The program reads the file input.txt in the current directory and writes to standard output. If input.txt does not exist, print `no input` and exit with code 2.\n\n"
TASKS = {
 "config": (ref_config, COMMON + "input.txt is a config file. Each line is `key=value`. Ignore blank lines and lines whose first non-space character is `#`. Trim spaces around the key and the value; split at the first `=`. A later key overrides an earlier one. If a line has no `=` or an empty key, print only `error line N` (N is the 1-based line number) and exit with code 1. Otherwise print each `key=value`, sorted by key, and exit 0. An empty file prints nothing.",
   [None, "", "b=2\na=1\n", "# x\n\n  name =  pedro  \nname=dias\nurl=a=b\n", "a=1\nbroken\n", "x=1\n  =2\n", "z=\n  # c\ny = 3\n"]),
 "mandel": (ref_mandel, COMMON + "input.txt holds three integers on separate lines: width, height, max_iter. Print an ASCII Mandelbrot set with `height` lines of `width` characters. For column col and row row (both from 0), use 64-bit floats: cx = -2.0 + 3.0*col/(width-1) and cy = -1.2 + 2.4*row/(height-1), multiplying before dividing. Start with x = 0, y = 0, n = 0. While n < max_iter and x*x+y*y <= 4.0: set (x, y) = (x*x-y*y+cx, 2.0*x*y+cy) and add 1 to n. Print `#` if n == max_iter, otherwise the character at index n % 6 of `.:-=+*`. Exit 0.",
   [None, "11\n7\n20\n", "40\n15\n50\n", "64\n24\n200\n", "2\n2\n1\n"]),
 "bank": (ref_bank, COMMON + "input.txt holds one command per line, fields separated by single spaces: `deposit NAME AMOUNT`, `withdraw NAME AMOUNT`, or `transfer FROM TO AMOUNT`. AMOUNT is a positive whole number written with digits only. Ignore blank lines. For an unknown command, a wrong number of fields, or an invalid amount (including 0), print `bad line N` and continue. A withdraw or transfer for more than the balance of the source account (an unknown account has 0) prints `rejected line N` and changes nothing. A deposit or a successful transfer creates the receiving account. After all lines, print `NAME BALANCE` for every account, sorted by name, including accounts with balance 0. Exit 0.",
   [None, "", "deposit ann 50\nwithdraw ann 20\n", "deposit bo 10\ntransfer bo al 4\ntransfer al bo 9\nwithdraw cy 1\n",
    "deposit a 5\nfly a 1\ndeposit a x\ndeposit a 0\ndeposit a -3\ndeposit a\n\nwithdraw a 5\n", "deposit a 7\ntransfer a a 7\ntransfer a b 8\ndeposit b 1\n"]),
}

def chat(messages, seed):
    body = json.dumps({"messages": messages, "temperature": 0.7, "seed": seed, "max_tokens": 6000,
                       "chat_template_kwargs": {"enable_thinking": False}}).encode()
    req = urllib.request.Request("http://127.0.0.1:8089/v1/chat/completions", body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=900) as r: d = json.load(r)
    c = d["choices"][0]
    return (c["message"]["content"] or "", d["usage"]["completion_tokens"], c["finish_reason"],
            d["usage"]["prompt_tokens"], bool(c["message"].get("reasoning_content")))

def sandbox(cmd, cwd):
    prof = f'(version 1)(allow default)(deny network*)(deny file-write*)(allow file-write* (literal "/dev/null"))(deny file-read* (subpath "/Users"))'
    return subprocess.run(["sandbox-exec", "-p", prof] + cmd, cwd=cwd, capture_output=True, text=True, timeout=10, errors="replace")

def judge(cond, code, work, task):
    ref, _, cases = TASKS[task]
    shutil.rmtree(work, ignore_errors=True); work.mkdir(parents=True)
    if cond == "python":
        (work / "main.py").write_text(code); cmd = [PY, "-I", str(work / "main.py")]
    else:
        pkg = work / "app"; shutil.copytree(ROOT / "template", pkg)
        (pkg / "main.blood").write_text(code)
        try:
            b = subprocess.run([BLOOD, "build", "-o", str(work / "bin")], cwd=pkg, capture_output=True, text=True, timeout=180,
                               env={**os.environ, "BLOOD_DB": str(work / "db")})
        except subprocess.TimeoutExpired: return "compile", "The build timed out."
        if b.returncode or not (work / "bin").exists():
            return "compile", "The program does not build:\n" + (b.stdout + b.stderr)[:3000]
        cmd = [str(work / "bin")]
    for i, text in enumerate(cases):
        d = work / f"case{i}"; d.mkdir()
        if text is not None: (d / "input.txt").write_text(text)
        want, code_want = ref(text)
        try: p = sandbox(cmd, d)
        except subprocess.TimeoutExpired: return "test", f"Timed out on input {text!r}."
        if p.stdout != want or p.returncode != code_want:
            shown = "input.txt does not exist" if text is None else f"input.txt is {text!r}"
            return "test", f"Wrong result when {shown}.\nExpected exit {code_want}, stdout:\n{want[:900]}\nGot exit {p.returncode}, stdout:\n{p.stdout[:900]}\nstderr:\n{p.stderr[:900]}"
    return "pass", ""

def run(job):
    task, cond, i = job
    spec = TASKS[task][1]
    lang = "python" if cond == "python" else "blood"
    if cond == "python":
        ask = "Write a Python 3 program, main.py, using only the standard library.\n\n" + spec
    else:
        ask = "Write a program in the Blood programming language: one file, main.blood, in a package whose namespace is `app` with entry `app.main`.\n\n" + spec
    system = "You are a programmer. Reply with the complete program in one fenced code block and nothing else."
    if cond in ("blood-manual", "blood-examples"): system += "\n\nThis is the manual that ships with the installed Blood compiler:\n\n" + SKILL
    if cond == "blood-examples": system += "\n\nThese are the example programs that ship with it:\n\n" + EXAMPLES
    msgs = [{"role": "system", "content": system}, {"role": "user", "content": ask}]
    rounds, t0 = [], time.time()
    out = ROOT / "runs" / f"{task}-{cond}-{i}"
    error = ""
    try:
        for r in range(MAX_ROUNDS):
            reply, tokens, finish, prompt_tokens, thought = chat(msgs, 100 * i + r)
            blocks = re.findall(r"```[^\n]*\n(.*?)```", reply, re.S)
            code = blocks[-1] if blocks else reply
            if finish == "length": stage, feedback = "truncated", "Your reply was cut off at the length limit. Reply with a shorter complete program."
            else: stage, feedback = judge(cond, code, out / f"r{r+1}", task)
            out.mkdir(parents=True, exist_ok=True)
            (out / f"r{r+1}.{lang}.txt").write_text(reply + "\n\n=== " + stage + "\n" + feedback)
            rounds.append({"stage": stage, "tokens": tokens, "finish": finish, "prompt_tokens": prompt_tokens, "thought": thought})
            print(task, cond, i, "round", r + 1, stage, flush=True)
            if stage == "pass": break
            msgs += [{"role": "assistant", "content": reply}, {"role": "user", "content": feedback + "\n\nFix it and reply with the complete program."}]
    except Exception as e:
        error = f"{type(e).__name__}: {e}"[:300]
    res = {"task": task, "cond": cond, "run": i, "passed": bool(rounds) and rounds[-1]["stage"] == "pass", "rounds": len(rounds),
           "compile_fails": sum(x["stage"] == "compile" for x in rounds), "truncated": sum(x["stage"] == "truncated" for x in rounds),
           "tokens": sum(x["tokens"] for x in rounds), "first_prompt_tokens": rounds[0]["prompt_tokens"] if rounds else 0,
           "max_prompt_tokens": max((x["prompt_tokens"] for x in rounds), default=0), "thought": any(x["thought"] for x in rounds),
           "error": error, "seconds": round(time.time() - t0)}
    with open(ROOT / "results.jsonl", "a") as f: f.write(json.dumps(res) + "\n")
    return res

if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]:
        import inspect
        head = "import os,re,sys\n"
        for t, (ref, _, _) in TASKS.items():
            code = head + inspect.getsource(ref) + f"\ntext = open('input.txt').read() if os.path.exists('input.txt') else None\no, c = {ref.__name__}(text)\nsys.stdout.write(o); sys.exit(c)\n"
            print(t, judge("python", code, ROOT / "selftest" / t, t))
        print("blood compile error path:", judge("blood", "namespace app\npub fn main() -> u8 { nope() }\n", ROOT / "selftest" / "b", "bank")[0])
    elif sys.argv[1:] == ["examples"]:
        with ThreadPoolExecutor(2) as ex:
            for res in ex.map(run, [(t, "blood-examples", i) for i in range(RUNS) for t in TASKS]): print("DONE", json.dumps(res), flush=True)
    elif sys.argv[1:] == ["smoke"]:
        with ThreadPoolExecutor(2) as ex:
            for res in ex.map(run, [("config", c, 0) for c in ("python", "blood-manual", "blood-none")]): print("DONE", json.dumps(res), flush=True)
    else:
        jobs = [(t, c, i) for i in range(RUNS) for t in TASKS for c in ("python", "blood-manual", "blood-none")]
        (ROOT / "runs").mkdir(exist_ok=True)
        with ThreadPoolExecutor(2) as ex:
            for res in ex.map(run, jobs): print("DONE", json.dumps(res), flush=True)
