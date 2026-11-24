# Setup wizard answer sheet — ATLAS voice agent

Prepared 2026-08-25. Keep this open while the installer runs. It asks one question at a time and waits; these are your answers, with the reasoning.

The repo is already staged at `C:\Users\olive\my-agent\fullstack-agent` as a real git clone, so `update.bat` will work later.

---

## Step 0: open a NEW terminal

The `claude` command was not on your PATH. The Claude Code binary was always on this machine, bundled by the desktop app at `%APPDATA%\Claude\claude-code\<version>\claude.exe`, but nothing exposed it as a command.

Fixed 2026-08-25:

- `C:\Users\olive\.local\bin\claude.cmd` — a shim that resolves to the newest installed version automatically, so desktop app updates do not break it
- `C:\Users\olive\.local\bin` added to your persistent user PATH

**This only takes effect in terminals opened after that change.** Open a brand new PowerShell window from the Start menu. Do not reuse one that was already open.

Verify before continuing:

```
claude --version
```

Should print `2.1.237 (Claude Code)` or newer. If it says the command is not recognized, you are in an old terminal window. Close it and open a new one.

---

## BEFORE you start: one decision

The wizard defines "home" as the folder containing the repo. Its spec says:

> **If their agent lives somewhere else, THAT folder is the home.** Move this toolbox repo inside it, remove the now-empty my-agent folder the install command created, and proceed as an adoption.

Your agent is defined by `C:\Users\olive\OJF business folder\CLAUDE.md`. So the wizard will want to move `fullstack-agent` **into your business workspace** and treat that as home.

| Option | Result |
|---|---|
| **Let it move the repo into `OJF business folder`** (what the wizard wants) | Voice reaches your whole business system. One agent, one home. The toolbox folder lives inside your business workspace and will sync to Drive. |
| **Keep the repo at `my-agent` and point `agent_dir` at the business folder manually** | Business workspace stays clean of tooling. Slightly off the wizard's expected path, may need manual config. |

**Recommendation: let it move.** The wizard is built for this and it is an adoption, not a rebuild. If you do, add `fullstack-agent` to your Drive backup exclusions alongside `node_modules`, since it is a rebuildable checkout.

---

## The answers

### Phase 0 — existing setup

- **Git:** already installed. Skip that prompt.
- **Does a CLAUDE.md exist?** Yes: `C:\Users\olive\OJF business folder\CLAUDE.md`. Point the wizard there. It should **ADOPT**, not create. It will say something like "found ATLAS, keeping them exactly as they are" and skip all identity questions.
- **Prior voice / visualizer / vault installs?** No. Nothing has ever been set up.
- **If it offers to scan your disk:** decline. Nothing is there to find.

### Phase 1 — the menu

It leads with "the stack" (all three) as the default. **Do not take the default.**

| Piece | Take it? | Why |
|---|---|---|
| Memory | **NO** | You already have `_System` plus native Claude Code memory. This installs a competing source of truth, and it will want to install Obsidian and build a vault. Its wizard treats Obsidian as required. |
| Voice | **YES** | This is the piece you do not have. |
| Face (visualizer) | Optional | Pure demo value. Take it if you want the look from the video. |
| Hands (barehands) | **NO** | Needs a webcam, no business use. |

If declining memory causes it to push back, hold the line. Your memory system already exists and works.

### Phase 2 — the interview

| Question | Your answer | Why |
|---|---|---|
| **Your name** | Oliver | Used in the finale greeting |
| **Agent identity** | Skipped (adopted from `CLAUDE.md`) | Name is ATLAS. Change it in one line at the top of that file any time. |
| **Vault** | N/A, memory declined | If it asks anyway, decline again |
| **Microphone mode** | **Push to talk** | The mic stays closed otherwise, so room audio and video cannot trigger it. You coach in loud rooms. |
| **Push-to-talk key** | `home` (the default) is fine | Pick anything you will not hit by accident |
| **Voice engine** | **Built-in (Kokoro)** to start | Free, offline, no key. Default voice `bm_lewis`, British butler register. See the note below before deciding. |
| **Default face** | `board` (the circuit board) if you took the visualizer | The one from the video |
| **Permissions** | **Ask** (the default) | See the warning below. Do not choose auto-approve. |

---

## Two things to get right

### Permissions: choose "ask"

The wizard offers auto-approve, where the agent writes files and runs commands without asking. **Do not take it.** This agent has write access to your business workspace: pricing records, athlete data, the Athlete Hub source. Voice recognition mishears. An agent acting on a misheard instruction without confirmation is a bad combination when the files are your business.

Choose "ask." It confirms out loud before doing anything real. You can flip it later by saying "stop asking for permission" then "confirm," so nothing is locked in.

### ElevenLabs: the free tier is an audition, not a plan

The wizard spec is specific about this:

> free tier auditions it; regular talking runs on the paid starter plan

So ElevenLabs for daily use means a paid subscription. Kokoro is free and offline but, in the repo's own words, "noticeably computer-generated."

**Start with Kokoro.** Prove the loop works first: push-to-talk fires, it hears "Playmaker," "Wexner," "Excelerate" correctly, latency feels right. If the robotic voice is what bothers you after a week, switch then. It is a config change in `backtalk.json`, not a reinstall.

Note for later: on Windows the ElevenLabs key sits in a plain `ELEVENLABS_API_KEY` environment variable, not Credential Manager. Plaintext. Another reason to wait until you know you want it.

---

## After it finishes

Verify these before trusting it:

- It greets you as Oliver and identifies as ATLAS, not Jarvis
- Ask it "what leg does the Arena work belong to" — it should know from `CLAUDE.md` and `_System`
- Ask it a pricing question — it should pull from `_System/Legs/OJF/decisions.md`, not invent
- Confirm it asks permission before writing a file
- Test transcription on your domain terms: Playmaker, Elite, Excelerate, Westerville, Fitness Factory

If anything breaks, the repo ships `TROUBLESHOOTING.md` with a Windows section, and the agent is instructed to diagnose itself first.
