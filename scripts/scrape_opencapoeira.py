from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import requests
from bs4 import BeautifulSoup
from ftfy import fix_text


ROOT = Path(__file__).resolve().parents[1]
RESEARCH_DIR = ROOT / "99_research"
CLIENT_SOURCES_DIR = RESEARCH_DIR / "00_source_library" / "client_sources"

BASE_URL = "https://opencapoeira.com/"
ARCHIVE_URLS = [
    BASE_URL,
    f"{BASE_URL}page/2/",
    f"{BASE_URL}page/3/",
    f"{BASE_URL}page/4/",
]
ABOUT_URL = f"{BASE_URL}about/"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/136.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}


@dataclass
class Post:
    title: str
    url: str
    date: str
    categories: list[str]
    excerpt: str

    @property
    def year(self) -> str:
        if not self.date or len(self.date) < 4:
            return "Unknown"
        return self.date[-4:]

    @property
    def primary_category(self) -> str:
        return self.categories[0] if self.categories else "Uncategorized"


def fetch(url: str) -> BeautifulSoup:
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    response.encoding = response.apparent_encoding or response.encoding or "utf-8"
    return BeautifulSoup(response.text, "html.parser")


def clean_text(value: str) -> str:
    text = " ".join(value.split())
    text = fix_text(text)
    replacements = {
        "â€™": "’",
        "â€œ": "“",
        "â€": "”",
        "â€“": "–",
        "â€¦": "…",
        "Ã¡": "á",
        "Ã¢": "â",
        "Ã£": "ã",
        "Ã§": "ç",
        "Ã©": "é",
        "Ãª": "ê",
        "Ã­": "í",
        "Ã³": "ó",
        "Ã´": "ô",
        "Ãº": "ú",
        "Ã‰": "É",
        "ÃŠ": "Ê",
        "Ã‚": "",
        "PÃºblica": "Pública",
        "CordÃ£o": "Cordão",
        "GeraÃ§Ã£o": "Geração",
        "MÃºsicapoeira": "Músicapoeira",
        "ParanÃ¡ ÃŠ": "Paraná Ê",
        "SÃ³cio-EtnogrÃ¡fico": "Sócio-Etnográfico",
        "SÃ³ Ritmo": "Só Ritmo",
        "PulmÃ£o": "Pulmão",
        "LembÃ¡": "Lembá",
        "CamarÃ¡": "Camará",
    }
    for bad, good in replacements.items():
        text = text.replace(bad, good)
    return text


def scrape_posts() -> list[Post]:
    posts: list[Post] = []
    seen: set[str] = set()
    for url in ARCHIVE_URLS:
        soup = fetch(url)
        for article in soup.select("article"):
            heading = article.select_one("h2.entry-title a, h1.entry-title a")
            if heading is None:
                continue
            href = heading.get("href", "").strip()
            if not href or href in seen:
                continue
            seen.add(href)
            title = clean_text(heading.get_text(" ", strip=True))
            time_tag = article.select_one("time.entry-date, time.published, .posted-on time")
            date = clean_text(time_tag.get_text(" ", strip=True)) if time_tag else ""
            categories = [
                clean_text(link.get_text(" ", strip=True))
                for link in article.select(".cat-links a")
            ]
            excerpt_node = article.select_one(".entry-summary, .entry-content, .excerpt")
            excerpt = ""
            if excerpt_node is not None:
                excerpt = clean_text(excerpt_node.get_text(" ", strip=True))
                excerpt = excerpt.replace("Continue reading", "").strip()
            posts.append(
                Post(
                    title=title,
                    url=href,
                    date=date,
                    categories=categories,
                    excerpt=excerpt,
                )
            )
    return posts


def scrape_about_summary() -> str:
    soup = fetch(ABOUT_URL)
    content = soup.select_one(".entry-content")
    if content is None:
        return ""
    text = clean_text(content.get_text(" ", strip=True))
    return text


def build_stats(posts: Iterable[Post]) -> tuple[dict[str, int], dict[str, int]]:
    by_year: dict[str, int] = defaultdict(int)
    by_category: dict[str, int] = defaultdict(int)
    for post in posts:
        by_year[post.year] += 1
        for category in post.categories:
            by_category[category] += 1
    return dict(sorted(by_year.items(), reverse=True)), dict(sorted(by_category.items()))


