# 2026 Work Wrapped

Spotify Wrapped, but for your work year: meetings survived, emails sent, Teams messages, Jira tickets, commits and your
work persona, as tap-through story cards.

**Card page:** https://irynaz.github.io/CorpoYearWrapped/

## How to make yours

1. Copy the prompt from [PROMPT.md](PROMPT.md) and paste it into Claude (best with the Microsoft 365, Jira and GitHub
   connectors on; without them Claude asks you a few quick questions).
2. Claude replies with a short block of numbers (JSON). Copy it.
3. Open the card page, paste it, tap through your cards.

Developers: count your Git year locally and for free, then paste its output together with Claude's:

```
python git_stats.py ~/code          # every repo inside ~/code; or: python git_stats.py repoA repoB
```

## Privacy

The card page is one static HTML file with no external requests: your numbers are turned into cards in your own browser
and are never sent anywhere. `git_stats.py` only reads your local repos. The prompt asks Claude to count only, never to
quote messages, and to use first names only.

## Safety

- The page carries a strict Content-Security-Policy: it can run only its own code and cannot contact any server, so
  nothing pasted (or injected) can send your numbers anywhere.
- Open the card page from the advent calendar door or this README, never from a link inside Claude's answer: an email
  or chat Claude reads could try to swap the link (prompt injection).
- The cards name a teammate and some numbers may feel personal: check them before you share a screenshot.
- Repo owner: keep two-factor authentication on, since this page is linked from the calendar.

## Token economy

Claude only returns about 1 KB of numbers; the cards are drawn by the page, not written by the AI. Git is counted by the
script, not by the AI.

## Claude skill (optional)

`skill/work-wrapped.zip` is the same prompt as a Claude skill. A Claude organisation admin can add it; then people just ask
Claude for "my 2026 work Wrapped".

## Publish on GitHub Pages

Push this folder as a repo, then Settings > Pages > Deploy from branch > `main` / root. The page is then at
`https://<you>.github.io/<repo>/`. If that is not https://irynaz.github.io/CorpoYearWrapped/, rebuild with `--page` (or replace the address in PROMPT.md).
