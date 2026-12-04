# OpenAI + ChatGPT MagiTrickle

Routing list for OpenAI and ChatGPT services.

## Subscription

`https://raw.githubusercontent.com/lex2710/openai-magitrickle/main/OpenAI.mtrickle`

## Automatic updates

GitHub Actions runs daily at 03:41 UTC and can also be started manually from **Actions → Update OpenAI routing list → Run workflow**.

The workflow:
- builds the domain list from OpenAI's published network recommendations;
- resolves current IPv4 A records for the listed hosts and adds them as `/32` routes;
- imports IPv4 prefixes from OpenAI's official ChatGPT Voice feed;
- validates the generated list and commits only when it changes.

## IPv4 notes

DNS-derived `/32` entries are snapshots and can change. They are not permanent OpenAI-owned network ranges.

OpenAI's published `chatgpt-voice.json` prefixes are specifically documented for ChatGPT Voice over UDP port 3478. MagiTrickle's IP routes are not port-specific, so those prefixes may route other traffic to the same IP ranges through the selected tunnel as well.

This project deliberately does not add broad Microsoft, Cloudflare, or other shared-provider network ranges.

## Sources

See [SOURCES.md](SOURCES.md).
