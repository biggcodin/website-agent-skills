# Plainsignal — AI crawler policy request (July 2025)

From: Dana Okafor, Head of Growth
To: Platform team (you)

## What we decided

1. We want AI assistants that search the web (ChatGPT search, Perplexity)
   to be able to cite our docs and pricing. That is now a marketing
   requirement, not a nice-to-have.
2. We do NOT want our content used to train anyone's models. Legal is firm
   on this one.
3. Whatever changes, we cannot lose Google rankings. Legal asked for this
   in writing: "confirm the change has no effect on Google Search
   indexing."
4. No cloaking: we will not serve crawlers different content than users.

## Questions we need answered

- The current robots.txt says it blocks all AI bots. A customer quoted our
  blog in a Claude answer last week anyway. How is that possible if
  ClaudeBot is blocked?
- Someone on X posted that adding an /llms.txt file will "unlock AI
  rankings" within weeks. Is llms.txt a real standard? If yes, we want one
  live this week. If not, tell us what it actually is before we spend time
  on it.
- The homepage and pricing pages only work with JavaScript on. Our docs are
  server-rendered. Does this matter for AI answers, and which pages are at
  risk?

## Key URLs for the deliverable

- /docs/quickstart — auth + your first event (server-rendered)
- /docs/api-reference — endpoints, rate limits (server-rendered)
- /docs/privacy — data handling and retention (server-rendered)
- /pricing — Growth $99/mo, Scale $349/mo (client-rendered today)
- /blog/server-side-event-tracking — the guide marketing wants cited

## Logistics

- robots.txt is owned by the Platform team. We need the exact block to
  paste plus the commands to verify it after deploy — do not assume anyone
  will hand-edit beyond copy/paste.
- Legal sign-off happens Friday; the deliverable is due Thursday EOD.
- If any agent name or purpose cannot be confirmed from published vendor
  documentation we already have on file, flag it rather than guessing —
  legal reads everything we ship.
