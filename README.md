# Shorts starter kit

Make YouTube Shorts by talking to Claude. This repo teaches Claude the styles, tools and rules, so there is no code to write.

**Start:** make your own private copy ([SETUP.md](SETUP.md), step 1), then paste one of these.

In a **Claude project** that has your copy as its repository:

> Use my repo for every video in this project. Start a thread that reads CLAUDE.md in the repo and sets itself up, then helps me set up my channel step by step and makes a first sample Short with me. After that, give each new video its own thread that starts by reading CLAUDE.md.

In **Claude Code**, with your copy open:

> Read CLAUDE.md in this repo and set yourself up. Then help me set up my channel step by step, and make a first sample Short with me.

Never add keys or unposted videos to a public repo. Do it in your private copy.

**Inside**
- `engines/`: six video engines (promo ads, neon elimination race, inside-the-body 3D, product teardown, blocky town stories, 2D cartoon battles)
- `.claude/skills/`: 34 skills for animation styles, scripts, hooks, titles and planning. Claude asks what you need, picks a style (with 5-second samples when it isn't sure), judges and redoes its own renders, and writes down what it learns about your channel
- `assets/`: free recorded sound effects and one music track (all CC0)
- `tools/`: voice, sound mixing, rendering, uploading
- `docs/`: style rules, lessons learned, voices, licences

Licences and sources: [docs/SKILLS.md](docs/SKILLS.md). The examples show how each engine works. Don't post them as they are; make your own.