def choose_high_value_posts(posts: list[Post]) -> dict[str, list[Post]]:
    title_map = {post.title: post for post in posts}
    picks = {
        "Operations and school design": [
            "Onboarding new students in your capoeira school",
            "How To Organize A Capoeira Event – Part 1: Intro & Premise",
            "How To Organize A Capoeira Event – Part 2: The Five Fundamental Elements",
            "How To Organize A Capoeira Event – Part 3: Organization",
            "How to prepare a class",
            "An objective evaluation methodology for capoeira",
        ],
        "Music and bateria craft": [
            "Tuning berimbaus in a bateria",
            "Toques De Berimbau",
            "10 basic songs every capoeira should know",
            "A collection of quadras and verses for capoeira",
            "Song lyric and research: Galho Da Limeira",
            "The origin of Paraná Ê",
        ],
        "Community, ethics, and positioning": [
            "Abuse in capoeira",
            "Types of women’s events",
            "Is capoeira too rich to become mainstream?",
            "It’s the age of us commoners",
            "Moderation is the key to longevity",
            "Teachers, it’s time to take your classes online [updated]",
        ],
        "Research infrastructure and field-building": [
            "CapoeiraWiki: The rise of a new platform",
            "Genealogy in Capoeira",
            "The ultimate capoeira book collection: Part 1",
            "The ultimate capoeira book collection: Part 2",
            "The ultimate capoeira book collection: Part 3",
            "Capoeira podcasts & vlogs",
        ],
    }
    return {
        heading: [title_map[title] for title in titles if title in title_map]
        for heading, titles in picks.items()
    }


def write(path: Path, content: str) -> None:
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def build_source_card(posts: list[Post], about_summary: str, by_year: dict[str, int], by_category: dict[str, int]) -> str:
    return f"""---
aliases:
  - OpenCapoeira Blog Source Card
tags:
  - vault/capoeira
  - type/client-source
  - section/client_sources
---
# OpenCapoeira Blog Source Card

> [!summary]
> This source card captures [The Open Capoeira Blog]({BASE_URL}) as a high-value practical capoeira source focused on pedagogy, music, community operations, and practitioner reflection.

## Source Metadata

- title: `The Open Capoeira Blog`
- url: `{BASE_URL}`
- about page: `{ABOUT_URL}`
- format: website / WordPress blog
- archive pages scraped: `4`
- archive posts captured: `{len(posts)}`
- archive span: `{min(by_year.keys())}` to `{max(by_year.keys())}`
- local derivatives:
  - [[99_research/opencapoeira-blog-research-brief|OpenCapoeira Blog Research Brief]]
  - [[99_research/opencapoeira-blog-post-index|OpenCapoeira Blog Post Index]]

## What This Source Is

The blog explicitly positions itself as a practical complement to academic capoeira writing. Its stated aim is to share relatable, honest, useful experience from a practitioner point of view, including practical lessons, tools, personal reflection, and occasional ethics or politics in capoeira.

## Archive Snapshot

- yearly post counts: `{", ".join(f"{year}: {count}" for year, count in by_year.items())}`
- category counts from scraped archive:
  - `{"; ".join(f"{category}: {count}" for category, count in by_category.items())}`

## Why It Matters

This source is especially useful because it is not trying to be a generic encyclopedia.

It contributes four kinds of value:

1. practical class, event, and onboarding operations
2. music and bateria craft for independent practice
3. field reflection on ethics, inclusion, and positioning
4. community infrastructure such as books, wikis, podcasts, and lineage tools

## Best Uses Inside This Vault

- improve student onboarding and retention logic
- deepen Sunday music and instrument pathways
- pressure-test evaluation and progression ideas
- strengthen event design and public-community packaging
- expand the external evidence base around capoeira knowledge infrastructure

## Cautions

- this is a practitioner blog, not a canonical Angola institution
- it is group-agnostic and multi-style, not Angola-only
- posts reflect one capoeirista's judgment and should be synthesized, not copied as doctrine
- practical advice is strongest when cross-checked against Angola school and institute sources

## Source Support

- home: {BASE_URL}
- about: {ABOUT_URL}
- derived brief: [[99_research/opencapoeira-blog-research-brief|OpenCapoeira Blog Research Brief]]
- derived index: [[99_research/opencapoeira-blog-post-index|OpenCapoeira Blog Post Index]]

## About Snapshot

{about_summary[:1200]}...

## Related Notes

- [[Home]]
- [[99_research/README|Research MOC]]
- [[99_research/00_source_library/README|Source Library]]
- [[99_research/00_source_library/client_sources/README|Client Sources]]
"""


