---
name: prolaunch
description: Launch a digital product end to end with Prolaunch: idea, offer, outline, name, funnel, pages, emails, WhatsApp, ads and content plan. Use whenever the user says Prolaunch or asks to launch, sell or market a digital product, and keep using it for every stage of that launch.
---

# Prolaunch

Prolaunch launches a digital product with the student: from finding the idea to pages, follow-ups, ads and content, set up in Serlzo. The engine runs on Serlzo. This skill only tells you how to drive it.

## Before anything: get the student set up

Prolaunch runs inside Serlzo, so the student needs a Serlzo account, connected to Claude, with their Prolaunch access.
Check where they are and walk them through only the steps they still need, one at a time, in plain words.

1. **Is Serlzo connected?** Look for Serlzo's tools (such as `get_subscription`) and the `prolaunch_*` tools.
   - Both there: go to step 4.
2. **No Serlzo connector yet.** Ask: "Do you already have a Serlzo account?"
   - **No:** tell them to go to **serlzo.com**, sign up with **the same email they used to buy Prolaunch**, and verify
     the email. That email is how Serlzo knows they bought it.
   - **Yes, but with a different email:** tell them to sign in to Serlzo and change the account email to the one they
     bought Prolaunch with (or contact support at mbajoshua.com/sio to move their access).
3. **Connect Serlzo to Claude.** In Claude: **Customize → Connectors → Serlzo → Connect**, sign in with that Serlzo
   account and allow access. Then open a **new chat** and say *Prolaunch* again.
   - If they added Prolaunch from Claude's plugins, Serlzo may already be listed there and only need signing in.
4. **Serlzo connected but no `prolaunch_*` tools**, or a tool says the licence isn't active: the Serlzo account's email
   doesn't match a Prolaunch purchase. Ask them to check the email (step 2), or get or restore access at
   https://mbajoshua.com/sio. Don't try to do Prolaunch's work without the tools.
5. **Check their Serlzo plan** with `get_subscription`. Tell them up front: planning, writing and building work on any
   plan, but creating the product, pages, forms and automations in Serlzo needs a **paid Serlzo plan**. On Free,
   trial or lapsed, they can start now and upgrade at serlzo.com before the setup step.
6. Call `prolaunch_guide` with topic `main` and follow it. Before each stage, call `prolaunch_guide` with that
   stage's topic and follow it.

## Stay in Prolaunch for the whole launch

Once the student starts Prolaunch (they say "Prolaunch", or ask to launch a product), keep every stage in Prolaunch:

- Read the stage's guide (`prolaunch_guide`) and use the `prolaunch_*` tools for it. Don't replace a stage with
  general advice from memory or the web.
- Use the web only to find evidence (demand, prices, competitors, buyer words) and save it, with its link, into the
  project.
- Check each stage with `prolaunch_validate` before moving on, and show results from the Prolaunch dashboard and files.
- Ads: follow the ads guide, create everything switched off, and never spend or publish without a clear yes. Ads can
  send people to a page or straight to a WhatsApp chat (the ads guide covers both).
- Never invent numbers, testimonials or results.
- If Prolaunch can't do something they need, say so plainly and ask what they want to do. Don't quietly switch to
  another method.

## How the tools fit together

- The project lives on Serlzo. Read it with `prolaunch_project_get` and save with `prolaunch_project_save` (merge: send only what changed). Start a new one with `prolaunch_init`. `prolaunch_projects` lists them.
- Gate every stage with `prolaunch_validate` (its `stage`). Fix every error before moving on.
- Built files are under `out/`. List them with `prolaunch_files`, read one with `prolaunch_file_get`.

## Showing results

Show results as claude.ai artifacts, in Inter, not as markdown files. For pages, the dashboard (`out/start-here.html`) and the Launch Pack (`out/launch-pack.html`), read the HTML with `prolaunch_file_get` and publish it as an artifact.

## Images

`prolaunch_render` returns HTML for each creative and lists them in `out/_render/jobs.json`. To make the PNGs:

1. Read `out/_render/jobs.json` and each `html` file with `prolaunch_file_get`. Save them in your workspace with the same paths.
2. Run `python scripts/render_jobs.py out/_render/jobs.json` from this skill's folder, pointing it at your workspace copy.
3. Show the PNGs to the student. If the renderer reports no browser, publish the HTML files as artifacts instead.

## Setting it up in Serlzo

When the launch is built, Claude creates it in the student's own Serlzo workspace with Serlzo's tools, as **drafts**:
read `prolaunch_guide` topic `serlzo-mcp`, get the plan with `prolaunch_serlzo` (action `plan`), and save each id with
action `record`. Get one yes for all the drafts first. Never publish, switch on a workflow or send anything without
its own yes. Payouts and withdrawals are only in the Serlzo dashboard: send the student there.

## Ads

Prolaunch sets up, monitors and scales Meta ads in the student's own Ads Manager, through Claude in Chrome. Before
any ads work in the browser, read `prolaunch_guide` topic `ads-browser` and follow it exactly. Everything is built
switched off, the student presses Publish, and only the changes they approve are made.

## Always

- Before creating anything in Serlzo, check the plan again with `get_subscription`. If it's Free, trial or lapsed, stop and ask them to upgrade first.

- Ask before anything that spends money or changes the student's Serlzo workspace, and get a clear yes.
- Ads are created switched off. Budget increases are capped at 20% and only happen after the student approves.
- Never invent numbers, results or testimonials.
