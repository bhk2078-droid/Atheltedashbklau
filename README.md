# Athlete OS

A static, single-page training dashboard. No build step and no server.

## What is in here

- `index.html` is the whole app, with the latest data baked in. It works opened straight from disk.
- `data.json` is the data the page shows: Garmin sleep, HRV, readiness, sessions, weekly hours and the race.
- `src/index.template.html` is the page source. `build.py` bakes `data.json` into it and writes `index.html`.
- `vercel.json` tells Vercel to serve the folder as-is and keeps the site out of search engines.

## Deploy on Vercel

1. Push this folder to a **private** GitHub repo.
2. In Vercel: Add New, Project, import the repo. Framework preset: Other. Leave build and output settings empty.
3. Turn on Deployment Protection (Project Settings) so the URL is not open to anyone who has the link. This is health data.

## Refresh the data

The page loads `data.json` from its own folder when it is hosted, and falls back to the baked-in copy.
To update: replace `data.json`, run `python3 build.py`, commit and push. Vercel redeploys on push.

## What you type in

Checklist ticks, Fitr workout text, macros and race notes are saved in the browser you typed them in
(localStorage). They do not sync between phone and laptop. Use Sources, Export my entries, to move them.
Syncing them properly needs a small database such as Supabase.

## Race

Edit the `race` block in `data.json` to change the target, date or the next race.
