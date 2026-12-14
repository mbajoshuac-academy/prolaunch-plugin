---
name: prolaunch
description: Launch a digital product end to end: idea, offer, outline, name, funnel, pages, emails, WhatsApp, ads and content plan. Use when the user says prolaunch or wants to launch a product.
---

# Prolaunch

Prolaunch launches a digital product with the student: from finding the idea to pages, follow-ups, ads and content, set up in Serlzo. The engine runs on Serlzo. This skill only tells you how to drive it.

## Before anything

1. Check that the **Serlzo** connector is connected and that its `prolaunch_*` tools are available.
   - No Serlzo connector: tell the student to connect Serlzo in Claude (Customize → Connectors) and sign in with the Serlzo account they used to buy Prolaunch, then start a new chat.
   - Serlzo connected but no `prolaunch_*` tools, or a tool says the licence isn't active: tell them to get or restore access at https://mbajoshua.com/sio. Don't try to do Prolaunch's work without the tools.
2. Call `prolaunch_guide` with topic `main` and follow it. Before each stage, call `prolaunch_guide` with that stage's topic and follow it.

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

## Ads

Prolaunch sets up, monitors and scales Meta ads in the student's own Ads Manager, through Claude in Chrome. Before
any ads work in the browser, read `prolaunch_guide` topic `ads-browser` and follow it exactly. Everything is built
switched off, the student presses Publish, and only the changes they approve are made.

## Always

- Before any step that creates things in Serlzo (products, pages, forms, lists, automations), check the student's plan with Serlzo's `get_subscription`. On a Free, trial or lapsed plan, tell them those steps need a paid Serlzo plan and to upgrade first. Planning and writing work on any plan.

- Ask before anything that spends money or changes the student's Serlzo workspace, and get a clear yes.
- Ads are created switched off. Budget increases are capped at 20% and only happen after the student approves.
- Never invent numbers, results or testimonials.
