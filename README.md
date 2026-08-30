# ps4-trialpup — PS4 13.02 jailbreak readiness host

**Status as of 30 Aug 2026: firmware 13.02 cannot be jailbroken.** There is no public
exploit chain for it, so nothing on this host (or any host) can jailbreak a 13.02 console
today. What this repo gives you is a **self-hosted, pre-wired exploit host** so that when a
13.02 chain is released you can run it within minutes, without depending on flaky public
hosts — plus a news checker and the do/don't list for protecting the console in the meantime.

## The facts (with sources)

| | |
|---|---|
| Public jailbreak range | **4.05 – 13.00** ([ConsoleMods wiki](https://consolemods.org/wiki/PS4:FAQ)) |
| Latest exploitable firmware | **13.00** (VueAfterFree; browser WebKit host added 26 Aug 2026) |
| 13.02 kernel exploit | **None public.** The "poops" kernel exploit stops at 13.00 |
| 13.02 userland | A **private** Blu-ray (BD-J) exploit reportedly reaches 13.02; disclosed only after Sony patches it ([report](https://onejailbreak.com/blog/ps4-new-bluray-exploit-13-02-jailbreak/)) |
| Downgrade | **Impossible.** No PS4 firmware downgrade exists |

Even the browser entry released 26 Aug 2026 only covers 11.50–13.00 because the kernel piece
it chains into stops there ([report](https://onejailbreak.com/blog/new-ps4-webkit-jailbreak-working-up-to-13-00/)).
"Making" a 13.02 jailbreak means discovering an unpatched kernel vulnerability through
reverse engineering — that's why nobody can just write one.

## Repo layout

```
index.html            Landing page the PS4 browser sees (status + firmware matrix)
1302/index.html       Auto-loader: probes for 1302/exploit.js, runs it if present
serve.py              Zero-dependency LAN static server (python3 serve.py [port])
tools/check-status.sh Scans public scene feeds for 13.02 news
```

## Quick start

1. Run the host on any PC on the same network as the PS4:

   ```bash
   python3 serve.py            # or: python3 serve.py 8080
   ```

2. It prints the URL to open — on the PS4 browser, type e.g. `http://192.168.1.20:8080/`.
3. Open `http://<pc-ip>:8080/1302/` to see the loader. Today it correctly reports
   **no exploit present**. That's the wiring working as designed.

No internet connection is needed beyond serving on your LAN; the host is entirely local.

## When a 13.02 chain is released

Scene releases ship either a single JS entry or a whole folder. Two options:

- **Single-file chain:** save it as `1302/exploit.js` next to `1302/index.html`.
  The loader auto-detects it and enables the JAILBREAK button. Payloads/extra files
  go in the same folder.
- **Full release folder:** delete `1302/index.html` and drop the release's own files
  in `1302/` verbatim. Restart `serve.py` (it never caches, but a restart is cleanest),
  reload the page on the PS4.

Notes for release day:

- Kernel exploits are rarely one-shot — expect several attempts, and expect crashes
  ("console froze / turned off") on failed runs. That is normal on PS4.
- A **userland** release alone is *not* a jailbreak. You need userland **+ kernel**.
- Verify the release on the watch list below before running anything.

## Check for news

```bash
bash tools/check-status.sh
```

Scans ONE Jailbreak, Wololo, PSX-Place and the ConsoleMods wiki feed for 13.02-related
headlines. Run it whenever you like; it changes nothing on the console.

## Watch list (where a 13.02 release would actually appear)

- [ConsoleMods wiki — PS4 FAQ](https://consolemods.org/wiki/PS4:FAQ) (exploit status table)
- [PSX-Place forums](https://www.psx-place.com/) — the scene's main forum
- [ONE Jailbreak news](https://onejailbreak.com/blog/) — fast English coverage
- Sleirsgoevy's GitHub (author of PSFree/ps4jb chains)
- Modded Warfare (YouTube) — publishes step-by-step jailbreak tutorials

## Do / don't while you wait

**Don't**
- ❌ **Update the firmware.** No downgrade exists — updating past 13.02 can permanently
  close the door. If Sony releases 13.03+ (which would also trigger the BD-J disclosure),
  *that* is when something may finally happen — for consoles that stay on 13.02.
- ❌ Install any "CFW PUP" or "jailbreak update file" — **instant brick risk**, all fakes.
- ❌ Enter PSN credentials on any jailbreak page. Real chains never ask.
- ❌ Trust "13.02 jailbreak" videos/sites — there is none; every one is fake (survey scams,
  stolen accounts, or bricked consoles).

**Do**
- ✅ Disable automatic updates: *Settings → System → Automatic Downloads and Uploads*,
  and refuse the prompt in *Settings → System Software Update*.
- ✅ Keep the **Blu-ray drive working** — the 13.02-relevant entry point is BD-J
  (Blu-ray Java), which runs from the BD player.
- ✅ Stay patient: 13.00 sat "unjailbreakable" for a long time too, and it fell in 2026.

## Legal note

Jailbreaking to run homebrew is generally tolerated, but it can violate Sony's Terms of
Service, may get the console banned from PSN, and piracy is illegal. This repo hosts no
exploit code — it's the scaffolding for one, plus honest status information.
