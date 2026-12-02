# Interest Mixer

![Interest Mixer](docs/hero.svg)

Interest Mixer turns browser history into a **current-interest profile**, then builds a gradual plan that adds related topics. It is designed to broaden what you explore while keeping familiar interests in the mix.

![Interest Mixer app](docs/app.svg)

## What it does

1. Reads Chrome history and, on macOS, Safari history from this computer.
2. Summarizes the history locally and asks a local Ollama model for a current-interest profile and a balanced mix of related interests.
3. Builds a staged browsing plan using Google, YouTube, and whichever of Grok or Gemini you choose.
4. After you review and approve it, opens a visible, separate Chrome profile and carries out one day's actions at a time.
5. Measures what the separate profile has visited. These measurements describe that profile; they do not prove a change to your normal feeds or to an AI's memory.

The plan keeps a familiar topic in each step and introduces adjacent topics gradually. You can add your own topics in the app's optional mix field.

## NymVPN

The app has an optional **Require an active NymVPN connection** setting. When enabled, it calls `nym-vpnc status` before a browsing run and stops if the CLI does not report a connected state. The app never connects or disconnects NymVPN or changes its settings.

Connect NymVPN yourself before starting a run. This is a status check, not a per-request route check: the app does not configure a SOCKS5 proxy or verify that every browser request used a particular NymVPN mode. See the [NymVPN CLI guide](https://nym.com/docs/developers/nymvpncli) for CLI availability and commands.

## Requirements

- Python 3.10 or newer
- Google Chrome
- [Ollama](https://ollama.com/download), running locally
- The model selected in the app and `nomic-embed-text`
- Playwright and its browser support, installed by the app's setup step or with `python -m pip install -r requirements.txt`
- Optional: NymVPN with `nym-vpnc` available on `PATH` if you want the connection requirement

The default model is `qwen3.8:latest`. You can select another model in the app if it is installed in Ollama. The planning and report steps use Ollama's local HTTP API at `http://localhost:11434`.

## Start the app

1. Install Python, Chrome, and Ollama; open Ollama.
2. In this folder, double-click `Start.command` on macOS or `Start.bat` on Windows. Or run:

   ```sh
   python3 app.py
   ```

3. In **Get ready**, install the browser helper if prompted and download the selected model and `nomic-embed-text` if needed.
4. In **Map your interests**, review the listed history files and grant consent. The report and generated plan are stored locally.
5. Choose Grok and/or Gemini, optionally add mix topics, and make the plan. Google and YouTube are included as discovery channels.
6. Read the stages and approve the plan. Log in to the sites you selected in the separate Chrome window.
7. Preview a day, then run it. The browser remains visible. You can stop it at any time.
8. Optionally set the NymVPN requirement before running, then use **See progress** to create a report.

You are responsible for reviewing each site's terms before using its browser channel. This project does not claim that automated browsing is permitted by Google, YouTube, Grok, or Gemini. If a login wall, CAPTCHA, or verification screen appears, the run stops for you to handle. The browser does not conceal automation or bypass checks.

## Command line

The app is the recommended path. The lower-level commands are also available:

```sh
python3 persona.py                         # research, with consent prompt
python3 mixer.py plan --ais grok,gemini     # create a staged plan
python3 mixer.py approve                   # review and approve it
python3 mixer.py login                     # log in manually to the separate profile
python3 mixer.py run --dry-run             # preview the next day
python3 mixer.py run                       # run after approval and confirmation
python3 mixer.py metrics --judge            # write the progress report
python3 mixer.py nym --require              # require NymVPN status before runs
python3 mixer.py nym --optional             # remove that requirement
```

`--goal "gardening, cooking"` adds the topics you name to the interest mix. `--ais none` plans for Google and YouTube only. The AI choices are Grok and Gemini.

## Data and privacy

- Browser databases are opened read-only through temporary SQLite snapshots. The source history files are not changed.
- The summarizer sends only an aggregate of domains, page titles, search terms, and activity hours to the local Ollama service. It does not read the contents of Grok or Gemini conversations.
- The research report, profile, roadmap, logs, and metrics are stored on this computer. In a source checkout they are under `out/` and `state/`; packaged builds use the platform's Interest Mixer application-data folder.
- The browser uses a separate profile at `~/.interest-mixer/profile` (or the compatible older profile folder if one already exists). Its cookies are used for the sites you log in to.
- When you run a plan, the selected queries and prompts are sent to the corresponding websites in that browser. Do not include sensitive topics or personal details you do not want those services to receive.
- The UI is served only on `127.0.0.1` and uses a fresh token each time it starts.

## How it works

```mermaid
flowchart LR
  H[Chrome / Safari history] --> A[Local aggregate]
  A --> O[Local Ollama profile + interest mix]
  O --> P[Staged plan + embedding checks]
  P --> R[Your review and approval]
  R --> C[Visible Chrome profile]
  C --> W[Google / YouTube]
  C --> G[Grok, optional]
  C --> M[Gemini, optional]
  N[NymVPN CLI status, optional] -. gate before run .-> C
  C --> L[Local action log and report]
```

The assistant-profile detection step checks browser visits and whether Gemini CLI files exist; it does not import chat contents. Grok and Gemini browser channels use ordinary visible page interaction through Playwright.

## Development

The source app can be started with `python3 app.py`. `Start.command` and `Start.bat` do the same on macOS and Windows. The GitHub workflows package desktop builds and run the project's automated checks when triggered by their configured events.

`anti.py` remains as a small compatibility entry point for older commands. New commands use `mixer.py`; legacy data-folder names remain readable so older installs can rerun research into the new profile format.
