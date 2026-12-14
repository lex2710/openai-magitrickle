from pathlib import Path
import re
from urllib.request import urlopen

root = Path(__file__).resolve().parents[1]
sources = {
    "v2fly": "https://raw.githubusercontent.com/v2fly/domain-list-community/master/data/openai",
    "MetaCubeX": "https://raw.githubusercontent.com/MetaCubeX/meta-rules-dat/meta/geo/geosite/openai.list",
}
required = {"chatgpt.com", "openai.com", "oaistatic.com", "oaiusercontent.com"}
allowed = required | {"chat.com", "chatgpt.site", "crixet.com", "oaistatsig.com",
    "openai.org", "openaimerge.com", "searchgpt.com", "sora.com",
    "openai.com.cdn.cloudflare.net", "openaiapi-site.azureedge.net",
    "openaiassets.blob.core.windows.net",
    "openaicom-api-bdcpf8c6d2e9atf6.z01.azurefd.net",
    "openaicom.imgix.net", "openaicomproductionae4b.blob.core.windows.net",
    "production-openaicom-storage.azureedge.net", "chatgpt.livekit.cloud",
    "host.livekit.cloud", "turn.livekit.cloud"}
blocked = {"openai.qualtrics.com"}
def valid(domain):
    return len(domain) <= 253 and all(
        re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label)
        for label in domain.split(".")) and "." in domain and not domain.split(".")[-1].isdigit()

def parse(data, manual=False):
    result = set()
    for line in data.splitlines():
        line = line.split("#", 1)[0].strip().lower()
        if not line:
            continue
        parts = line.split()
        if any(x in parts[1:] for x in ("@ads", "@telemetry")):
            continue
        domain = parts[0]
        for prefix in ("full:", "domain:", "+."):
            if domain.startswith(prefix):
                domain = domain[len(prefix):]
                break
        if not valid(domain) or domain in blocked or not any(
            domain == base or domain.endswith("." + base) for base in allowed):
            if manual:
                raise ValueError(f"Unexpected manual domain: {domain}")
            print(f"Skipped: {domain}")
            continue
        result.add(domain)
    if not required.issubset(result) or not 4 <= len(result) <= 200:
        raise ValueError("Missing required domains or invalid count")
    return result

domains = parse((root / "domains.txt").read_text(), manual=True)
for name, url in sources.items():
    with urlopen(url, timeout=30) as response:
        data = response.read(65537)
    if len(data) > 65536:
        raise ValueError(f"{name}: source too large")
    entries = parse(data.decode("utf-8"))
    print(f"{name}: {len(entries)} accepted domains")
    domains.update(entries)
if len(domains) > 200:
    raise ValueError("Combined list too large")
target = root / "OpenAI.mtrickle"
tmp = target.with_suffix(".tmp")
tmp.write_text("\n".join(sorted(domains)) + "\n", encoding="utf-8")
tmp.replace(target)
print(f"Validated {len(domains)} domains")