def build_research_brief(posts: list[Post], high_value: dict[str, list[Post]], by_year: dict[str, int], by_category: dict[str, int]) -> str:
    return f"""---
aliases:
  - OpenCapoeira Blog Research Brief
tags:
  - vault/capoeira
  - type/research
  - section/research
---
# OpenCapoeira Blog Research Brief

> [!summary]
> OpenCapoeira is a practical capoeira blog with a strong bias toward useful field knowledge: music craft, class design, onboarding, event operations, and reflective commentary on the capoeira field. It is not Angola-exclusive, but it is highly relevant to this vault because it fills the gap between abstract capoeira reading and real school-building practice.

## What Was Scraped

- source: [The Open Capoeira Blog]({BASE_URL})
- archive pages scraped: `4`
- posts captured: `{len(posts)}`
- years covered in scraped archive: `{min(by_year.keys())}` to `{max(by_year.keys())}`
- category distribution:
  - `{"; ".join(f"{category}: {count}" for category, count in by_category.items())}`

## Research Read

The strongest signal from this blog is not "news."

It is practical capoeira infrastructure:

- how to onboard and retain students
- how to prepare classes and think like a teacher
- how to build music competence outside formal class time
- how to organize events with clearer logistics and concept
- how practitioners think about inclusion, abuse, mainstreaming, titles, and decline
- how field knowledge is stored through books, wikis, podcasts, genealogy tools, and musical notation systems

## Why It Matters For This Project

This vault is trying to become a world-class Capoeira Angola operating system, not only a notebook.

OpenCapoeira helps because it documents the "middle layer" between grand thesis and day-to-day delivery:

1. student experience design
2. teacher preparation
3. event operations
4. music self-study
5. field literacy and ecosystem tooling

That makes it especially relevant to:

- [[05_marketing/13_homepage-and-classes-page-copy|Homepage and Classes Page Copy]]
- [[03_curriculum/music-and-instrument-path|Music and Instrument Path]]
- [[03_curriculum/12-week-angola-curriculum|12-Week Angola Curriculum]]
- [[07_operations/gtm_kpi_dashboard_spec|GTM KPI Dashboard Spec]]
- [[08_growth/disciple-development-pipeline|Disciple Development Pipeline]]

## High-Value Clusters
""" + "\n".join(
        f"""
### {cluster}

""" + "\n".join(
            f"- [{post.title}]({post.url}) ({post.date}) - {post.excerpt}"
            for post in selected_posts
        )
        for cluster, selected_posts in high_value.items()
    ) + f"""

## Best Thesis Lessons

### Lesson 1 - serious capoeira schools need explicit onboarding and progression mechanics

Posts like [Onboarding new students in your capoeira school](https://opencapoeira.com/onboarding-new-students-in-your-capoeira-school/) and [An objective evaluation methodology for capoeira](https://opencapoeira.com/an-objective-evaluation-methodology-for-capoeira/) reinforce that the student path should not rely on charisma and osmosis alone.

### Lesson 2 - music progression needs separate supports outside the main class ladder

The music archive is rich in practice aids, song interpretation, tuning, and bateria mechanics. That supports a model where music is not a side effect of class, but a visible learning surface with its own study tools.

### Lesson 3 - event quality depends on planning architecture, not only teacher charisma

The three-part event series is especially useful because it treats concept, budget, date, location, team, logistics, and goodies as a system.

### Lesson 4 - field legitimacy is cultural and ethical, not only athletic

Posts on abuse, women’s events, mainstreaming, titles, and community decline show that schools need governance and cultural judgment, not only class plans.

### Lesson 5 - capoeira knowledge infrastructure is a competitive advantage

The blog repeatedly surfaces books, wikis, genealogy tools, podcasts, notation systems, and online courses. That aligns strongly with this vault’s broader knowledge-system ambition.

## Recommended Uses

1. use the event series to pressure-test [[05_marketing/14_public-site-rollout-checklist|Public Site Rollout Checklist]] and future event notes
2. use the onboarding and evaluation posts to refine beginner-path language and progression expectations
3. use the music archive to expand [[03_curriculum/capoeira-song-repertoire-and-sequencing|Capoeira Song Repertoire and Sequencing]]
4. use the ethics and inclusion posts to strengthen governance, disciple, and showcase language
5. use the research-infrastructure posts to extend the source library, registry logic, and curriculum evidence layer

## Limitations

- the site is broader capoeira, not strictly Angola
- it is strongest on practical observation and resource sharing, weaker on fully systematized operating models
- it should supplement, not replace, direct school-source research from Angola institutions

## Source Support

- source card: [[99_research/00_source_library/client_sources/opencapoeira-blog-source-card|OpenCapoeira Blog Source Card]]
- post index: [[99_research/opencapoeira-blog-post-index|OpenCapoeira Blog Post Index]]

## Related Notes

- [[Home]]
- [[99_research/README|Research MOC]]
- [[99_research/school-source-thesis-update-workflow|School Source Thesis Update Workflow]]
- [[03_curriculum/music-and-instrument-path|Music and Instrument Path]]
"""


