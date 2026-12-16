"""Generate the bespoke title images (raw 1024x768 JPEG) into a scratch folder. Skips any already made.
Usage: python3 generate.py <out_dir> [slug ...]   (needs the Cloudflare connection; account id read from the API)"""
import base64, json, subprocess, sys, time, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import prompts
ROOT = pathlib.Path(__file__).resolve().parents[3]
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
plan = json.load(open(ROOT / "content/atwill-v2/plan.json"))["chapters"]
part = {c["slug"]: c["part"] for c in plan}
acct = json.loads(subprocess.check_output(["curl", "-s", "https://api.cloudflare.com/client/v4/accounts"]))["result"][0]["id"]
url = f"https://api.cloudflare.com/client/v4/accounts/{acct}/ai/run/@cf/black-forest-labs/flux-2-klein-9b"
slugs = sys.argv[2:] or list(prompts.SUBJECT)
for s in slugs:
    f = out / f"{s}.jpg"
    if f.exists(): continue
    p = prompts.STYLE.format(stock=prompts.STOCK_WORDS[part[s]], subject=prompts.SUBJECT[s])
    for attempt in range(4):
        r = subprocess.run(["curl", "-s", "-X", "POST", url, "--form-string", f"prompt={p}", "-F", "width=1024", "-F", "height=768"], capture_output=True)
        try:
            d = json.loads(r.stdout); img = d["result"]["image"]; f.write_bytes(base64.b64decode(img)); print("ok", s, flush=True); break
        except Exception as e:
            print("retry", s, attempt, str(r.stdout[:200]), flush=True); time.sleep(5 * (attempt + 1))
    else:
        print("FAILED", s, flush=True)
