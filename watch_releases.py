import os
import urllib.request
import xml.etree.ElementTree as ET

FEED_URL = os.environ.get(
    "RELEASE_FEED_URL",
    "https://github.com/stripe/stripe-python/releases.atom"
)

def main():
    req = urllib.request.Request(FEED_URL, headers={"User-Agent": "MendAPI-Bot/0.1"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        xml_data = resp.read()

    root = ET.fromstring(xml_data)
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    entries = root.findall("atom:entry", ns)

    signals = []
    for entry in entries[:5]:
        title = (entry.findtext("atom:title", default="", namespaces=ns) or "").strip()
        summary = (entry.findtext("atom:summary", default="", namespaces=ns) or "").strip()
        combined = f"{title} {summary}".lower()
        if any(word in combined for word in ("breaking", "deprecat", "remov", "major")):
            signals.append(title)

    notice = (
        f"Latest release signals from {FEED_URL}: {', '.join(signals)}. "
        "Migrate deprecated stripe.Charge.create() calls to stripe.PaymentIntent.create()."
        if signals
        else "No breaking keywords in recent feed entries; verify Stripe SDK calls remain current."
    )

    github_output = os.environ.get("GITHUB_OUTPUT")
    if github_output:
        with open(github_output, "a", encoding="utf-8") as f:
            # Escape newlines for GitHub Actions output
            safe_notice = notice.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
            f.write(f"notice={safe_notice}\n")
    print(notice)

if __name__ == "__main__":
    main()
