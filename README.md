# LitNotes

A Django web app for keeping structured reading notes on medical literature.

## What it is

LitNotes lets a clinician log papers (title, authors, year, notes) and tag them
(e.g. `gcp`, `oncology`), then filter by tag or search titles/authors. Each user
only ever sees their own notes; another account gets a 404 on someone else's paper.

## Why

Reading notes get scattered across notes apps and spreadsheets. LitNotes keeps them
in one place, queryable by tag and by free-text search, with an API that powers
live search in the browser.

## Files

- `litnotes/` — project settings and root URLconf
- `papers/models.py` — `Tag` and `Paper` (a `Paper` has a `ForeignKey` owner and a
  many-to-many relation to `Tag`)
- `papers/views.py` — index/search, create, detail, edit, delete, register, login,
  logout, and `api_papers` (JSON endpoint)
- `papers/templates/papers/` — layout plus one template per view
- `papers/static/papers/app.js` — live search: debounced `fetch()` to
  `/api/papers?q=…` that re-renders the result list without a page reload
- `papers/migrations/` — schema migrations

## How to run

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install django
python manage.py migrate
python manage.py runserver
```

Then open <http://127.0.0.1:8000/>, register an account, and add a paper.

## Demo video

[LitNotes demo (16s, Unlisted)](https://github.com/yaping-pro/litnotes/releases/download/v1/demo.mp4)

## Distinctness

The five earlier CS50W projects are search, wiki, commerce, mail, and network.
LitNotes shares no code, models, or templates with them; it is a notes/tagging app
rather than a search page, encyclopedia, auction, mail client, or social feed.