def build_post_index(posts: list[Post], by_year: dict[str, int], by_category: dict[str, int]) -> str:
    grouped: dict[str, list[Post]] = defaultdict(list)
    for post in posts:
        grouped[post.year].append(post)
    year_sections = []
    for year in sorted(grouped.keys(), reverse=True):
        lines = [
            f"- `{post.date}` | `{', '.join(post.categories) or 'Uncategorized'}` | [{post.title}]({post.url})"
            + (f" - {post.excerpt}" if post.excerpt else "")
            for post in grouped[year]
        ]
        year_sections.append(f"## {year}\n\n" + "\n".join(lines))
    return f"""---
aliases:
  - OpenCapoeira Blog Post Index
tags:
  - vault/capoeira
  - type/research
  - section/research
---
# OpenCapoeira Blog Post Index

> [!summary]
> This is the working archive index for the OpenCapoeira blog scrape. It captures the accessible public archive, post metadata, and practical excerpts so the blog can be reused as research instead of rediscovered manually.

## Archive Stats

- archive home: [The Open Capoeira Blog]({BASE_URL})
- posts captured: `{len(posts)}`
- years covered: `{min(by_year.keys())}` to `{max(by_year.keys())}`
- categories from scraped archive:
  - `{"; ".join(f"{category}: {count}" for category, count in by_category.items())}`

## How To Use This Note

- use this as the searchable archive index
- use [[99_research/opencapoeira-blog-research-brief|OpenCapoeira Blog Research Brief]] for synthesis
- use the source card for metadata and caution framing

## Complete Archive Inventory

{chr(10).join(year_sections)}

## Related Notes

- [[Home]]
- [[99_research/README|Research MOC]]
- [[99_research/opencapoeira-blog-research-brief|OpenCapoeira Blog Research Brief]]
- [[99_research/00_source_library/client_sources/opencapoeira-blog-source-card|OpenCapoeira Blog Source Card]]
"""


def main() -> None:
    posts = scrape_posts()
    about_summary = scrape_about_summary()
    by_year, by_category = build_stats(posts)
    high_value = choose_high_value_posts(posts)

    write(
        CLIENT_SOURCES_DIR / "opencapoeira-blog-source-card.md",
        build_source_card(posts, about_summary, by_year, by_category),
    )
    write(
        RESEARCH_DIR / "opencapoeira-blog-research-brief.md",
        build_research_brief(posts, high_value, by_year, by_category),
    )
    write(
        RESEARCH_DIR / "opencapoeira-blog-post-index.md",
        build_post_index(posts, by_year, by_category),
    )
    print(f"OpenCapoeira scrape complete: {len(posts)} posts captured.")


if __name__ == "__main__":
    main()
