# Sources used by OpenAI + ChatGPT MagiTrickle

## Domains
OpenAI Help Center — Network recommendations for ChatGPT errors on web and apps:
https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps

The workflow maintains the published host/domain list from that guidance, including OpenAI and ChatGPT domains and the listed supporting services (authentication, static assets, uploads, WebSockets, and required third-party endpoints). The domain list is reviewed in the workflow source and updated when OpenAI changes its recommendations.

## IPv4
1. DNS A records for the domains/hosts in the generated list. These are resolved on every workflow run and emitted as individual /32 host routes. They are dynamic DNS observations, not permanent provider-owned CIDR allocations.
2. OpenAI's official ChatGPT Voice address feed:
   https://openai.com/chatgpt-voice.json

OpenAI documents the ChatGPT Voice prefixes for UDP port 3478. MagiTrickle routes by destination IP and cannot restrict these entries to UDP/3478, so including them can route other traffic to those destination IPs through the VPN too.

## Scope
No broad Microsoft Azure, Cloudflare, or other shared-provider CIDR blocks are included. OpenAI's published IP egress ranges for connectors/agents describe traffic originating from OpenAI products to customer-managed services; they are not the destination IP ranges needed to route a user's ChatGPT session, so they are intentionally not treated as general ChatGPT destination ranges.
