# P3 Protocol

Personal exercise tracker for restoration, foundation and stretch work.

## How sessions work

Pick 15, 30 or 45 minutes and the app suggests a session, inspired by GMB's Praxis method:

1. **Prep**: easy warm-up, always starting with a level 1 exercise and matched to the joints the session loads
2. **Practice**: controlled holds and movement skills
3. **Play**: combine two travelling movements
4. **Push**: harder work (left out when you tick "Take it easy")
5. **Stretch**: long holds, once you are warm
6. **Ponder**: rate the session and star what you want more of

The longer ago you did an exercise, the sooner it comes back, so everything rotates through.
★ Focus makes an exercise come up roughly twice as often. Pause leaves it out.

## Files

```
index.html       ← the full app (no build step)
exercises.yaml   ← your exercise list (edit this to update exercises on all devices)
exercises.json   ← auto-generated from exercises.yaml (don't edit manually)
convert.py       ← converter script (run after editing exercises.yaml)
manifest.json    ← PWA manifest (enables "Add to Home Screen")
```

## Deploy to Vercel (one-time, ~10 min)

1. **Create a GitHub account** if you don't have one: https://github.com
2. **Create a new repo** on GitHub called `p3-protocol` (public or private, both work)
3. **Upload these files** via GitHub's web UI:
   - Click "Add file" → "Upload files"
   - Drag in `index.html`, `exercises.json`, `exercises.yaml`, `convert.py`, `manifest.json`
   - Commit
4. **Connect to Vercel**:
   - Go to https://vercel.com and sign in with GitHub
   - Click "Add New Project"
   - Import your `p3-protocol` repo
   - Framework preset: **Other** (no framework)
   - Click Deploy — done in ~30 seconds
5. Vercel gives you a URL like `https://p3-protocol.vercel.app`

## Add to Home Screen (iOS)

1. Open the Vercel URL in Safari
2. Tap the Share button (box with arrow)
3. Tap "Add to Home Screen"
4. Done — it opens like a native app

## Add to Home Screen (Android)

1. Open the Vercel URL in Chrome
2. Tap the three-dot menu
3. Tap "Add to Home screen"

## Updating your exercise list

**On your Mac:**
1. Edit `exercises.yaml` - it's organized by movement family; the fields are explained at the top of the file
2. Run `python3 convert.py` to generate `exercises.json`
3. Commit and push to GitHub

**Directly on GitHub:**
1. Edit `exercises.yaml` directly on GitHub (click the file → pencil icon → commit)
2. Run the converter locally to update `exercises.json`, then push both files

Any device opening the app will get the updated list on next load.

Progress, focus, pauses and session history stay on the device. Exercises are matched by name,
so renaming one in `exercises.yaml` makes it count as a new exercise.

There is no syncing between devices yet.
