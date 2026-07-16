---
aliases:
  - Source Library
tags:
  - vault/capoeira
  - moc/99_research/00_source_library
  - type/moc
  - section/source_library
---
# Source Library

> [!summary]
> This is the indexed evidence system for the Capoeira Palmares Orlando vault. It is designed to be auditable, reusable, and rebuildable.

## Core Rule

This is not a dump of PDFs.

Use indexed references by default. Only bring files into the workspace when they are client-critical and cannot be reliably referenced from their original location.

## Start Here

1. [[99_research/00_source_library/source_index|Automated Source Index]]
2. [[99_research/00_source_library/citation_style|Citation Style]]
3. [[99_research/00_source_library/client_sources/README|Client Sources]]
4. [[99_research/00_source_library/framework_cards/README|Framework Cards]]
5. [[99_research/00_source_library/book_briefs/README|Book Briefs]]
6. [[99_research/00_source_library/deck_briefs/README|Deck Briefs]]

## Automation

Rebuild the indexed source library with:

- `npm.cmd run build:sources`
- `npm.cmd run build:workspace`

That process regenerates:

- source cards
- extracted previews
- book briefs
- deck briefs
- framework catalog
- source index

## What Lives Here

- source cards for client-specific or high-priority sources
- book briefs for strategic reading
- deck briefs for benchmark presentation structure
- framework cards for reusable consulting models

## Folder Guide

- `client_sources/` - client-specific sources and high-priority local files
- `framework_cards/` - reusable consulting and GTM frameworks
- `book_briefs/` - strategic reading summaries and direct application notes
- `deck_briefs/` - benchmark articles, decks, and storyline references
- `source_index.md` - machine-managed source catalog
- `citation_style.md` - standard for citing and reusing sources
## Related Notes

- [[Home]]
- [[99_research/00_source_library/README|Source Library]]
- [[99_research/00_source_library/source_index|Automated Source Index]]
