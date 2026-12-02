# Interest Mixer roadmap

Interest Mixer is a local prototype for reviewing browser interests and exploring adjacent topics over time. Its goal is breadth and curiosity while retaining familiar interests.

## Current scope

- Summarize Chrome history and macOS Safari history locally.
- Use local Ollama for the current-interest profile, balanced mix, stages, and embedding-based plan checks.
- Browse through a visible, separate Chrome profile with Google, YouTube, Grok, and Gemini channels.
- Require a NymVPN CLI status check before a run, if the user enables it.
- Keep an action log and report what the separate profile explored.

## Known limits

- The profile is inferred from one device's browser history and can be incomplete or wrong.
- The report measures the automation profile. It does not measure a user's regular recommendations or change an AI's memory.
- NymVPN integration checks `nym-vpnc status` before a run. It does not set up an app-specific SOCKS5 route, inspect the route of every request, or maintain a live tunnel monitor during a run.
- Site layouts, login flows, and policies change. The browser is visible and stops when it detects a login or verification challenge.
- The local prototype does not include encrypted storage or a signed desktop installer.

## Next improvements

1. Let people edit the inferred profile and interest mix before planning.
2. Add explicit topic exclusions and a clear review of every generated query before approval.
3. Improve measurement with supported exports or APIs, so a report can distinguish the automation profile from regular recommendation feeds.
4. Evaluate official, per-application NymVPN routing options and add them only with a clear route status and failure behavior.
5. Add encrypted local storage, export/delete controls, and signed installers before a wider release.
