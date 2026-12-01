# Iceberg Sàrl
Static site. Edit `_build/build.py`, `docs/assets/site.css`, `docs/assets/site.js`, then run `python3 _build/build.py` (needs Pillow). GitHub Pages serves `docs/`.
v2 (2026-11-30): sober redesign after the client's feedback. Real photos only (Instagram + cave film by The Fresh), Montserrat, logo facets as the only graphic.
To confirm: WhatsApp on 079 726 11 11, address (Bois-de-Vaux vs Malley 12 on local.ch), CGN and Leonardo mentions. `NOINDEX` goes False on iceberg-sarl.ch.

## Assistant (v2.1)
- "Une question ?" (desktop, next to WhatsApp) and "Question" (mobile bar) open a text chat. Nothing opens by itself; the connection starts only on the first message.
- Backend: ElevenLabs Conversational AI agent `agent_7501m8rvnvwge3pagtd5peqa3tr3` (NDL account), text-only, gemini-3.5-flash, prompt-injection + focus guardrails.
- Its knowledge is in the agent prompt: iceberg-sarl.ch (home, a-propos, contact, service pages) + this site's wording. No prices, no free/paid claims, no client names; urgent → 079 726 11 11.
- Front-end: `docs/assets/ai.js` (raw WebSocket, streaming, history kept per tab in sessionStorage). Edit the agent prompt in ElevenLabs if facts change.
- Usage is billed to the ElevenLabs account; move the agent to the client's account at handover.
