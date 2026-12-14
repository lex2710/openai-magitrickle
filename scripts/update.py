from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
domains = sorted(set(line.strip().lower() for line in (root / "domains.txt").read_text().splitlines() if line.strip() and not line.lstrip().startswith("#")))
allowed = {"chatgpt.com", "openai.com", "oaistatic.com", "oaiusercontent.com", "chat.com"}
if not 4 <= len(domains) <= 200 or not {"chatgpt.com", "openai.com", "oaistatic.com", "oaiusercontent.com"}.issubset(domains):
    raise SystemExit("Missing required domains or invalid count")
for domain in domains:
    if not re.fullmatch(r"[a-z0-9-]+(?:\.[a-z0-9-]+)+", domain) or not any(domain == base or domain.endswith("." + base) for base in allowed):
        raise SystemExit(f"Unexpected domain: {domain}")
target = root / "OpenAI.mtrickle"
tmp = target.with_suffix(".tmp")
tmp.write_text("\n".join(domains) + "\n", encoding="utf-8")
tmp.replace(target)
print(f"Validated {len(domains)} domains")
