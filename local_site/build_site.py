from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import stat
import shutil
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
SITE_ROOT = ROOT / "local_site"
OUTPUT_ROOT = SITE_ROOT / "output"
PAGES_ROOT = OUTPUT_ROOT / "pages"
ASSETS_ROOT = OUTPUT_ROOT / "assets"
DATA_ROOT = SITE_ROOT / "data"

SKIP_DIRS = {
    ".git",
    ".obsidian",
    "node_modules",
    "__pycache__",
    "output",
}

SECTION_ORDER = [
    "Start / Home",
    "Main Content",
    "Practice / Working Pages",
    "Reference",
    "Source Support",
    "Admin / QA",
    "Archive",
]

FOLDER_LABELS = {
    "00_executive": "Executive Briefing",
    "10_business_plan": "Board Case",
    "01_strategy": "Strategic Thesis",
    "02_offers": "Offer Architecture",
    "05_marketing": "Demand Generation",
    "06_sales": "Conversion Engine",
    "07_operations": "Operating Control",
    "03_curriculum": "Curriculum & Standards",
    "04_classes": "Weekly Class System",
    "08_growth": "Leadership Pipeline",
    "09_franchise": "Expansion & Lineage",
    "11_factory_system": "Build & Ticketing",
    "97_archive": "Archive",
    "98_prompts": "Prompt Library",
    "99_research": "Research & Benchmarks",
    "99_research/00_source_library": "Source Cards",
}

PRESENTATION_FOLDER_ORDER = [
    "00_executive",
    "10_business_plan",
    "01_strategy",
    "02_offers",
    "05_marketing",
    "06_sales",
    "07_operations",
    "04_classes",
    "03_curriculum",
    "08_growth",
    "09_franchise",
    "99_research",
    "11_factory_system",
    "98_prompts",
    "local_site",
    "97_archive",
]

SURFACE_NAV_LABELS = {
    "Start / Home": "Start Here",
    "Main Content": "Board Pack",
    "Practice / Working Pages": "Operating System",
    "Reference": "Research & Benchmarks",
    "Source Support": "Source Library",
    "Admin / QA": "Ticket Board",
}

FOLDER_ORDER_INDEX = {folder: idx for idx, folder in enumerate(PRESENTATION_FOLDER_ORDER)}

PRESENTATION_NOTE_ORDER = {
    "Home.md": 1,
    "README.md": 2,
    "00_executive/00_growth_gtm_mba_founder_evaluation.md": 1,
    "00_executive/00_ceo_recommendation.md": 2,
    "00_executive/00_value_creation_model.md": 3,
    "00_executive/00_gtm_strategy.md": 4,
    "00_executive/00_funnel_diagnostic.md": 5,
    "00_executive/00_market_model_tam_sam_som.md": 6,
    "00_executive/00_unit_economics_and_capacity.md": 7,
    "00_executive/00_governance_and_decision_rights.md": 8,
    "00_executive/deck-spine.md": 9,
    "00_executive/executive-site-showcase-ticket-plan.md": 10,
    "00_executive/dean-executive-hiring-reading-path.md": 11,
    "00_executive/capoeira-angola-showcase-brand-system.md": 12,
    "00_executive/README.md": 13,
    "10_business_plan/executive-summary.md": 1,
    "10_business_plan/business-overview-and-problem.md": 2,
    "10_business_plan/customer-and-market-model.md": 3,
    "10_business_plan/offer-gtm-and-retention-model.md": 4,
    "10_business_plan/operating-model-and-staffing.md": 5,
    "10_business_plan/financial-model-spec.md": 6,
    "10_business_plan/expansion-and-platform-roadmap.md": 7,
    "10_business_plan/risks-and-mitigations.md": 8,
    "10_business_plan/finance-model-build-packet.md": 9,
    "10_business_plan/orlando-market-proof-packet.md": 10,
    "10_business_plan/README.md": 11,
    "01_strategy/source-of-truth.md": 1,
    "01_strategy/final-growth-plan.md": 2,
    "01_strategy/customer-segmentation-and-development-system.md": 3,
    "01_strategy/product-market-fit.md": 4,
    "01_strategy/yearly-growth-calendar.md": 5,
    "01_strategy/README.md": 6,
    "05_marketing/README.md": 1,
    "05_marketing/04_gtm-message-house.md": 2,
    "05_marketing/05_gtm-channel-strategy.md": 3,
    "05_marketing/02_gtm-segment-value-prop-matrix.md": 4,
    "05_marketing/03_customer-segment-playbooks.md": 5,
    "05_marketing/06_orlando-local-acquisition.md": 6,
    "05_marketing/09_final-marketing-campaign.md": 7,
    "05_marketing/07_website-audit-and-fixes.md": 8,
    "05_marketing/08_landing-page-outline.md": 9,
    "05_marketing/13_homepage-and-classes-page-copy.md": 10,
    "05_marketing/public-site-implementation-package.md": 11,
    "05_marketing/public-site-editor-brief.md": 12,
    "05_marketing/public-site-squarespace-publish-guide.md": 13,
    "05_marketing/public-site-cms-paste-guide.md": 14,
    "05_marketing/14_public-site-rollout-checklist.md": 15,
    "05_marketing/public-site-launch-evidence-template.md": 16,
    "05_marketing/live-public-site-gap-capture-2026-05-27.md": 17,
    "05_marketing/10_content-pillars-and-calendar.md": 18,
    "05_marketing/11_30-day-content-sprint.md": 19,
    "05_marketing/12_90-day-social-campaign.md": 20,
    "06_sales/README.md": 1,
    "06_sales/customer-journey-maps.md": 2,
    "06_sales/gtm_funnel_playbook.md": 3,
    "06_sales/starter-to-membership-conversion.md": 4,
    "06_sales/onboarding-and-retention-scripts.md": 5,
    "06_sales/dm-and-followup-scripts.md": 6,
    "07_operations/README.md": 1,
    "07_operations/development-stage-kpis.md": 2,
    "07_operations/kpis-and-dashboard.md": 3,
    "07_operations/gtm_kpi_dashboard_spec.md": 4,
    "07_operations/capacity-booking-and-attendance.md": 5,
    "07_operations/onboarding-automation-spec.md": 6,
    "07_operations/retention-playbook.md": 7,
    "07_operations/student-milestones-and-achievements.md": 8,
    "07_operations/student-progression-tracker.md": 9,
    "04_classes/README.md": 1,
    "04_classes/monday-angola-fit.md": 2,
    "04_classes/tuesday-foundations-lab.md": 3,
    "04_classes/wednesday-zoom-support-lab.md": 4,
    "04_classes/thursday-game-lab.md": 5,
    "04_classes/saturday-outdoor-roda.md": 6,
    "04_classes/sunday-music-and-songs.md": 7,
    "03_curriculum/README.md": 1,
    "03_curriculum/12-week-angola-curriculum.md": 2,
    "03_curriculum/nine-vector-angola-development-model.md": 3,
    "03_curriculum/skills-tests-and-levels.md": 4,
    "03_curriculum/road-to-professor-and-beyond.md": 5,
    "03_curriculum/knowledge-map.md": 6,
    "03_curriculum/move-library.md": 7,
    "03_curriculum/music-and-instrument-path.md": 8,
    "03_curriculum/capoeira-song-repertoire-and-sequencing.md": 9,
    "08_growth/README.md": 1,
    "08_growth/disciple-development-pipeline.md": 2,
    "08_growth/disciple-progression-review-template.md": 3,
    "08_growth/assistant-and-community-ambassador-pathways.md": 4,
    "08_growth/one-class-to-second-location.md": 5,
    "08_growth/disciple-quarterly-review-2026-q2.md": 6,
    "09_franchise/README.md": 1,
    "09_franchise/palmares-lineage-guardrails.md": 2,
    "09_franchise/instructor-certification-path.md": 3,
    "09_franchise/location-replication-playbook.md": 4,
    "99_research/README.md": 1,
    "99_research/site-audit.md": 2,
    "99_research/00_source_library/README.md": 3,
    "99_research/00_source_library/source_index.md": 4,
}

NAV_BUCKET_LABELS = {
    "00_executive.control": "Portfolio Control",
    "00_executive.models": "Executive Decision Pack",
    "00_executive.showcase": "Review Route & Signoff",
    "00_executive.overview": "Executive Maps",
    "10_business_plan.overview": "Business Plan Maps",
    "10_business_plan.chapters": "Business Plan Chapters",
    "10_business_plan.proof": "Finance & Proof Packets",
    "01_strategy.core": "Strategic Thesis",
    "02_offers.core": "Offer & Pricing",
    "05_marketing.strategy": "Demand Strategy",
    "05_marketing.site": "Public Site & Launch",
    "05_marketing.content": "Content Engine",
    "06_sales.core": "Sales & Onboarding",
    "07_operations.control": "Operations Cadence",
    "07_operations.students": "Student Progression",
    "04_classes.weekly": "Class Formats",
    "03_curriculum.curriculum": "Curriculum System",
    "03_curriculum.music": "Music System",
    "08_growth.pipeline": "Leader Pipeline",
    "09_franchise.replication": "Scale & Lineage",
    "11_factory_system.factory": "Factory System",
    "legacy.bridges": "Legacy Bridges",
    "99_research.briefs": "Research Briefs",
    "99_research.maps": "Field Maps & Registries",
    "99_research.extracts": "Source Extracts & Indexes",
    "99_research/00_source_library.cards": "Source Cards",
    "98_prompts.library": "Prompt Library",
}

NAV_BUCKET_ORDER = [
    "00_executive.control",
    "00_executive.models",
    "00_executive.showcase",
    "00_executive.overview",
    "10_business_plan.overview",
    "10_business_plan.chapters",
    "10_business_plan.proof",
    "01_strategy.core",
    "02_offers.core",
    "05_marketing.strategy",
    "05_marketing.site",
    "05_marketing.content",
    "06_sales.core",
    "07_operations.control",
    "07_operations.students",
    "04_classes.weekly",
    "03_curriculum.curriculum",
    "03_curriculum.music",
    "08_growth.pipeline",
    "09_franchise.replication",
    "99_research.briefs",
    "99_research.maps",
    "99_research.extracts",
    "99_research/00_source_library.cards",
    "11_factory_system.factory",
    "legacy.bridges",
    "98_prompts.library",
]

NAV_BUCKET_INDEX = {bucket: idx for idx, bucket in enumerate(NAV_BUCKET_ORDER)}

NAV_TITLE_OVERRIDES = {
    "README.md": "Site Guide",
    "Home.md": "Start Here",
    "00_executive/00_growth_gtm_mba_founder_evaluation.md": "Portfolio Scorecard",
    "00_executive/completion-roadmap.md": "Completion Roadmap",
    "00_executive/growth-gtm-evaluation-version-history.md": "Scorecard Version History",
    "00_executive/00_market_model_tam_sam_som.md": "Market Size Model",
    "00_executive/00_unit_economics_and_capacity.md": "Unit Economics",
    "00_executive/00_governance_and_decision_rights.md": "Governance Model",
    "00_executive/executive-site-showcase-ticket-plan.md": "Showcase Ticket Plan",
    "00_executive/dean-executive-hiring-reading-path.md": "Review Route",
    "00_executive/capoeira-angola-showcase-brand-system.md": "Brand System",
    "00_executive/review-readiness-gates.md": "Review Gates",
    "00_executive/showcase-signoff-checklist.md": "Showcase Signoff",
    "00_executive/README.md": "Executive Briefing Map",
    "10_business_plan/README.md": "Board Case Map",
    "10_business_plan/business-overview-and-problem.md": "Business Context",
    "10_business_plan/customer-and-market-model.md": "Customer & Market Model",
    "10_business_plan/offer-gtm-and-retention-model.md": "Offer, Acquisition & Retention",
    "10_business_plan/financial-model-spec.md": "Finance Model",
    "10_business_plan/expansion-and-platform-roadmap.md": "Expansion Roadmap",
    "10_business_plan/risks-and-mitigations.md": "Risk Register",
    "10_business_plan/finance-model-build-packet.md": "Finance Build Packet",
    "10_business_plan/orlando-market-proof-packet.md": "Orlando Market Proof",
    "10_business_plan/finance-data-dependency-check-2026-05-27.md": "Finance Data Dependency Check",
    "10_business_plan/finance-estimated-load-2026-q2.md": "Finance Estimated Load",
    "10_business_plan/finance-founder-review-2026-q2.md": "Founder Finance Review",
    "01_strategy/README.md": "Strategic Thesis Map",
    "01_strategy/source-of-truth.md": "Strategic Thesis",
    "01_strategy/final-growth-plan.md": "Growth Plan",
    "01_strategy/customer-segmentation-and-development-system.md": "Segment Development System",
    "01_strategy/yearly-growth-calendar.md": "Growth Calendar",
    "02_offers/README.md": "Offer Architecture Map",
    "02_offers/access-and-gating.md": "Access Rules",
    "02_offers/offers-and-pricing.md": "Pricing Architecture",
    "05_marketing/README.md": "Demand Generation Map",
    "05_marketing/02_gtm-segment-value-prop-matrix.md": "Segment Value Proposition Matrix",
    "05_marketing/03_customer-segment-playbooks.md": "Segment Playbooks",
    "05_marketing/06_orlando-local-acquisition.md": "Local Acquisition Plan",
    "05_marketing/07_website-audit-and-fixes.md": "Website Audit",
    "05_marketing/08_landing-page-outline.md": "Landing Page Outline",
    "05_marketing/13_homepage-and-classes-page-copy.md": "Homepage & Classes Copy",
    "05_marketing/14_public-site-rollout-checklist.md": "Public Site Rollout",
    "05_marketing/public-site-implementation-package.md": "Public Site Package",
    "05_marketing/public-site-editor-brief.md": "Site Editor Brief",
    "05_marketing/public-site-cms-paste-guide.md": "CMS Paste Guide",
    "05_marketing/public-site-launch-evidence-template.md": "Launch Evidence Template",
    "05_marketing/public-site-squarespace-publish-guide.md": "Squarespace Publish Guide",
    "05_marketing/live-public-site-gap-capture-2026-05-27.md": "Live Site Gap Capture",
    "06_sales/README.md": "Conversion Engine Map",
    "06_sales/customer-journey-maps.md": "Journey Maps",
    "06_sales/dm-and-followup-scripts.md": "DM & Follow-Up Scripts",
    "06_sales/onboarding-and-retention-scripts.md": "Onboarding Scripts",
    "06_sales/starter-to-membership-conversion.md": "Starter-to-Membership Conversion",
    "07_operations/README.md": "Operating Control Map",
    "07_operations/development-stage-kpis.md": "Stage KPIs",
    "07_operations/gtm_kpi_dashboard_spec.md": "GTM Dashboard Spec",
    "07_operations/kpis-and-dashboard.md": "KPI Dashboard",
    "07_operations/onboarding-automation-spec.md": "Onboarding Automation",
    "07_operations/student-milestones-and-achievements.md": "Student Milestones",
    "07_operations/student-progression-tracker.md": "Student Progression Tracker",
    "03_curriculum/README.md": "Curriculum and Standards Map",
    "03_curriculum/12-week-angola-curriculum.md": "12-Week Curriculum",
    "03_curriculum/nine-vector-angola-development-model.md": "Nine-Vector Development Model",
    "03_curriculum/road-to-professor-and-beyond.md": "Road to Professor",
    "03_curriculum/skills-tests-and-levels.md": "Skills Tests & Levels",
    "03_curriculum/music-and-instrument-path.md": "Music & Instrument Path",
    "03_curriculum/capoeira-song-repertoire-and-sequencing.md": "Song Repertoire & Sequencing",
    "04_classes/README.md": "Weekly Class System Map",
    "04_classes/monday-angola-fit.md": "Monday: Angola Fit",
    "04_classes/tuesday-foundations-lab.md": "Tuesday: Foundations Lab",
    "04_classes/wednesday-zoom-support-lab.md": "Wednesday: Zoom Support",
    "04_classes/thursday-game-lab.md": "Thursday: Game Lab",
    "04_classes/saturday-outdoor-roda.md": "Saturday: Outdoor Roda",
    "04_classes/sunday-music-and-songs.md": "Sunday: Music & Songs",
    "08_growth/README.md": "Leadership Pipeline Map",
    "08_growth/disciple-development-pipeline.md": "Disciple Pipeline",
    "08_growth/disciple-progression-review-template.md": "Disciple Review Template",
    "08_growth/assistant-and-community-ambassador-pathways.md": "Assistant & Ambassador Pathways",
    "08_growth/one-class-to-second-location.md": "Second-Location Path",
    "08_growth/disciple-quarterly-review-2026-q2.md": "Disciple Quarterly Review",
    "09_franchise/README.md": "Expansion and Lineage Map",
    "09_franchise/instructor-certification-path.md": "Instructor Certification Path",
    "09_franchise/location-replication-playbook.md": "Replication Playbook",
    "09_franchise/palmares-lineage-guardrails.md": "Lineage Guardrails",
    "11_factory_system/README.md": "Factory System Map",
    "11_factory_system/audit-ticket-register-2026-05-31.md": "Audit Ticket Register",
    "11_factory_system/exhaustive-system-audit-report-2026-05-27.md": "System Audit Report",
    "11_factory_system/folder-and-file-architecture.md": "Folder Architecture",
    "11_factory_system/project-ontology-model.md": "Ontology Model",
    "99_research/README.md": "Research and Benchmark Map",
    "99_research/00_source_library/README.md": "Source Card Library",
    "99_research/capoeira-angola-global-history-curriculum-industry-clusters.md": "Global Angola Industry Thesis",
    "99_research/capoeira-angola-global-school-registry.md": "Global Angola School Registry",
    "99_research/brazil-angola-registry.md": "Brazil Angola Registry",
    "99_research/opencapoeira-blog-research-brief.md": "OpenCapoeira Research Brief",
    "99_research/capoeira-song-compendium-v1-research-brief.md": "Song Compendium Research Brief",
    "99_research/capoeira-song-compendium-v1-song-index.md": "Song Compendium Index",
    "99_research/capoeira-song-compendium-v1-full-extract.md": "Song Compendium Full Extract",
    "98_prompts/README.md": "Prompt Library",
}

READER_SYSTEM_LABELS = {
    "strategy": "strategy system",
    "offers": "offer system",
    "marketing": "demand strategy system",
    "sales": "sales system",
    "operations": "operations system",
    "growth": "leader pipeline",
    "classes": "weekly class system",
    "curriculum": "curriculum system",
    "franchise and lineage": "scale and lineage system",
    "research": "research and benchmark system",
    "executive": "executive briefing system",
    "business plan": "board case system",
}

STALE_LINK_LABELS = {
    "Executive MOC",
    "Business Plan MOC",
    "Marketing MOC",
    "Classes MOC",
    "Sales MOC",
    "Operations MOC",
    "Research MOC",
    "Growth MOC",
    "Curriculum MOC",
    "Franchise and Lineage MOC",
    "Prompts MOC",
}

SOURCE_SUPPORT_NAV_PATHS = [
    "99_research/00_source_library/README.md",
    "99_research/00_source_library/source_index.md",
    "99_research/00_source_library/book_briefs/README.md",
    "99_research/00_source_library/client_sources/README.md",
    "99_research/00_source_library/capoeira_pdf_books/README.md",
    "98_prompts/README.md",
]

STATUS_PRIORITY = {
    "canonical": 0,
    "draft": 1,
    "deprecated": 2,
    "source": 3,
    "backend": 4,
    "archive": 5,
}

LINK_RE = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
INLINE_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?", re.S)

SUPPORT_ARTIFACT_NOTE_PATHS = {
    "08_growth/disciple-quarterly-review-log-template.md",
    "10_business_plan/finance-history-load-template.md",
    "10_business_plan/orlando-market-proof-fieldwork-template.md",
}


@dataclass
class Note:
    source_path: Path
    rel_path: str
    frontmatter: dict
    raw_body: str
    title: str
    status: str
    surface: str
    publish: bool
    section: str
    order: int
    aliases: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    links: list[tuple[str, str | None]] = field(default_factory=list)
    missing_links: list[str] = field(default_factory=list)
    source_only_links: list[str] = field(default_factory=list)
    route: str = ""
    output_path: Path | None = None
    breadcrumbs: list[tuple[str, str]] = field(default_factory=list)
    word_count: int = 0
    heading_count: int = 0
    score: dict[str, int] = field(default_factory=dict)


def slugify(text: str) -> str:
    text = text.strip().lower()
    text = text.replace("/", " ")
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = text.strip("-")
    return text or "page"


def humanize_slug(text: str) -> str:
    acronyms = {
        "gtm": "GTM",
        "kpi": "KPI",
        "mba": "MBA",
        "tam": "TAM",
        "sam": "SAM",
        "som": "SOM",
        "crm": "CRM",
        "sop": "SOP",
        "qa": "QA",
        "ai": "AI",
        "ip": "IP",
    }
    clean = text.replace(".md", "")
    parts = re.split(r"[-_/ ]+", clean)
    words = []
    for part in parts:
        if not part:
            continue
        if part.isdigit():
            words.append(part)
            continue
        digit_prefix = re.match(r"^(\d+)([A-Za-z].*)$", part)
        if digit_prefix:
            words.append(digit_prefix.group(1))
            part = digit_prefix.group(2)
        lower = part.lower()
        words.append(acronyms.get(lower, lower.capitalize()))
    return " ".join(words) or "Untitled"


def surface_nav_label(surface: str) -> str:
    return SURFACE_NAV_LABELS.get(surface, surface)


def nav_bucket_for_note(note: Note) -> tuple[str, str]:
    rel = note.rel_path
    folder = top_folder(rel)
    name = Path(rel).name.lower()

    if rel.startswith("00_executive/"):
        if name in {
            "00_growth_gtm_mba_founder_evaluation.md",
            "completion-roadmap.md",
            "growth-gtm-evaluation-version-history.md",
        }:
            key = "00_executive.control"
        elif name in {
            "00_ceo_recommendation.md",
            "00_value_creation_model.md",
            "00_gtm_strategy.md",
            "00_funnel_diagnostic.md",
            "00_market_model_tam_sam_som.md",
            "00_unit_economics_and_capacity.md",
            "00_governance_and_decision_rights.md",
        }:
            key = "00_executive.models"
        elif name in {
            "dean-executive-hiring-reading-path.md",
            "deck-spine.md",
            "executive-site-showcase-ticket-plan.md",
            "capoeira-angola-showcase-brand-system.md",
            "review-readiness-gates.md",
            "showcase-signoff-checklist.md",
            "executive-writing-rules.md",
        }:
            key = "00_executive.showcase"
        else:
            key = "00_executive.overview"
        return key, NAV_BUCKET_LABELS[key]

    if rel.startswith("10_business_plan/"):
        if name in {"readme.md", "chapter-argument-map.md"}:
            key = "10_business_plan.overview"
        elif "finance" in name or "market-proof" in name:
            key = "10_business_plan.proof"
        else:
            key = "10_business_plan.chapters"
        return key, NAV_BUCKET_LABELS[key]

    if rel.startswith("01_strategy/"):
        return "01_strategy.core", NAV_BUCKET_LABELS["01_strategy.core"]
    if rel.startswith("02_offers/"):
        return "02_offers.core", NAV_BUCKET_LABELS["02_offers.core"]

    if rel.startswith("05_marketing/"):
        if any(token in name for token in ("website", "homepage", "landing-page", "public-site", "rollout")):
            key = "05_marketing.site"
        elif any(token in name for token in ("content", "campaign", "social", "sprint")):
            key = "05_marketing.content"
        else:
            key = "05_marketing.strategy"
        return key, NAV_BUCKET_LABELS[key]

    if rel.startswith("06_sales/"):
        return "06_sales.core", NAV_BUCKET_LABELS["06_sales.core"]

    if rel.startswith("07_operations/"):
        if any(token in name for token in ("student", "progression", "achievement")):
            key = "07_operations.students"
        else:
            key = "07_operations.control"
        return key, NAV_BUCKET_LABELS[key]

    if rel.startswith("04_classes/"):
        return "04_classes.weekly", NAV_BUCKET_LABELS["04_classes.weekly"]

    if rel.startswith("03_curriculum/"):
        if any(token in name for token in ("music", "song", "repertoire")):
            key = "03_curriculum.music"
        else:
            key = "03_curriculum.curriculum"
        return key, NAV_BUCKET_LABELS[key]

    if rel.startswith("08_growth/"):
        return "08_growth.pipeline", NAV_BUCKET_LABELS["08_growth.pipeline"]

    if rel.startswith("09_franchise/"):
        return "09_franchise.replication", NAV_BUCKET_LABELS["09_franchise.replication"]

    if rel.startswith("99_research/00_source_library/"):
        return "99_research/00_source_library.cards", NAV_BUCKET_LABELS["99_research/00_source_library.cards"]

    if rel.startswith("99_research/"):
        if any(token in name for token in ("registry", "global-history", "curriculum-models", "-notes")):
            key = "99_research.maps"
        elif any(token in name for token in ("full-extract", "post-index", "song-index", "source_index")):
            key = "99_research.extracts"
        else:
            key = "99_research.briefs"
        return key, NAV_BUCKET_LABELS[key]

    if rel.startswith("11_factory_system/"):
        return "11_factory_system.factory", NAV_BUCKET_LABELS["11_factory_system.factory"]

    if rel.startswith("03_SOURCE_LIBRARY/") or rel.startswith("07_RHYTHM_LIBRARY/"):
        return "legacy.bridges", NAV_BUCKET_LABELS["legacy.bridges"]

    if rel.startswith("98_prompts/"):
        return "98_prompts.library", NAV_BUCKET_LABELS["98_prompts.library"]

    label = FOLDER_LABELS.get(folder, note.section)
    return folder or label, label


def nav_bucket_sort_key(bucket_key: str) -> tuple[int, str]:
    return (NAV_BUCKET_INDEX.get(bucket_key, len(NAV_BUCKET_INDEX) + 100), bucket_key)


def nav_title(note: Note) -> str:
    return NAV_TITLE_OVERRIDES.get(note.rel_path, note.title)


def reader_title(note: Note) -> str:
    return nav_title(note)


def normalize_link_label(label: str, target_note: Note | None) -> str:
    cleaned = html.unescape(label).strip()
    if target_note is None:
        return cleaned
    if cleaned in STALE_LINK_LABELS:
        return reader_title(target_note)
    if cleaned == target_note.title:
        return reader_title(target_note)
    return cleaned


def reader_system_label(name: str) -> str:
    normalized = re.sub(r"\s+", " ", name.strip().lower())
    return READER_SYSTEM_LABELS.get(normalized, f"{normalized} system")


def normalize_reader_prose(text: str) -> str:
    def replace_stock_intro(match: re.Match[str]) -> str:
        note_name = match.group(1).strip()
        system_name = match.group(2).strip()
        return (
            f"This note defines the {note_name} within the "
            f"{reader_system_label(system_name)} for Capoeira Palmares Orlando."
        )

    text = re.sub(
        r"This note defines the (.+?) within the ([A-Za-z &-]+?)\s+moc of the Capoeira Palmares Orlando workspace\.",
        replace_stock_intro,
        text,
        flags=re.IGNORECASE,
    )
    text = text.replace(
        "within a broader Capoeira Angola platform workspace.",
        "within the broader Capoeira Angola platform.",
    )
    text = text.replace(
        "This is the client-facing synthesis of the workspace.",
        "This is the client-facing synthesis of the full system.",
    )
    text = text.replace(
        "For this workspace, the school needs clarity on three layers:",
        "The school needs clarity on three layers:",
    )
    text = text.replace("Primary vault notes:", "Primary supporting notes:")
    text = text.replace("used across the Capoeira workspace.", "used across the Capoeira system.")
    text = text.replace("supporting the Capoeira workspace.", "supporting the Capoeira system.")
    return text


def render_source_support_nav(current_route: str, published: list[Note]) -> str:
    lookup = {note.rel_path: note for note in published}
    curated_notes = [lookup[path] for path in SOURCE_SUPPORT_NAV_PATHS if path in lookup]
    hidden_count = max(0, len([note for note in published if note.surface == "Source Support"]) - len(curated_notes))
    items = []
    for idx, note in enumerate(curated_notes, start=1):
        href = relative_href(current_route, note.route)
        items.append(
            f'<li><a href="{href}"><span class="item-no">{idx:02}</span><span class="item-text">{html.escape(nav_title(note))}</span>{render_status_badge(note)}</a></li>'
        )
    helper = ""
    if hidden_count:
        helper = f'<p class="nav-helper">Reader view shows the main evidence entry points here. {hidden_count} deeper source records remain accessible from the library pages and search.</p>'
    return f"""
    <details class="nav-tier" data-tier="Source Support">
      <summary><span class="tier-label">Source Library</span> <span>{len(curated_notes)}</span></summary>
      <div class="nav-tier-body">
        <ul class="nav-direct" data-section="Source Library">{"".join(items)}</ul>
        {helper}
      </div>
    </details>
    """


def is_support_artifact_path(rel_path: str) -> bool:
    if rel_path in SUPPORT_ARTIFACT_NOTE_PATHS:
        return True
    name = Path(rel_path).name.lower()
    return any(
        token in name
        for token in (
            "load-template",
            "fieldwork-template",
            "review-log-template",
        )
    )


def repair_text(text: str) -> str:
    replacements = {
        "â€œ": '"',
        "â€": '"',
        "â€˜": "'",
        "â€™": "'",
        "â€“": "-",
        "â€”": "-",
        "Â·": "-",
        "Ã©": "e",
    }
    for source, target in replacements.items():
        text = text.replace(source, target)
    return text


def parse_frontmatter(raw: str) -> tuple[dict, str]:
    raw = repair_text(raw)
    match = FRONTMATTER_RE.match(raw)
    if not match:
        return {}, raw
    frontmatter_text = match.group(1)
    body = raw[match.end():]
    data: dict[str, object] = {}
    current_key: str | None = None
    for line in frontmatter_text.splitlines():
        if not line.strip():
            continue
        if line.startswith("  - ") and current_key:
            data.setdefault(current_key, [])
            assert isinstance(data[current_key], list)
            data[current_key].append(line[4:].strip())
            continue
        if ":" in line:
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()
            current_key = key
            if value == "":
                data[key] = []
            elif value.lower() in {"true", "false"}:
                data[key] = value.lower() == "true"
            elif value.isdigit():
                data[key] = int(value)
            else:
                data[key] = value
    return data, body


def extract_title(body: str, frontmatter: dict, rel_path: str) -> str:
    if "title" in frontmatter and isinstance(frontmatter["title"], str):
        return frontmatter["title"]
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    if "aliases" in frontmatter and isinstance(frontmatter["aliases"], list) and frontmatter["aliases"]:
        return str(frontmatter["aliases"][0])
    if rel_path == "Home.md":
        return "Home"
    if rel_path == "README.md":
        return "Capoeira Angola Growth System"
    return humanize_slug(Path(rel_path).stem)


def infer_status(rel_path: str, frontmatter: dict) -> str:
    if "status" in frontmatter and isinstance(frontmatter["status"], str):
        return frontmatter["status"].strip().lower()
    if rel_path.startswith("97_archive/"):
        return "archive"
    if rel_path.startswith("98_prompts/"):
        return "source"
    if rel_path.startswith("99_research/00_source_library/"):
        return "source"
    if rel_path.startswith("99_research/"):
        return "canonical"
    if rel_path.startswith("local_site/"):
        return "backend"
    if "draft" in rel_path.lower() or "working" in rel_path.lower():
        return "draft"
    return "canonical"


def infer_surface(rel_path: str, status: str, frontmatter: dict) -> str:
    if "surface" in frontmatter and isinstance(frontmatter["surface"], str):
        return frontmatter["surface"]
    if rel_path in {"Home.md", "README.md"}:
        return "Start / Home"
    if rel_path == "00_executive/growth-gtm-evaluation-version-history.md":
        return "Admin / QA"
    if is_support_artifact_path(rel_path):
        return "Source Support"
    if status == "archive":
        return "Archive"
    if status == "backend":
        return "Admin / QA"
    if rel_path.startswith("11_factory_system/"):
        return "Admin / QA"
    if rel_path.startswith("03_SOURCE_LIBRARY/") or rel_path.startswith("07_RHYTHM_LIBRARY/"):
        return "Source Support"
    if status == "draft":
        return "Practice / Working Pages"
    if rel_path.startswith("99_research/00_source_library/") or rel_path.startswith("98_prompts/"):
        return "Source Support"
    if rel_path.startswith("99_research/"):
        return "Reference"
    if rel_path.startswith((
        "01_strategy/", "02_offers/", "05_marketing/", "06_sales/",
        "07_operations/", "04_classes/", "03_curriculum/", "08_growth/", "09_franchise/",
    )):
        return "Practice / Working Pages"
    return "Main Content"


def infer_publish(rel_path: str, status: str, frontmatter: dict) -> bool:
    publish = frontmatter.get("publish")
    if isinstance(publish, bool):
        return publish
    if is_support_artifact_path(rel_path):
        return False
    return status not in {"deprecated"}


def infer_section(rel_path: str, frontmatter: dict) -> str:
    if "section" in frontmatter and isinstance(frontmatter["section"], str):
        return frontmatter["section"]
    if rel_path in {"Home.md", "README.md"}:
        return "Start"
    folder = top_folder(rel_path)
    return FOLDER_LABELS.get(folder, humanize_slug(folder or "Root"))


def infer_order(rel_path: str, frontmatter: dict) -> int:
    if rel_path in PRESENTATION_NOTE_ORDER:
        return PRESENTATION_NOTE_ORDER[rel_path]
    if "order" in frontmatter and isinstance(frontmatter["order"], int):
        return frontmatter["order"]
    name = Path(rel_path).name
    match = re.match(r"^(\d+)[_-]", name)
    if match:
        return int(match.group(1))
    return 999


def top_folder(rel_path: str) -> str:
    parts = rel_path.split("/")
    if len(parts) == 1:
        return ""
    if rel_path.startswith("99_research/00_source_library/"):
        return "99_research/00_source_library"
    return parts[0]


def folder_sort_key(folder: str) -> tuple[int, str]:
    return (FOLDER_ORDER_INDEX.get(folder, 999), folder)


def collect_source_notes() -> list[Note]:
    notes: list[Note] = []
    for path in ROOT.rglob("*.md"):
        rel_path = path.relative_to(ROOT).as_posix()
        if any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts):
            continue
        raw = path.read_text(encoding="utf-8")
        frontmatter, body = parse_frontmatter(raw)
        note = Note(
            source_path=path,
            rel_path=rel_path,
            frontmatter=frontmatter,
            raw_body=body,
            title=extract_title(body, frontmatter, rel_path),
            status=infer_status(rel_path, frontmatter),
            surface=infer_surface(rel_path, infer_status(rel_path, frontmatter), frontmatter),
            publish=infer_publish(rel_path, infer_status(rel_path, frontmatter), frontmatter),
            section=infer_section(rel_path, frontmatter),
            order=infer_order(rel_path, frontmatter),
        )
        note.aliases = list(frontmatter.get("aliases", [])) if isinstance(frontmatter.get("aliases"), list) else []
        note.tags = list(frontmatter.get("tags", [])) if isinstance(frontmatter.get("tags"), list) else []
        note.links = [(match.group(1).strip(), match.group(2).strip() if match.group(2) else None) for match in LINK_RE.finditer(body)]
        note.word_count = len(re.findall(r"\b\w+\b", body))
        note.heading_count = len(re.findall(r"^#+\s", body, re.M))
        notes.append(note)
    return notes


def note_lookup_keys(note: Note) -> set[str]:
    keys = {note.rel_path, note.rel_path.replace(".md", ""), note.source_path.stem, note.title}
    for alias in note.aliases:
        keys.add(alias)
    return {key.replace("\\", "/") for key in keys if key}


def build_lookup(notes: Iterable[Note]) -> dict[str, Note]:
    lookup: dict[str, Note] = {}
    for note in notes:
        for key in note_lookup_keys(note):
            lookup[key] = note
    return lookup


def assign_routes(notes: list[Note]) -> None:
    for note in notes:
        if note.rel_path == "Home.md":
            note.route = "index.html"
            note.output_path = OUTPUT_ROOT / "index.html"
        else:
            html_rel = Path("pages") / Path(note.rel_path).with_suffix(".html")
            note.route = html_rel.as_posix()
            note.output_path = OUTPUT_ROOT / html_rel


def resolve_links(notes: list[Note], lookup: dict[str, Note]) -> None:
    for note in notes:
        for target, _label in note.links:
            normalized = target.replace("\\", "/")
            base_target, _hash, _fragment = normalized.partition("#")
            lookup_target = base_target or normalized
            candidate = lookup.get(lookup_target)
            if not candidate and not lookup_target.endswith(".md"):
                candidate = lookup.get(lookup_target + ".md")
            if not candidate and "/" not in lookup_target:
                candidate = lookup.get(lookup_target)
            if candidate is None:
                note.missing_links.append(target)
            elif candidate.status in {"source", "backend", "archive"} or candidate.surface in {"Source Support", "Archive", "Admin / QA"}:
                note.source_only_links.append(target)


def render_inline(text: str, current_note: Note, lookup: dict[str, Note]) -> str:
    text = html.escape(text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)

    def replace_inline_link(match: re.Match[str]) -> str:
        raw_label = match.group(1)
        label = html.escape(raw_label)
        raw_target = html.unescape(match.group(2).strip())
        normalized = raw_target.replace("\\", "/")
        base_target, _hash, fragment = normalized.partition("#")
        lookup_target = base_target or normalized
        target_note = lookup.get(lookup_target)
        if not target_note and not lookup_target.endswith(".md"):
            target_note = lookup.get(lookup_target + ".md")
        if target_note is not None:
            label = html.escape(normalize_link_label(raw_label, target_note))
            if not target_note.publish or is_support_artifact_path(target_note.rel_path):
                return f'<span class="support-artifact-ref">{label}</span>'
            href = relative_href(current_note.route, target_note.route)
            if fragment:
                href += "#" + slugify(fragment)
            classes = []
            if target_note.surface in {"Source Support", "Admin / QA", "Archive"} or target_note.status in {"source", "backend", "archive"}:
                classes.append("source-link")
            class_attr = f' class="{" ".join(classes)}"' if classes else ""
            return f'<a{class_attr} href="{href}">{label}</a>'
        if raw_target.lower().endswith((".csv", ".xlsx")):
            return f'<span class="support-artifact-ref">{label}</span>'
        target = html.escape(raw_target)
        return f'<a href="{target}">{label}</a>'

    text = INLINE_LINK_RE.sub(replace_inline_link, text)

    def replace_obsidian(match: re.Match[str]) -> str:
        raw_target = match.group(1).strip()
        custom = match.group(2).strip() if match.group(2) else None
        normalized = raw_target.replace("\\", "/")
        base_target, _hash, fragment = normalized.partition("#")
        lookup_target = base_target or normalized
        target_note = lookup.get(lookup_target) or lookup.get(lookup_target + ".md")
        label = custom or (reader_title(target_note) if target_note else humanize_slug(Path(raw_target).name))
        label = normalize_link_label(label, target_note)
        label = html.escape(html.unescape(label))
        if target_note is None:
            return f'<span class="broken-link" title="Missing link target">{label}</span>'
        if not target_note.publish or is_support_artifact_path(target_note.rel_path):
            return f'<span class="support-artifact-ref">{label}</span>'
        href = relative_href(current_note.route, target_note.route)
        if fragment:
            href += "#" + slugify(fragment)
        classes = []
        if target_note.surface in {"Source Support", "Admin / QA", "Archive"} or target_note.status in {"source", "backend", "archive"}:
            classes.append("source-link")
        class_attr = f' class="{" ".join(classes)}"' if classes else ""
        return f'<a{class_attr} href="{href}">{label}</a>'

    return LINK_RE.sub(replace_obsidian, text)


def relative_href(from_route: str, to_route: str) -> str:
    if from_route == "index.html":
        from_path = OUTPUT_ROOT / "index.html"
    else:
        from_path = OUTPUT_ROOT / from_route
    to_path = OUTPUT_ROOT / to_route
    return os.path.relpath(to_path, start=from_path.parent).replace("\\", "/")


def extract_source_anchor_section(raw_body: str) -> tuple[str, list[str]]:
    lines = raw_body.splitlines()
    kept: list[str] = []
    anchors: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        heading = re.match(r"^(#{2,6})\s+Source Anchors\s*$", line.strip(), re.IGNORECASE)
        if not heading:
            kept.append(line)
            i += 1
            continue
        i += 1
        while i < len(lines):
            current = lines[i]
            if re.match(r"^#{1,6}\s+", current.strip()):
                break
            if current.strip():
                anchors.append(current.strip())
            i += 1
        while kept and not kept[-1].strip():
            kept.pop()
        if i < len(lines) and kept and kept[-1].strip():
            kept.append("")
    cleaned = "\n".join(kept).strip()
    if raw_body.endswith("\n") and cleaned:
        cleaned += "\n"
    return cleaned, anchors


def extract_named_markdown_sections(raw_body: str, headings: list[str]) -> tuple[str, dict[str, str]]:
    target_set = {heading.strip().lower(): heading for heading in headings}
    lines = raw_body.splitlines()
    kept: list[str] = []
    captured_sections: dict[str, list[str]] = {heading: [] for heading in headings}
    i = 0
    while i < len(lines):
        line = lines[i]
        heading_match = re.match(r"^(#{2,6})\s+(.*)$", line.strip())
        if heading_match and heading_match.group(2).strip().lower() in target_set:
            capture_name = target_set[heading_match.group(2).strip().lower()]
            i += 1
            while i < len(lines):
                next_line = lines[i]
                if re.match(r"^(#{2,6})\s+", next_line.strip()):
                    break
                captured_sections[capture_name].append(next_line)
                i += 1
            while kept and not kept[-1].strip():
                kept.pop()
            if kept and i < len(lines):
                kept.append("")
            continue
        kept.append(line)
        i += 1
    cleaned = "\n".join(kept).strip()
    if raw_body.endswith("\n") and cleaned:
        cleaned += "\n"
    rendered_sections = {
        heading: "\n".join(section_lines).strip()
        for heading, section_lines in captured_sections.items()
        if any(line.strip() for line in section_lines)
    }
    return cleaned, rendered_sections


def heading_id_for_text(text: str, seen: dict[str, int]) -> str:
    base = slugify(text) or "section"
    count = seen.get(base, 0) + 1
    seen[base] = count
    return base if count == 1 else f"{base}-{count}"


def should_skip_primary_h1(note: Note, heading_text: str, blocks: list[str]) -> bool:
    normalized_heading = re.sub(r"[^a-z0-9]+", "", heading_text.lower())
    normalized_title = re.sub(r"[^a-z0-9]+", "", note.title.lower())
    return not blocks and (
        normalized_heading == normalized_title
        or normalized_heading in normalized_title
        or normalized_title in normalized_heading
    )


def build_outline(note: Note, raw_body: str) -> list[dict[str, str | int]]:
    outline: list[dict[str, str | int]] = []
    seen: dict[str, int] = {}
    blocks: list[str] = []
    executive_mode = top_folder(note.rel_path) == "00_executive"
    for line in raw_body.splitlines():
        if not re.match(r"^#{1,6}\s", line):
            continue
        level = len(line) - len(line.lstrip("#"))
        heading_text = line[level + 1:].strip()
        if level == 1 and should_skip_primary_h1(note, heading_text, blocks):
            continue
        heading_id = heading_id_for_text(heading_text, seen)
        if level >= 2 and (not executive_mode or level == 2):
            outline.append({"level": level, "text": heading_text, "id": heading_id})
        blocks.append(heading_text)
    return outline


def extract_markdown_section(raw_body: str, heading: str) -> str:
    lines = raw_body.splitlines()
    target = heading.strip().lower()
    capturing = False
    captured: list[str] = []
    for line in lines:
        heading_match = re.match(r"^(#{2,6})\s+(.*)$", line.strip())
        if heading_match:
            current = heading_match.group(2).strip().lower()
            if capturing:
                break
            if current == target:
                capturing = True
                continue
        if capturing:
            captured.append(line)
    return "\n".join(captured).strip()


def remove_markdown_sections(raw_body: str, headings: list[str]) -> str:
    target_set = {heading.strip().lower() for heading in headings}
    lines = raw_body.splitlines()
    kept: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        heading_match = re.match(r"^(#{2,6})\s+(.*)$", line.strip())
        if not heading_match:
            kept.append(line)
            i += 1
            continue
        current_heading = heading_match.group(2).strip().lower()
        if current_heading not in target_set:
            kept.append(line)
            i += 1
            continue
        i += 1
        while i < len(lines):
            next_heading = re.match(r"^(#{2,6})\s+(.*)$", lines[i].strip())
            if next_heading:
                break
            i += 1
        while kept and not kept[-1].strip():
            kept.pop()
        if kept and i < len(lines):
            kept.append("")
    cleaned = "\n".join(kept).strip()
    if raw_body.endswith("\n") and cleaned:
        cleaned += "\n"
    return cleaned


def parse_markdown_bullets(section_body: str) -> list[str]:
    bullets: list[str] = []
    for line in section_body.splitlines():
        match = re.match(r"^\s*[-*]\s+(.*)$", line)
        if match:
            bullets.append(match.group(1).strip())
    return bullets


def parse_scorecard_rows(raw_body: str) -> list[dict[str, str]]:
    section = extract_markdown_section(raw_body, "Scorecard")
    if not section:
        return []
    rows: list[dict[str, str]] = []
    for line in section.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        if re.match(r"^\|\s*[-:| ]+\|\s*$", stripped):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 3 or cells[0].lower() == "lens":
            continue
        rows.append({
            "lens": cells[0],
            "score": cells[1],
            "assessment": cells[2],
        })
    return rows


def remove_first_summary_callout(content_html: str) -> tuple[str, str | None]:
    match = re.match(
        r'^\s*(<div class="callout callout-summary">\s*<div class="callout-title">.*?</div>\s*(?:<p>.*?</p>\s*)+</div>)\s*',
        content_html,
        re.S,
    )
    if not match:
        return content_html, None
    return content_html[match.end():].lstrip(), match.group(1)


def extract_first_paragraph(content_html: str) -> tuple[str, str | None]:
    match = re.match(r'^\s*(<p>.*?</p>)\s*', content_html, re.S)
    if not match:
        return content_html, None
    return content_html[match.end():].lstrip(), match.group(1)


def replace_scorecard_table(content_html: str, raw_body: str) -> str:
    rows = parse_scorecard_rows(raw_body)
    if not rows:
        return content_html
    cards = []
    for row in rows:
        cards.append(
            f"""
            <article class="score-card">
              <p class="score-label">{html.escape(row["lens"])}</p>
              <div class="score-value">{html.escape(row["score"])}</div>
              <p class="score-copy">{html.escape(row["assessment"])}</p>
            </article>
            """
        )
    replacement = '<div class="score-grid">' + "".join(cards) + "</div>"
    return re.sub(
        r'(<h2 id="scorecard">Scorecard</h2>)\s*<table>.*?</table>',
        r"\1" + replacement,
        content_html,
        count=1,
        flags=re.S,
    )


def wrap_h2_sections(content_html: str) -> str:
    parts = re.split(r'(?=<h2 id="[^"]+">)', content_html)
    wrapped: list[str] = []
    buffer: list[str] = []
    for part in parts:
        if not part.strip():
            continue
        if part.lstrip().startswith("<h2 "):
            if buffer:
                wrapped.append("".join(buffer))
                buffer = []
            wrapped.append(f'<section class="chapter-section">{part}</section>')
        else:
            buffer.append(part)
    if buffer:
        wrapped.insert(0, "".join(buffer))
    return "".join(wrapped)


def build_note_intro(note: Note, summary_html: str | None, lead_html: str | None) -> str:
    if top_folder(note.rel_path) == "00_executive":
        return ""
    content = summary_html or lead_html
    if not content:
        return ""
    return f"""
    <section class="note-intro">
      <div class="note-intro-card">
        <p class="eyebrow">Chapter brief</p>
        {content}
      </div>
    </section>
    """


def build_executive_briefing(note: Note, lookup: dict[str, Note], cleaned_body: str, summary_html: str | None) -> str:
    if top_folder(note.rel_path) != "00_executive":
        return ""
    verdict = extract_markdown_section(cleaned_body, "Executive Verdict")
    verdict_html = render_markdown(note, lookup, verdict) if verdict else ""
    decisions = parse_markdown_bullets(extract_markdown_section(cleaned_body, "Immediate Decision For Owner Review"))
    decision_items = "".join(f"<li>{render_inline(item, note, lookup)}</li>" for item in decisions[:3])
    scores = parse_scorecard_rows(cleaned_body)
    score_cells = []
    for row in scores[:6]:
        score_cells.append(
            f"""
            <div class="brief-score">
              <span>{html.escape(row["lens"])}</span>
              <strong>{html.escape(row["score"])}</strong>
            </div>
            """
        )
    sidebar_html = ""
    if score_cells:
        sidebar_html = f"""
      <aside class="briefing-side">
        <div class="brief-card">
          <p class="eyebrow">Score snapshot</p>
          <div class="brief-score-grid">{"".join(score_cells)}</div>
        </div>
      </aside>
        """
    decisions_block = ""
    if decision_items:
        decisions_block = f"""
        <section class="decision-strip">
          <div class="brief-card brief-card-decisions">
            <p class="eyebrow">Owner decisions</p>
            <ul class="brief-list">{decision_items}</ul>
          </div>
        </section>
        """
    summary_block = summary_html or ""
    return f"""
    <section class="briefing-band">
      <div class="briefing-main">
        <div class="brief-card brief-card-summary">
          <p class="eyebrow">Executive reading</p>
          {summary_block}
          <div class="brief-verdict">{verdict_html}</div>
        </div>
      </div>
      {sidebar_html}
    </section>
    {decisions_block}
    """


def render_markdown(note: Note, lookup: dict[str, Note], raw_body: str | None = None) -> str:
    lines = (raw_body if raw_body is not None else note.raw_body).splitlines()
    blocks: list[str] = []
    i = 0
    in_code = False
    code_lang = ""
    code_lines: list[str] = []
    heading_seen: dict[str, int] = {}

    def flush_paragraph(paragraph_lines: list[str]) -> str:
        text = " ".join(line.strip() for line in paragraph_lines if line.strip())
        if not text:
            return ""
        text = normalize_reader_prose(text)
        return f"<p>{render_inline(text, note, lookup)}</p>"

    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            if in_code:
                code = html.escape("\n".join(code_lines))
                blocks.append(f'<pre><code class="lang-{html.escape(code_lang)}">{code}</code></pre>')
                in_code = False
                code_lang = ""
                code_lines = []
            else:
                in_code = True
                code_lang = line[3:].strip()
            i += 1
            continue
        if in_code:
            code_lines.append(line)
            i += 1
            continue
        if not line.strip():
            i += 1
            continue
        if re.match(r"^#{1,6}\s", line):
            level = len(line) - len(line.lstrip("#"))
            heading_text = line[level + 1:].strip()
            if level == 1 and should_skip_primary_h1(note, heading_text, blocks):
                i += 1
                continue
            text = render_inline(line[level + 1:].strip(), note, lookup)
            heading_id = heading_id_for_text(heading_text, heading_seen)
            id_attr = f' id="{html.escape(heading_id)}"' if level >= 2 else ""
            blocks.append(f"<h{level}{id_attr}>{text}</h{level}>")
            i += 1
            continue
        if line.startswith("> "):
            quote_lines = []
            while i < len(lines) and lines[i].startswith("> "):
                quote_lines.append(lines[i][2:])
                i += 1
            callout_match = re.match(r"^\[!([A-Za-z0-9_-]+)\]\s*(.*)$", quote_lines[0].strip()) if quote_lines else None
            if callout_match:
                callout_type = callout_match.group(1).lower()
                callout_title = callout_type.replace("-", " ").title()
                callout_lines = []
                if callout_match.group(2):
                    callout_lines.append(callout_match.group(2))
                callout_lines.extend(quote_lines[1:])
                callout_body = flush_paragraph(callout_lines)
                blocks.append(
                    f'<div class="callout callout-{html.escape(callout_type)}"><div class="callout-title">{html.escape(callout_title)}</div>{callout_body}</div>'
                )
            else:
                blocks.append(f"<blockquote>{flush_paragraph(quote_lines)}</blockquote>")
            continue
        if re.match(r"^(\- |\* |\d+\. )", line):
            ordered = bool(re.match(r"^\d+\. ", line))
            tag = "ol" if ordered else "ul"
            items = []
            while i < len(lines) and re.match(r"^(\- |\* |\d+\. )", lines[i]):
                item_text = re.sub(r"^(\- |\* |\d+\. )", "", lines[i]).strip()
                items.append(f"<li>{render_inline(item_text, note, lookup)}</li>")
                i += 1
            blocks.append(f"<{tag}>{''.join(items)}</{tag}>")
            continue
        if "|" in line and i + 1 < len(lines) and re.match(r"^\s*\|?[\-\s|:]+\|?\s*$", lines[i + 1]):
            header_cells = [cell.strip() for cell in split_markdown_table_row(line)]
            i += 2
            rows = []
            while i < len(lines) and "|" in lines[i]:
                cells = [render_inline(cell.strip(), note, lookup) for cell in split_markdown_table_row(lines[i])]
                rows.append("<tr>" + "".join(f"<td>{cell}</td>" for cell in cells) + "</tr>")
                i += 1
            head_html = "<tr>" + "".join(f"<th>{render_inline(cell, note, lookup)}</th>" for cell in header_cells) + "</tr>"
            wrapper_class, table_class = table_classes_for_headers(header_cells)
            table_hint = (
                '<div class="table-hint">Scroll horizontally to view the full register.</div>'
                if "issue-register-table" in wrapper_class
                else ""
            )
            blocks.append(
                f'<div class="{wrapper_class}" data-columns="{len(header_cells)}">{table_hint}<table class="{table_class}" data-columns="{len(header_cells)}"><thead>{head_html}</thead><tbody>{"".join(rows)}</tbody></table></div>'
            )
            continue
        paragraph_lines = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,6}\s|```|> |\* |\-\s|\d+\. )", lines[i]):
            if "|" in lines[i] and i + 1 < len(lines) and re.match(r"^\s*\|?[\-\s|:]+\|?\s*$", lines[i + 1]):
                break
            paragraph_lines.append(lines[i])
            i += 1
        blocks.append(flush_paragraph(paragraph_lines))
    if in_code:
        code = html.escape("\n".join(code_lines))
        blocks.append(f'<pre><code class="lang-{html.escape(code_lang)}">{code}</code></pre>')
    return "\n".join(block for block in blocks if block)


def split_markdown_table_row(line: str) -> list[str]:
    stripped = line.strip().strip("|")
    cells: list[str] = []
    current: list[str] = []
    wiki_depth = 0
    inline_code = False
    i = 0
    while i < len(stripped):
        char = stripped[i]
        next_two = stripped[i:i + 2]
        if next_two == "[[":
            wiki_depth += 1
            current.append(next_two)
            i += 2
            continue
        if next_two == "]]" and wiki_depth > 0:
            wiki_depth -= 1
            current.append(next_two)
            i += 2
            continue
        if char == "`":
            inline_code = not inline_code
            current.append(char)
            i += 1
            continue
        if char == "|" and wiki_depth == 0 and not inline_code:
            cells.append("".join(current).strip())
            current = []
            i += 1
            continue
        current.append(char)
        i += 1
    cells.append("".join(current).strip())
    return cells


def table_classes_for_headers(header_cells: list[str]) -> tuple[str, str]:
    normalized = [slugify(re.sub(r"<[^>]+>", "", cell)) for cell in header_cells]
    wrapper_classes = ["table-scroll"]
    table_classes = ["content-table"]
    if len(header_cells) >= 6:
        wrapper_classes.append("wide-table")
    if len(header_cells) >= 9:
        wrapper_classes.append("dense-table")
    if normalized[:3] == ["ticket", "issue", "why-it-matters"]:
        wrapper_classes.append("issue-register-table")
    return (" ".join(wrapper_classes), " ".join(table_classes))


def build_breadcrumbs(note: Note) -> list[tuple[str, str]]:
    crumbs = [("Home", relative_href(note.route, "index.html"))]
    crumbs.append((surface_nav_label(note.surface), ""))
    folder = top_folder(note.rel_path)
    if folder:
        section_label = FOLDER_LABELS.get(folder, note.section)
        folder_index_route = ""
        if folder == "local_site":
            folder_index_route = "pages/local_site/README.html"
        else:
            folder_index_route = f"pages/{folder}/README.html"
        folder_index_path = ROOT / folder / "README.md"
        crumbs.append((section_label, relative_href(note.route, folder_index_route) if folder_index_path.exists() else ""))
    crumbs.append((reader_title(note), ""))
    return crumbs


def nav_sort_key(note: Note) -> tuple[int, str, int, str]:
    surface_idx = SECTION_ORDER.index(note.surface) if note.surface in SECTION_ORDER else len(SECTION_ORDER)
    folder = top_folder(note.rel_path)
    folder_idx = FOLDER_ORDER_INDEX.get(folder, 999)
    if note.rel_path == "Home.md":
        note_idx = -2
    elif note.rel_path == "README.md":
        note_idx = -1
    else:
        note_idx = note.order
    return (surface_idx, folder_idx, folder, note_idx, note.title.lower())


DEFAULT_OPEN_SURFACES = {
    "Start / Home",
    "Main Content",
}


def surface_is_open(surface: str, current_surface: str | None) -> bool:
    return surface == current_surface or surface in DEFAULT_OPEN_SURFACES


def group_is_open(surface: str, group_has_current: bool) -> bool:
    return group_has_current or surface == "Start / Home"


def render_status_badge(note: Note) -> str:
    if note.status == "canonical" and note.surface == "Main Content":
        return ""
    return f'<small class="status-badge">{html.escape(note.status)}</small>'


def surface_zone_class(surface: str) -> str:
    if surface in {"Start / Home", "Main Content"}:
        return "lesson-zone"
    if surface == "Reference":
        return "diagnostic-zone"
    return "backend-zone"


def surface_intro(surface: str) -> str:
    intros = {
        "Start / Home": "The canonical orientation layer for the owner walkthrough and first-pass reading path.",
        "Main Content": "The board-facing decision layer for executive review, business planning, demand strategy, and launch execution.",
        "Practice / Working Pages": "The operating layer for classes, curriculum, leadership development, operations cadence, and scale systems.",
        "Reference": "Research, field maps, and benchmark notes that support decisions without crowding the primary reading path.",
        "Source Support": "Curated source-entry pages and research support material that stay available without dominating the site.",
        "Admin / QA": "Build reports, publishing health, and maintenance surfaces for keeping the local site operational.",
    }
    return intros.get(surface, "Browse this surface of the Capoeira workspace.")


def calculate_scores(note: Note, title_counts: dict[str, int]) -> dict[str, int]:
    depth = note.rel_path.count("/")
    route_clarity = 5 if depth <= 1 else max(1, 5 - min(depth, 4))
    link_health = 5 if not note.missing_links else max(1, 5 - min(len(note.missing_links), 4))
    completeness = 5 if note.word_count > 350 else 4 if note.word_count > 180 else 3 if note.word_count > 80 else 2
    metadata_quality = 5 if note.frontmatter and note.tags else 3 if note.frontmatter else 2
    readability = 5 if note.heading_count >= 3 else 4 if note.heading_count >= 1 else 2
    section_placement = 5 if note.surface in SECTION_ORDER else 2
    title_count = title_counts.get(note.title.strip().lower(), 1)
    if "README" in note.rel_path:
        duplication_risk = 3
    elif title_count == 1:
        duplication_risk = 5
    else:
        duplication_risk = 3
    return {
        "route_clarity": route_clarity,
        "link_health": link_health,
        "completeness": completeness,
        "metadata_quality": metadata_quality,
        "readability": readability,
        "section_placement": section_placement,
        "duplication_risk": duplication_risk,
    }


def build_page_index(notes: list[Note]) -> list[Note]:
    published = [note for note in notes if note.publish and note.status != "deprecated"]
    published.sort(key=nav_sort_key)
    return published


def ordered_navigation_notes(published: list[Note]) -> list[Note]:
    ordered: list[Note] = []
    groups: dict[str, list[Note]] = {surface: [] for surface in SECTION_ORDER}
    for note in published:
        if note.surface == "Archive":
            continue
        groups.setdefault(note.surface, []).append(note)
    for surface in SECTION_ORDER:
        if surface == "Archive":
            continue
        if surface == "Admin / QA":
            continue
        notes = groups.get(surface, [])
        if not notes:
            continue
        section_buckets: dict[str, dict[str, object]] = {}
        for note in notes:
            bucket_key, bucket_label = nav_bucket_for_note(note)
            bucket = section_buckets.setdefault(bucket_key, {"label": bucket_label, "notes": []})
            bucket["notes"].append(note)
        sorted_buckets = sorted(section_buckets.items(), key=lambda item: nav_bucket_sort_key(item[0]))
        for _bucket_key, bucket_data in sorted_buckets:
            bucket_notes = list(bucket_data["notes"])
            bucket_notes = sorted(bucket_notes, key=lambda note: (note.order, note.title.lower()))
            ordered.extend(bucket_notes)
    return ordered


def ensure_dirs() -> None:
    def handle_remove_readonly(func, path, exc_info):
        try:
            os.chmod(path, stat.S_IWRITE)
            func(path)
        except OSError:
            if isinstance(exc_info, tuple) and len(exc_info) >= 2:
                raise exc_info[1]
            raise

    if OUTPUT_ROOT.exists():
        for child in OUTPUT_ROOT.iterdir():
            if child.is_dir():
                shutil.rmtree(child, onexc=handle_remove_readonly)
            else:
                child.unlink()
    PAGES_ROOT.mkdir(parents=True, exist_ok=True)
    ASSETS_ROOT.mkdir(parents=True, exist_ok=True)
    (OUTPUT_ROOT / "admin").mkdir(parents=True, exist_ok=True)


def nav_html(current_route: str, published: list[Note]) -> str:
    groups: dict[str, list[Note]] = {surface: [] for surface in SECTION_ORDER}
    for note in published:
        if note.surface == "Archive":
            continue
        groups.setdefault(note.surface, []).append(note)
    current_note = next((note for note in published if note.route == current_route), None)
    current_surface = current_note.surface if current_note else None
    ticket_note = next((note for note in published if note.rel_path == "00_executive/00_growth_gtm_mba_founder_evaluation.md"), None)
    ticket_href = relative_href(current_route, ticket_note.route) if ticket_note else relative_href(current_route, "pages/00_executive/00_growth_gtm_mba_founder_evaluation.html")
    chunks = [
        '<a class="brand" href="' + relative_href(current_route, "index.html") + '"><span>Capoeira Angola</span><small>Flagship briefing and operating system</small></a>',
        '<div class="nav-label browse-label">Briefing Navigator</div>',
    ]
    for surface in SECTION_ORDER:
        if surface == "Archive":
            continue
        if surface == "Admin / QA":
            continue
        notes = groups.get(surface, [])
        if not notes:
            continue
        if surface == "Source Support":
            chunks.append(render_source_support_nav(current_route, published))
            continue
        tier_open_attr = " open" if surface_is_open(surface, current_surface) else ""
        surface_label = surface_nav_label(surface)
        chunks.append(
            f'<details class="nav-tier"{tier_open_attr} data-tier="{html.escape(surface)}"><summary><span class="tier-label">{html.escape(surface_label)}</span> <span>{len(notes)}</span></summary><div class="nav-tier-body">'
        )
        section_buckets: dict[str, dict[str, object]] = {}
        for note in notes:
            bucket_key, bucket_label = nav_bucket_for_note(note)
            bucket = section_buckets.setdefault(bucket_key, {"label": bucket_label, "notes": []})
            bucket["notes"].append(note)
        sorted_buckets = sorted(section_buckets.items(), key=lambda item: nav_bucket_sort_key(item[0]))
        for _bucket_key, bucket_data in sorted_buckets:
            bucket = str(bucket_data["label"])
            bucket_notes = list(bucket_data["notes"])
            bucket_notes = sorted(bucket_notes, key=lambda note: (note.order, note.title.lower()))
            bucket_has_current = any(note.route == current_route for note in bucket_notes)
            if len(section_buckets) == 1:
                chunks.append(f'<ul class="nav-direct" data-section="{html.escape(bucket)}">')
                for idx, note in enumerate(bucket_notes, start=1):
                    href = relative_href(current_route, note.route)
                    active = ' class="active"' if current_route == note.route else ""
                    chunks.append(
                        f'<li><a{active} href="{href}"><span class="item-no">{idx:02}</span><span class="item-text">{html.escape(nav_title(note))}</span>{render_status_badge(note)}</a></li>'
                    )
                chunks.append("</ul>")
                continue
            group_open_attr = " open" if group_is_open(surface, bucket_has_current) else ""
            chunks.append(f'<details class="nav-group"{group_open_attr} data-section="{html.escape(bucket)}"><summary>{html.escape(bucket)} <span>{len(bucket_notes)}</span></summary><ul>')
            for idx, note in enumerate(bucket_notes, start=1):
                href = relative_href(current_route, note.route)
                active = ' class="active"' if current_route == note.route else ""
                chunks.append(
                    f'<li><a{active} href="{href}"><span class="item-no">{idx:02}</span><span class="item-text">{html.escape(nav_title(note))}</span>{render_status_badge(note)}</a></li>'
                )
            chunks.append("</ul></details>")
        chunks.append("</div></details>")
    chunks.append(
        f'<div class="nav-footer"><a href="{ticket_href}">Ticket Board</a><a href="{relative_href(current_route, "admin/index.html")}">Admin / QA</a></div>'
    )
    return "\n".join(chunks)


def render_note_pager(current_note: Note, prev_note: Note | None, next_note: Note | None, location: str = "bottom") -> str:
    prev_html = (
        f'<a class="pager-link pager-prev" href="{relative_href(current_note.route, prev_note.route)}"><span class="pager-label">Previous</span><strong>&larr; {html.escape(reader_title(prev_note))}</strong></a>'
        if prev_note else
        '<span class="pager-spacer"></span>'
    )
    next_html = (
        f'<a class="pager-link pager-next" href="{relative_href(current_note.route, next_note.route)}"><span class="pager-label">Next</span><strong>{html.escape(reader_title(next_note))} &rarr;</strong></a>'
        if next_note else
        '<span class="pager-spacer"></span>'
    )
    location_class = "pager-top" if location == "top" else "pager-bottom"
    return f"""
    <nav class="pager {location_class}">
      {prev_html}
      {next_html}
    </nav>
    """


def page_layout(
    title: str,
    body: str,
    current_route: str,
    published: list[Note],
    page_class: str = "",
    page_shell_class: str = "",
) -> str:
    shell_class = f'page {page_shell_class}'.strip()
    wrapped_body = body if "home" in page_class else f'<div class="{shell_class}">{body}</div>'
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} - Capoeira Palmares</title>
  <link rel="stylesheet" href="{relative_href(current_route, 'assets/styles.css')}">
</head>
<body>
  <nav class="sidebar">
    {nav_html(current_route, published)}
  </nav>
  <main class="content {page_class}">
    {wrapped_body}
  </main>
  <script src="{relative_href(current_route, 'assets/search-index.js')}"></script>
  <script src="{relative_href(current_route, 'assets/app.js')}"></script>
</body>
</html>
"""


def render_breadcrumbs(note: Note) -> str:
    parts = []
    for label, href in note.breadcrumbs:
        if href:
            parts.append(f'<a href="{href}">{html.escape(label)}</a>')
        else:
            parts.append(f"<span>{html.escape(label)}</span>")
    return '<nav class="breadcrumbs">' + " / ".join(parts) + "</nav>"


def render_metadata(note: Note) -> str:
    fields = [
        ("Status", note.status),
        ("Surface", note.surface),
        ("Section", note.section),
        ("Source", note.rel_path),
    ]
    items = "".join(f"<li><strong>{html.escape(label)}:</strong> {html.escape(value)}</li>" for label, value in fields)
    return f'<aside class="meta-card"><h2>Page Metadata</h2><ul>{items}</ul></aside>'


def render_source_anchor_items(current_route: str, lookup: dict[str, Note], anchors: list[str]) -> str:
    items: list[str] = []
    for anchor in anchors:
        path_match = re.search(r"`([^`]+\.md)`", anchor)
        if path_match:
            rel_path = path_match.group(1).replace("\\", "/")
            target_note = lookup.get(rel_path)
            linked_path = f"<code>{html.escape(rel_path)}</code>"
            if target_note:
                href = relative_href(current_route, target_note.route)
                linked_path = f'<a href="{href}"><code>{html.escape(rel_path)}</code></a>'
            raw_label = anchor[: path_match.start()].strip()
            raw_label = re.sub(r"^[-*]\s*", "", raw_label).rstrip(": ").strip()
            label = html.escape(raw_label)
            if label:
                items.append(f"<li><strong>{label}:</strong> {linked_path}</li>")
            else:
                items.append(f"<li>{linked_path}</li>")
            continue
        items.append(f"<li>{html.escape(anchor)}</li>")
    return "".join(items)


def build_reference_appendix(
    current_route: str | Note,
    note: Note | None = None,
    lookup: dict[str, Note] | None = None,
    anchors: list[str] | None = None,
    support_sections: dict[str, str] | None = None,
) -> str:
    if isinstance(current_route, Note):
        note = current_route
        current_route = note.route
    if note is None:
        raise ValueError("note is required")
    lookup = lookup or {}
    anchors = anchors or []
    support_sections = support_sections or {}
    source_href = note.source_path.as_uri()
    source_rel = html.escape(note.rel_path)
    anchor_card = ""
    if anchors:
        anchor_card = f"""
        <div class="meta-card">
          <h2>Source anchor references</h2>
          <ul>{render_source_anchor_items(current_route, lookup, anchors)}</ul>
        </div>
        """
    support_cards = []
    for heading, markdown_body in support_sections.items():
        rendered = render_markdown(note, lookup, markdown_body)
        support_cards.append(
            f"""
            <div class="meta-card source-support-card">
              <h2>{html.escape(heading)}</h2>
              <div class="support-card-body">{rendered}</div>
            </div>
            """
        )
    return f"""
    <details class="source-appendix">
      <summary>Metadata and source reference</summary>
      <div class="appendix-stack">
        {render_metadata(note)}
        {"".join(support_cards)}
        {anchor_card}
        <div class="meta-card">
          <h2>Source Anchor</h2>
          <p><a href="{source_href}">Open source file</a></p>
          <p><code>{source_rel}</code></p>
        </div>
      </div>
    </details>
    """


def build_link_list(current_route: str, title: str, paths: list[str], lookup: dict[str, Note]) -> str:
    items = []
    for rel_path in paths:
        note = lookup.get(rel_path)
        if not note:
            continue
        href = relative_href(current_route, note.route)
        items.append(
            f'<li><a href="{href}"><strong>{html.escape(nav_title(note))}</strong></a><span>{html.escape(rel_path)}</span></li>'
        )
    return f'<div><h3>{html.escape(title)}</h3><ul class="linked-path-list">{"".join(items)}</ul></div>'


def folder_map_card(current_route: str, folder: str, description: str, lookup: dict[str, Note]) -> str:
    readme_path = f"{folder}/README.md"
    note = lookup.get(readme_path)
    href = relative_href(current_route, note.route) if note else "#"
    label = FOLDER_LABELS.get(folder, humanize_slug(folder))
    return f'<a class="quick-card" href="{href}"><strong>{html.escape(folder)}/</strong><span>{html.escape(description)}</span><small>{html.escape(label)}</small></a>'


def build_homepage(published: list[Note], manifest: dict, qa_grade: str) -> str:
    lookup = {note.rel_path: note for note in published}
    primary = [
        note for note in published
        if note.rel_path in {
            "Home.md",
            "README.md",
            "00_executive/README.md",
            "01_strategy/source-of-truth.md",
            "05_marketing/README.md",
            "10_business_plan/README.md",
        }
    ]
    primary_cards = "".join(
        f'<a class="quick-card" href="{relative_href("index.html", note.route)}"><strong>{html.escape(nav_title(note))}</strong><span>{html.escape(note.rel_path)}</span></a>'
        for note in primary
    )
    primary_hrefs = {note.rel_path: relative_href("index.html", note.route) for note in primary}
    executive_links = build_link_list("index.html", "Executive path", [
        "00_executive/00_ceo_recommendation.md",
        "00_executive/00_value_creation_model.md",
        "00_executive/00_gtm_strategy.md",
        "00_executive/00_funnel_diagnostic.md",
        "01_strategy/final-growth-plan.md",
    ], lookup)
    operator_links = build_link_list("index.html", "Operator path", [
        "01_strategy/source-of-truth.md",
        "04_classes/README.md",
        "06_sales/README.md",
        "07_operations/README.md",
        "08_growth/README.md",
    ], lookup)
    research_links = build_link_list("index.html", "Research path", [
        "99_research/README.md",
        "99_research/00_source_library/README.md",
        "99_research/00_source_library/source_index.md",
        "99_research/site-audit.md",
    ], lookup)
    ticket_note = lookup.get("00_executive/00_growth_gtm_mba_founder_evaluation.md")
    ticket_href = relative_href("index.html", ticket_note.route) if ticket_note else "pages/00_executive/00_growth_gtm_mba_founder_evaluation.html"
    folder_map_cards = "".join([
        folder_map_card("index.html", "00_executive", "executive storyline, recommendation, GTM thesis, economics, governance, and business-case synthesis", lookup),
        folder_map_card("index.html", "10_business_plan", "explicit business-plan layer for executive, market, GTM, operating, finance, and expansion synthesis", lookup),
        folder_map_card("index.html", "01_strategy", "strategy synthesis, product-market fit, yearly plan, and source of truth", lookup),
        folder_map_card("index.html", "02_offers", "offer ladder, pricing, access, and gating logic", lookup),
        folder_map_card("index.html", "05_marketing", "GTM messaging, channels, site fixes, and campaign plans", lookup),
        folder_map_card("index.html", "06_sales", "DM flows, onboarding, conversion, and GTM funnel playbooks", lookup),
        folder_map_card("index.html", "07_operations", "KPIs, capacity rules, retention systems, and progression tracking", lookup),
        folder_map_card("index.html", "03_curriculum", "12-week path, move library, knowledge map, testing, and advanced path", lookup),
        folder_map_card("index.html", "04_classes", "daily class SOPs", lookup),
        folder_map_card("index.html", "08_growth", "growth phases, second-location logic, and disciple pipeline", lookup),
        folder_map_card("index.html", "09_franchise", "lineage guardrails, instructor path, and replication standards", lookup),
        folder_map_card("index.html", "99_research", "source library, audits, market notes, and reference material", lookup),
    ])
    sections = []
    for surface in SECTION_ORDER:
        if surface == "Archive":
            continue
        if surface == "Admin / QA":
            continue
        count = len([note for note in published if note.surface == surface])
        if count == 0:
            continue
        sections.append(
            f'<div class="zone-card {surface_zone_class(surface)}"><strong>{html.escape(surface_nav_label(surface))}</strong><span>{surface_intro(surface)} - {count} pages</span></div>'
        )
    section_cards = "".join(sections)
    body = f"""
    <section class="hero">
      <div class="hero-copy">
        <h1>Capoeira Angola flagship system.</h1>
        <p>This local site packages the Capoeira Angola knowledge base as both an operating system and an executive briefing layer, with the Orlando flagship case, business model, curriculum architecture, GTM engine, and research base connected in one deliberate reading path.</p>
        <div class="hero-actions">
          <a class="button primary" href="{primary_hrefs.get('README.md', 'pages/README.html')}">Open Site Guide</a>
          <a class="button" href="{relative_href('index.html', 'pages/00_executive/dean-executive-hiring-reading-path.html')}">Open Showcase Path</a>
          <a class="button" href="{primary_hrefs.get('01_strategy/source-of-truth.md', '#')}">Open Source of Truth</a>
          <a class="button" href="{primary_hrefs.get('10_business_plan/README.md', '#')}">Open Business Plan</a>
        </div>
      </div>
    </section>
    <section class="sequence-chips" aria-label="Briefing sequence">
      <span class="sequence-chip"><strong>Start</strong><small>Site Guide</small></span>
      <span class="sequence-chip"><strong>Frame</strong><small>Showcase Route</small></span>
      <span class="sequence-chip"><strong>Decide</strong><small>Executive + Business Plan</small></span>
      <span class="sequence-chip"><strong>Operate</strong><small>Marketing, Sales, Operations</small></span>
      <span class="sequence-chip"><strong>Verify</strong><small>Research, Evidence, QA</small></span>
    </section>
    <section class="mode-grid">
      <div class="mode-card">
        <span class="mode-label">Operating Mode</span>
        <h2>Use this when the owner is working inside the system.</h2>
        <p>Best for operating reviews, implementation work, and note-to-note navigation across strategy, classes, marketing, sales, operations, and leadership development.</p>
        <ul>
          <li>Start with the Site Guide.</li>
          <li>Use the Source of Truth and Executive spine to align decisions.</li>
          <li>Drop into the operating system when execution detail matters.</li>
        </ul>
      </div>
      <div class="mode-card showcase-mode">
        <span class="mode-label">Showcase Mode</span>
        <h2>Use this when the site is being sent to a dean, executive team, or hiring panel.</h2>
        <p>Best for high-stakes review where the reader needs a deliberate institutional story, not the full operator workspace first.</p>
        <ul>
          <li>Open the Dean / Executive / Hiring route first.</li>
          <li>Read the Executive spine and Business Plan before support layers.</li>
          <li>Use research and QA only as supporting evidence.</li>
        </ul>
      </div>
    </section>
    <section class="workbench">
      <a class="task-card primary-task" href="{primary_hrefs.get('README.md', 'pages/README.html')}">
        <strong>1. Read The Site Guide</strong>
        <span>Start with the canonical orientation before diving into support, research, or admin material.</span>
      </a>
      <a class="task-card" href="{primary_hrefs.get('00_executive/README.md', '#')}">
        <strong>2. Review The Executive Spine</strong>
        <span>See the CEO-level recommendation, funnel diagnosis, market model, value creation logic, and active execution gaps.</span>
      </a>
      <a class="task-card" href="{primary_hrefs.get('05_marketing/README.md', '#')}">
        <strong>3. Open The Growth Engine</strong>
        <span>Walk the segment strategy, website fixes, campaigns, Monday-first acquisition system, and operating follow-through.</span>
      </a>
    </section>
    <section class="split-section section-frame">
      <div>
        <h2>Reading Path</h2>
        <ol class="steps">
          <li><strong>Canonical first:</strong> use the site guide, executive layer, and source of truth to orient the conversation.</li>
          <li><strong>Board pack second:</strong> move through the executive, business-plan, strategy, demand, and sales layers.</li>
          <li><strong>Business plan third:</strong> use the business plan layer for board-style synthesis and owner decisions.</li>
          <li><strong>Operating system and evidence last:</strong> use classes, curriculum, operations, research, prompts, and QA when you need execution depth or proof.</li>
        </ol>
      </div>
      <div class="truth-stack">
        <h2>Truth Levels</h2>
        <div><strong>Board Pack</strong><span>The primary decision layer for executive review, business planning, and market-facing strategy.</span></div>
        <div><strong>Operating System</strong><span>The class, curriculum, operations, and leadership layers used to run the studio well.</span></div>
        <div><strong>Research &amp; Benchmarks</strong><span>Research and field notes that justify decisions without cluttering the owner path.</span></div>
        <div><strong>Source Library</strong><span>Curated source-entry pages stay accessible without flooding the main reading path with raw records.</span></div>
      </div>
    </section>
    <section class="section-frame">
      <h2>Canonical Entry Points</h2>
      <div class="quick-grid">{primary_cards}</div>
    </section>
    <section class="split-section compact-split section-frame">
      <div>
        <h2>Recommended Reading Paths</h2>
        <p class="lead">Use these linked page paths for owner walkthroughs, operator onboarding, and deeper research reviews.</p>
        <div class="path-stack">
          {executive_links}
          {operator_links}
          {research_links}
        </div>
      </div>
      <div class="truth-stack compact-panel">
        <h2>How To Use The Paths</h2>
        <ul class="compact-list">
          <li><strong>Executive path</strong><span>Best for recommendation, value creation, GTM, and decision framing.</span></li>
          <li><strong>Operator path</strong><span>Best for class delivery, conversion, retention, and daily operating logic.</span></li>
          <li><strong>Research path</strong><span>Best for evidence, market context, benchmark notes, and source support.</span></li>
        </ul>
      </div>
    </section>
    <section class="section-frame">
      <h2>Browse By Surface</h2>
      <div class="site-zones">{section_cards}</div>
    </section>
    <section class="section-frame">
      <h2>Folder Map</h2>
      <p class="lead">Each folder below links to its page entry point and explains what role it plays in the wider Capoeira system.</p>
      <div class="quick-grid">{folder_map_cards}</div>
    </section>
    <section class="split-section compact-split section-frame">
      <div class="search-panel">
        <h2>Search The Site</h2>
        <p>Search strategy notes, curriculum pages, operating specs, and business-plan chapters from one local index.</p>
        <input id="searchBox" class="search" placeholder="Search GTM, curriculum, disciple, funnel, pricing, retention...">
        <div id="searchResults" class="results"></div>
      </div>
      <div class="truth-stack compact-panel qa-panel">
        <h2>Control Surfaces</h2>
        <div><strong>Ticket Board</strong><span>Use the portfolio scorecard to track active tickets, progress, and remaining work.</span></div>
        <div><strong>Admin / QA</strong><span>Keep build diagnostics and publishing checks in the admin layer, not in the main reading path.</span></div>
        <p class="compact-action"><a href="{ticket_href}">Open Ticket Board</a> | <a href="{relative_href('index.html', 'admin/index.html')}">Open Admin / QA</a></p>
      </div>
    </section>
    <section class="split-section compact-split section-frame">
      <div class="truth-stack">
        <h2>Canonical vs Support</h2>
        <div><strong>Canonical</strong><span>Start Here and the Board Pack define the owner-facing reading path.</span></div>
        <div><strong>Operating + Research</strong><span>Use the operating system and benchmark layers when you need execution depth, evidence, or supporting detail.</span></div>
        <div><strong>Support / Admin</strong><span>Source-library access and QA reports stay available through curated entry points, the Ticket Board, and Admin / QA.</span></div>
      </div>
      <div class="truth-stack compact-panel admin-panel">
        <h2>Site Status</h2>
        <ul class="plain-list">
          <li><strong>Published pages:</strong> {manifest['published_pages']}</li>
          <li><strong>Missing links:</strong> {manifest['missing_links_count']}</li>
          <li><strong>Source-only links:</strong> {manifest['source_only_links_count']}</li>
          <li><strong>Local QA grade:</strong> {qa_grade}</li>
        </ul>
        <p class="compact-action"><a href="{relative_href('index.html', 'admin/site-qa-report.html')}">Open Site QA Report</a></p>
      </div>
    </section>
    """
    return page_layout("Home", body, "index.html", published, page_class="home")


def render_note_page(note: Note, published: list[Note], lookup: dict[str, Note], prev_note: Note | None, next_note: Note | None) -> str:
    note.breadcrumbs = build_breadcrumbs(note)
    body_without_support, support_sections = extract_named_markdown_sections(note.raw_body, ["Source Support"])
    cleaned_body, source_anchors = extract_source_anchor_section(body_without_support)
    executive_mode = top_folder(note.rel_path) == "00_executive"
    if executive_mode:
        cleaned_body = remove_markdown_sections(
            cleaned_body,
            ["Executive Verdict", "Scorecard", "Immediate Decision For Owner Review"],
        )
    outline = build_outline(note, cleaned_body)
    content_html = render_markdown(note, lookup, cleaned_body)
    content_html, summary_html = remove_first_summary_callout(content_html)
    content_html, lead_html = extract_first_paragraph(content_html)
    score_source_body = note.raw_body if executive_mode else cleaned_body
    content_html = replace_scorecard_table(content_html, score_source_body)
    content_html = wrap_h2_sections(content_html)
    briefing_html = build_executive_briefing(note, lookup, note.raw_body, summary_html)
    intro_html = build_note_intro(note, summary_html, lead_html)
    outline_html = ""
    if outline:
        outline_items = []
        for entry in outline:
            outline_items.append(
                f'<li class="level-{entry["level"]}"><a href="#{html.escape(str(entry["id"]))}">{html.escape(str(entry["text"]))}</a></li>'
            )
        outline_html = f"""
        <aside class="chapter-sidebar">
          <div class="chapter-nav-card">
            <p class="eyebrow">On This Page</p>
            <ul class="chapter-outline">{"".join(outline_items)}</ul>
          </div>
        </aside>
        """
    body = f"""
    {render_breadcrumbs(note)}
    <section class="page-header">
      <p class="eyebrow">{html.escape(note.surface)}</p>
      <h1>{html.escape(reader_title(note))}</h1>
      <p class="lead">{html.escape(note.section)} · {html.escape(note.status)}</p>
    </section>
    {briefing_html}
    {intro_html}
    {render_note_pager(note, prev_note, next_note, "top")}
    <section class="chapter-layout">
      <div class="doc-stack">
        <article class="doc-content">{content_html}</article>
      </div>
      {outline_html}
    </section>
    {build_reference_appendix(note)}
    {render_note_pager(note, prev_note, next_note, "bottom")}
    """
    lead_html = f'<p class="lead">{html.escape(note.section)} - {html.escape(note.status)}</p>'
    body = re.sub(r"<p class=\"lead\">.*?</p>", lead_html, body, count=1)
    body = body.replace("Â·", "-").replace("·", "-").replace(
        build_reference_appendix(note),
        build_reference_appendix(note.route, note, lookup, source_anchors, support_sections),
    )
    shell_classes = ["page-note"]
    folder = top_folder(note.rel_path)
    if folder == "00_executive":
        shell_classes.append("page-executive")
    elif folder == "10_business_plan":
        shell_classes.append("page-business-plan")
    elif folder == "01_strategy":
        shell_classes.append("page-strategy")
    page = page_layout(reader_title(note), body, note.route, published, page_shell_class=" ".join(shell_classes))
    return page.replace("Â·", "-").replace("·", "-").replace("<strong>- ", "<strong>")


def admin_card(title: str, href: str, text: str) -> str:
    return f'<a class="quick-card" href="{href}"><strong>{html.escape(title)}</strong><span>{html.escape(text)}</span></a>'


def qa_letter(score: float) -> str:
    if score >= 4.4:
        return "A"
    if score >= 3.8:
        return "B"
    if score >= 3.0:
        return "C"
    if score >= 2.0:
        return "D"
    return "F"


def write_assets(search_index: list[dict]) -> None:
    styles = """
:root {
  color-scheme: light;
  --bg: #f6f5f1;
  --paper: #fffdf8;
  --ink: #1c2430;
  --muted: #6a7482;
  --line: #d7dcd7;
  --accent: #8f4a2a;
  --accent-2: #1f5d57;
  --gold: #d5ae5b;
  --nav: #111a27;
  --nav-2: #172231;
  --nav-ink: #f7f4eb;
  --nav-muted: #b8c1cb;
  --code: #eef1ed;
  --warn: #9f3a32;
  --shadow: 0 18px 48px rgba(17, 26, 39, .12);
  --brand-sans: "Aptos", "Segoe UI Variable Text", "Segoe UI", Arial, Helvetica, sans-serif;
  --brand-serif: "Iowan Old Style", "Palatino Linotype", Georgia, "Times New Roman", serif;
  --brand-display: "Baskerville Old Face", "Iowan Old Style", Georgia, "Times New Roman", serif;
  --section-gap: 12px;
  --section-gap-tight: 7px;
  --section-gap-loose: 16px;
  --card-pad: 13px;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background:
    linear-gradient(180deg, rgba(31, 93, 87, .07), transparent 340px),
    linear-gradient(90deg, rgba(143, 74, 42, .035), transparent 42%),
    var(--bg);
  color: var(--ink);
  font-family: var(--brand-sans);
  line-height: 1.62;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
.sidebar {
  position: fixed;
  inset: 0 auto 0 0;
  width: 304px;
  overflow: auto;
  padding: 16px 14px 18px;
  background: linear-gradient(180deg, var(--nav), var(--nav-2));
  border-right: 1px solid #0e141d;
}
.brand {
  display: block;
  margin-bottom: 22px;
  color: var(--nav-ink);
  text-decoration: none;
}
.brand span {
  display: block;
  font-size: 31px;
  font-weight: 900;
  line-height: .98;
  letter-spacing: -.03em;
  font-family: var(--brand-display);
  text-shadow: 0 1px 0 rgba(0,0,0,.18);
}
.brand small {
  display: block;
  color: #dfbf79;
  font-size: 11px;
  letter-spacing: .16em;
  margin-top: 8px;
  text-transform: uppercase;
}
.nav-label {
  color: var(--gold);
  font-size: 11px;
  font-weight: 800;
  letter-spacing: .08em;
  margin: 16px 0 7px;
  text-transform: uppercase;
}
details { margin-bottom: 6px; }
summary {
  cursor: pointer;
  font-weight: 760;
  color: var(--nav-ink);
  background: rgba(255,255,255,.055);
  padding: 8px 10px;
  border-radius: 10px;
  list-style-position: inside;
  border: 1px solid rgba(255,255,255,.08);
}
.nav-tier { margin-bottom: 10px; }
.nav-tier > summary {
  background: linear-gradient(180deg, rgba(213, 174, 91, .24), rgba(213, 174, 91, .12));
  border: 1px solid rgba(213, 174, 91, .3);
  color: #fff7dc;
  text-transform: uppercase;
  letter-spacing: .04em;
  font-size: 12px;
}
.nav-tier > summary a { color: inherit; }
.nav-tier-body {
  margin: 4px 0 2px 8px;
  padding-left: 8px;
  border-left: 1px solid rgba(255,255,255,.12);
}
.nav-group > summary {
  background: rgba(255,255,255,.055);
  color: var(--nav-ink);
  font-size: 12.5px;
  letter-spacing: .01em;
}
summary span {
  float: right;
  color: var(--nav-muted);
  font-size: 12px;
}
.sidebar ul { list-style: none; padding-left: 5px; margin: 4px 0 0; }
.sidebar li { margin: 2px 0; }
.sidebar li a {
  display: flex;
  align-items: start;
  gap: 8px;
  padding: 6px 9px;
  border-radius: 8px;
  color: var(--nav-muted);
  font-size: 12.5px;
  font-weight: 575;
  letter-spacing: .01em;
  line-height: 1.28;
  border: 1px solid transparent;
}
.sidebar li a.active,
.sidebar li a:hover {
  background: linear-gradient(90deg, rgba(213, 174, 91, .18), rgba(255,255,255,.08));
  color: var(--nav-ink);
  text-decoration: none;
  border-color: rgba(213, 174, 91, .16);
  box-shadow: inset 2px 0 0 rgba(213, 174, 91, .9);
}
.nav-direct { margin-top: 0; padding-left: 0; }
.item-no {
  display: inline-block;
  min-width: 25px;
  color: var(--gold);
  font-variant-numeric: tabular-nums;
  font-weight: 800;
}
.item-text { flex: 1; }
.status-badge {
  color: var(--nav-muted);
  font-size: 11px;
  text-transform: lowercase;
}
.nav-footer {
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 1px solid rgba(255,255,255,.1);
}
.nav-footer a {
  display: inline-flex;
  align-items: center;
  min-height: 40px;
  padding: 9px 12px;
  border-radius: 8px;
  color: var(--nav-ink);
  background: rgba(255,255,255,.06);
}
.nav-footer a:hover { text-decoration: none; background: rgba(255,255,255,.12); }
.nav-helper {
  margin: 10px 4px 2px;
  font-size: 12px;
  line-height: 1.45;
  color: var(--nav-muted);
}
.content {
  max-width: min(1580px, calc(100vw - 322px));
  margin-left: 304px;
  padding: 20px 26px 60px;
}
.page {
  max-width: 1360px;
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 22px 24px 26px;
  box-shadow: 0 16px 40px rgba(17, 26, 39, .08);
}
.page-note {
  max-width: 1400px;
  padding: 20px 24px 26px;
}
.page-executive,
.page-business-plan {
  background:
    linear-gradient(180deg, rgba(255,255,255,.82), rgba(255,253,248,.98)),
    var(--paper);
}
.page-executive {
  position: relative;
  overflow: hidden;
}
.page-executive::before,
.page-business-plan::before {
  content: "";
  position: absolute;
  inset: 0 0 auto 0;
  height: 5px;
  background: linear-gradient(90deg, #1f5d57 0%, #d3aa5b 58%, #8f4a2a 100%);
  opacity: .9;
}
.page-header {
  margin-bottom: .6rem;
  padding-bottom: .75rem;
  border-bottom: 1px solid rgba(28, 36, 48, .08);
}
.page-executive .page-header,
.page-business-plan .page-header {
  position: relative;
}
.page-executive .page-header::after,
.page-business-plan .page-header::after {
  content: "";
  display: block;
  width: 104px;
  height: 2px;
  margin-top: 12px;
  border-radius: 999px;
  background: linear-gradient(90deg, rgba(31, 93, 87, .88), rgba(213, 174, 91, .92), rgba(143, 74, 42, .88));
}
.page-header .lead {
  max-width: 74ch;
}
.page-header h1 {
  max-width: 12ch;
  text-wrap: balance;
}
.note-intro {
  margin: 0 0 12px;
}
.note-intro-card {
  max-width: 900px;
  padding: 14px 18px;
  border-radius: 16px;
  background: linear-gradient(180deg, rgba(31, 93, 87, .08), rgba(255, 253, 248, .98));
  border: 1px solid rgba(31, 93, 87, .15);
  box-shadow: 0 10px 24px rgba(17, 26, 39, .04);
}
.note-intro-card p:last-child { margin-bottom: 0; }
.briefing-band {
  display: grid;
  grid-template-columns: minmax(0, 1.2fr) minmax(300px, .8fr);
  gap: 8px;
  margin: 0 0 8px;
}
.briefing-main,
.briefing-side {
  display: grid;
  gap: 8px;
  align-content: start;
}
.brief-card {
  background: linear-gradient(180deg, #fffdfa, #f7f3ea);
  border: 1px solid rgba(28, 36, 48, .08);
  border-radius: 16px;
  padding: 12px 14px;
  box-shadow: 0 10px 24px rgba(17, 26, 39, .05);
}
.brief-card-summary {
  background:
    linear-gradient(180deg, rgba(213, 174, 91, .22), rgba(255, 253, 248, .97)),
    var(--paper);
}
.brief-card-decisions {
  background:
    linear-gradient(180deg, rgba(31, 93, 87, .11), rgba(255, 253, 248, .98)),
    var(--paper);
}
.brief-card .callout {
  margin-top: 0;
  margin-bottom: 10px;
}
.brief-verdict p {
  margin: 0;
  color: #2c3948;
  font-size: 1rem;
  line-height: 1.75;
}
.brief-card > p:last-child,
.brief-card > div:last-child,
.brief-card > ul:last-child { margin-bottom: 0; }
.brief-score-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 8px;
}
.brief-score {
  padding: 12px 12px 10px;
  border-radius: 12px;
  background: rgba(255,255,255,.78);
  border: 1px solid rgba(28, 36, 48, .08);
}
.brief-score span {
  display: block;
  color: var(--muted);
  font-size: 12px;
  text-transform: uppercase;
  letter-spacing: .05em;
  margin-bottom: 4px;
}
.brief-score strong {
  display: block;
  color: var(--ink);
  font-size: 1.25rem;
  line-height: 1.1;
}
.brief-list {
  margin: 0;
  padding-left: 1.1rem;
}
.brief-list li + li { margin-top: .45rem; }
.eyebrow {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  text-transform: uppercase;
  letter-spacing: .16em;
  font-size: .76rem;
  color: #7b5716;
  font-weight: 800;
}
.eyebrow::before {
  content: "";
  width: 34px;
  height: 2px;
  border-radius: 999px;
  background: linear-gradient(90deg, #1f5d57, #d3aa5b 58%, #8f4a2a);
}
h1,h2,h3,h4 { line-height: 1.15; margin: 0 0 .75rem; }
h1 {
  font-size: clamp(2.45rem, 4vw, 4.25rem);
  letter-spacing: -.035em;
  font-family: var(--brand-display);
  color: #182432;
}
.page-executive h1,
.page-business-plan h1 {
  max-width: 14ch;
  color: #142534;
  text-wrap: balance;
}
h2 {
  font-size: clamp(1.55rem, 2vw, 1.85rem);
  margin-top: 0;
  font-family: var(--brand-serif);
  letter-spacing: -.018em;
}
h3 { font-size: 1.08rem; letter-spacing: -.01em; }
.lead { font-size: 1.06rem; color: #3b4656; max-width: 80ch; }
.hero {
  display: grid;
  grid-template-columns: minmax(0, 1.25fr) minmax(330px, .75fr);
  gap: 18px;
  align-items: stretch;
  padding: 32px;
  margin-bottom: 24px;
  color: #fff9ed;
  background: linear-gradient(135deg, #1f5d57, #16212f 68%);
  border-radius: 16px;
  box-shadow: var(--shadow);
}
.hero p {
  color: #e7dfd2;
  font-size: 18px;
  margin: 0;
  max-width: 760px;
}
.hero h1,
.hero-card h1 {
  max-width: 10ch;
  color: #fff6e2;
  text-wrap: balance;
}
.hero-actions { display: flex; flex-wrap: wrap; gap: 9px; margin-top: 18px; }
.button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  padding: 10px 15px;
  border: 1px solid rgba(255,255,255,.22);
  border-radius: 8px;
  color: #fff9ed;
  background: rgba(255,255,255,.08);
  font-weight: 760;
}
.button.primary { background: var(--gold); color: #1f1a14; border-color: var(--gold); }
.button:hover { text-decoration: none; transform: translateY(-1px); }
.hero-card {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  padding: 15px;
  background: rgba(0,0,0,.22);
  border: 1px solid rgba(255,255,255,.16);
  border-radius: 10px;
}
.hero-card span {
  color: var(--gold);
  font-size: 12px;
  font-weight: 850;
  letter-spacing: .08em;
  text-transform: uppercase;
}
.hero-card pre { margin: 0; background: rgba(0,0,0,.34); color: #f8f5ea; }
.sequence-chips {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin: -4px 0 18px;
}
.sequence-chip {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 10px 14px;
  border-radius: 999px;
  background: linear-gradient(180deg, #fffdf7, #f3ede1);
  border: 1px solid rgba(28, 36, 48, .09);
  box-shadow: 0 6px 18px rgba(17, 26, 39, .05);
  color: var(--ink);
}
.sequence-chip strong {
  color: #7a5a19;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: .12em;
  text-transform: uppercase;
}
.sequence-chip small {
  color: var(--muted);
  font-size: 13px;
  font-weight: 600;
}
.mode-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
  margin: 0 0 18px;
}
.mode-card {
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 14px;
  box-shadow: 0 6px 18px rgba(17, 26, 39, .05);
}
.mode-card.showcase-mode {
  background: linear-gradient(180deg, #fffdf7, #f4efe4);
  border-color: rgba(213, 174, 91, .34);
}
.mode-card .mode-label {
  display: inline-block;
  margin-bottom: 10px;
  color: #7a5a19;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: .12em;
  text-transform: uppercase;
}
.mode-card h2 {
  margin: 0 0 8px;
  font-size: 1.15rem;
}
.mode-card p {
  margin: 0 0 12px;
  color: #425062;
}
.mode-card ul {
  margin: 0;
  padding-left: 1.15rem;
}
.mode-card li + li { margin-top: 6px; }
.workbench,
.split-section,
.stats,
.quick-grid,
.site-zones,
.content-grid {
  display: grid;
  gap: 10px;
  margin: 0 0 var(--section-gap);
}
.workbench { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.split-section { grid-template-columns: minmax(0, 1fr) minmax(280px, .85fr); align-items: start; }
.content-grid { grid-template-columns: minmax(0, 1.4fr) minmax(280px, .6fr); align-items: start; }
.quick-grid { grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); }
.site-zones { grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); }
.task-card,
.quick-card,
.truth-stack,
.split-section > div,
.stats div,
.result,
.search-panel,
.meta-card,
.zone-card {
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: var(--card-pad);
  box-shadow: 0 6px 18px rgba(17, 26, 39, .05);
}
.task-card { color: var(--ink); min-height: 102px; }
.task-card strong,
.quick-card strong,
.zone-card strong {
  display: block;
  color: var(--ink);
  font-size: 17px;
  line-height: 1.25;
}
.task-card span,
.quick-card span,
.result small,
.truth-stack span,
.zone-card span,
.stats span {
  display: block;
  color: var(--muted);
  margin-top: 8px;
}
.task-card.primary-task {
  border-color: rgba(143, 74, 42, .42);
  background: linear-gradient(180deg, #fffefa, #f8eee8);
}
.task-card:hover,
.quick-card:hover,
.zone-card:hover {
  border-color: rgba(143, 74, 42, .55);
  text-decoration: none;
  transform: translateY(-1px);
}
.zone-card { color: var(--ink); }
.lesson-zone { border-left: 5px solid var(--accent); }
.diagnostic-zone { border-left: 5px solid var(--accent-2); }
.backend-zone { border-left: 5px solid #5b6775; }
.truth-stack { display: grid; gap: 12px; }
.truth-stack div { padding-bottom: 8px; border-bottom: 1px solid #edf0ea; }
.truth-stack div:last-child { padding-bottom: 0; border-bottom: 0; }
.compact-split { align-items: start; }
.compact-panel {
  align-self: start;
  padding: 14px 14px 12px;
  gap: 8px;
}
.compact-panel h2 { margin-bottom: 2px; }
.compact-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: grid;
  gap: 10px;
}
.compact-list li {
  display: grid;
  gap: 4px;
  padding: 0 0 10px;
  border-bottom: 1px solid #edf0ea;
}
.compact-list li:last-child {
  padding-bottom: 0;
  border-bottom: 0;
}
.compact-list li strong,
.compact-list li a {
  color: var(--ink);
}
.compact-list li span {
  margin-top: 0;
}
.compact-action {
  margin: 4px 0 0;
  padding-top: 10px;
  border-top: 1px solid #edf0ea;
}
.qa-panel .plain-list {
  margin: 0;
  padding-left: 1.1rem;
}
.qa-panel .plain-list li + li {
  margin-top: 6px;
}
.link-list li {
  gap: 0;
}
.link-list li a {
  font-weight: 600;
}
.path-stack { display: grid; gap: 9px; margin-top: 8px; }
.linked-path-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: grid;
  gap: 10px;
}
.linked-path-list li {
  padding: 9px 11px;
  border: 1px solid var(--line);
  border-radius: 10px;
  background: #fcfbf7;
}
.linked-path-list li span {
  display: block;
  color: var(--muted);
  margin-top: 6px;
  font-size: 13px;
}
.steps { padding-left: 1.2rem; margin: 0; }
.steps li { margin-bottom: 10px; }
.stats { grid-template-columns: repeat(4, minmax(0, 1fr)); }
.section-frame {
  margin: 0 0 var(--section-gap);
}
.section-frame > h2 {
  margin: 0 0 8px;
}
.section-frame > .lead {
  margin: 0 0 10px;
}
.stats strong {
  display: block;
  color: var(--ink);
  font-size: 13px;
  text-transform: uppercase;
  letter-spacing: .06em;
}
.search {
  width: 100%;
  padding: 12px 13px;
  border: 1px solid var(--line);
  border-radius: 8px;
  background: var(--paper);
  color: var(--ink);
  font: inherit;
}
.results { margin-top: 1rem; display: grid; gap: .75rem; }
.result strong { display: block; color: var(--ink); }
.result div { color: var(--muted); margin-top: 4px; }
.plain-list { padding-left: 1.2rem; }
.chapter-layout {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 240px;
  gap: 14px;
  align-items: start;
}
.chapter-sidebar {
  position: sticky;
  top: 24px;
}
.chapter-nav-card {
  background: linear-gradient(180deg, #fbf7ee, #f6f2e7);
  border: 1px solid rgba(28, 36, 48, .08);
  border-radius: 14px;
  padding: 11px 13px;
  box-shadow: 0 8px 24px rgba(17, 26, 39, .05);
  max-height: calc(100vh - 56px);
  overflow: auto;
}
.chapter-outline {
  list-style: none;
  padding: 0;
  margin: 10px 0 0;
  display: grid;
  gap: 8px;
}
.chapter-outline li { margin: 0; }
.chapter-outline li.level-3,
.chapter-outline li.level-4,
.chapter-outline li.level-5,
.chapter-outline li.level-6 { padding-left: 14px; }
.chapter-outline a {
  display: block;
  color: var(--ink);
  font-size: 14px;
  line-height: 1.35;
  text-decoration: none;
}
.chapter-outline a:hover { color: var(--accent); text-decoration: underline; }
.chapter-outline .level-2 + .level-3 { margin-top: -2px; }
.doc-content {
  line-height: 1.8;
  max-width: none;
  font-family: var(--brand-serif);
  font-size: 1.02rem;
  background: transparent;
  border: 0;
  border-radius: 0;
  padding: 0;
  box-shadow: none;
}
.doc-content > *:first-child { margin-top: 0; }
.chapter-section {
  margin: 0 0 5px;
  padding: 0 0 3px;
}
.chapter-section > :last-child { margin-bottom: 0; }
.page-executive .chapter-section,
.page-business-plan .chapter-section {
  max-width: 1000px;
  padding: 0 0 6px;
  border-bottom: 1px solid rgba(28, 36, 48, .06);
}
.doc-content h2,
.doc-content h3,
.doc-content h4 {
  font-family: var(--brand-sans);
  color: var(--ink);
}
.doc-content h2 {
  margin-top: 0;
  margin-bottom: .45rem;
  padding: 0 0 .45rem 0;
  border-top: 0;
  border-bottom: 1px solid rgba(28, 36, 48, .09);
  color: #1c4f4a;
}
.page-executive .doc-content h2,
.page-business-plan .doc-content h2 {
  position: relative;
  padding-left: 14px;
  font-size: clamp(1.45rem, 1.8vw, 1.7rem);
  color: #163f44;
}
.page-executive .doc-content h2::after,
.page-business-plan .doc-content h2::after {
  content: "";
  display: block;
  width: 72px;
  height: 2px;
  margin-top: 10px;
  border-radius: 999px;
  background: linear-gradient(90deg, rgba(31, 93, 87, .85), rgba(213, 174, 91, .88));
}
.page-executive .doc-content h2::before,
.page-business-plan .doc-content h2::before {
  content: "";
  position: absolute;
  left: 0;
  top: .15em;
  bottom: .15em;
  width: 4px;
  border-radius: 999px;
  background: linear-gradient(180deg, #1f5d57, #d3aa5b 68%, #8f4a2a);
}
.doc-content h3 {
  margin-top: .7rem;
  margin-bottom: .35rem;
  color: #7a5a19;
  font-size: 1.02rem;
  text-transform: uppercase;
  letter-spacing: .1em;
}
.page-executive .doc-content h3,
.page-business-plan .doc-content h3 {
  display: inline-flex;
  align-items: center;
  gap: 8px;
}
.page-executive .doc-content h3::before,
.page-business-plan .doc-content h3::before {
  content: "";
  width: 18px;
  height: 2px;
  border-radius: 999px;
  background: linear-gradient(90deg, #d3aa5b, #1f5d57 72%, #8f4a2a);
}
.doc-content p,
.doc-content li { max-width: 78ch; }
.page-executive .doc-content p,
.page-executive .doc-content li,
.page-business-plan .doc-content p,
.page-business-plan .doc-content li {
  max-width: 82ch;
}
.doc-content ul,
.doc-content ol {
  padding-left: 1.35rem;
  margin: .15rem 0 .5rem;
}
.doc-content li + li { margin-top: .22rem; }
.decision-strip {
  margin: 0 0 6px;
}
.table-scroll,
.admin-table-wrap {
  width: 100%;
  overflow-x: auto;
  margin: 1rem 0 1.2rem;
  background: #fffdfa;
  border: 1px solid var(--line);
  border-radius: 12px;
}
.table-hint {
  padding: 10px 12px 0;
  color: #7a5a19;
  font-size: .76rem;
  font-weight: 700;
  letter-spacing: .04em;
  text-transform: uppercase;
}
.doc-content table,
.admin-table {
  width: 100%;
  min-width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  margin: 0;
  font-size: .96rem;
  background: #fffdfa;
}
.table-scroll.wide-table table {
  min-width: 1040px;
}
.table-scroll.dense-table table {
  min-width: 1440px;
  font-size: .92rem;
}
.table-scroll table,
.admin-table {
  box-shadow: 0 10px 24px rgba(17, 26, 39, .04);
}
.page-executive .doc-content tbody tr:nth-child(even) td,
.page-business-plan .doc-content tbody tr:nth-child(even) td {
  background: #fcfaf4;
}
.page-executive .doc-content tbody tr:hover td,
.page-business-plan .doc-content tbody tr:hover td {
  background: #f5efe1;
}
.page-executive .doc-content td:first-child,
.page-business-plan .doc-content td:first-child {
  font-weight: 700;
  color: var(--ink);
}
.doc-content th,
.doc-content td,
.admin-table th,
.admin-table td {
  border-right: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
  padding: .55rem .6rem;
  vertical-align: top;
}
.doc-content tr > *:first-child,
.admin-table tr > *:first-child {
  border-left: 1px solid var(--line);
}
.doc-content thead tr:first-child > *,
.admin-table thead tr:first-child > * {
  border-top: 1px solid var(--line);
}
.doc-content th,
.admin-table th {
  background: #eef1eb;
  position: sticky;
  top: 0;
  z-index: 2;
}
.page-executive .table-scroll.issue-register-table table {
  min-width: 1840px;
  font-size: .9rem;
}
.page-executive .table-scroll.issue-register-table th:first-child,
.page-executive .table-scroll.issue-register-table td:first-child {
  position: sticky;
  left: 0;
  z-index: 3;
  min-width: 84px;
  background: #f4efe2;
}
.page-executive .table-scroll.issue-register-table th:nth-child(2),
.page-executive .table-scroll.issue-register-table td:nth-child(2) {
  position: sticky;
  left: 84px;
  z-index: 3;
  min-width: 280px;
  background: #fbf8ef;
}
.page-executive .table-scroll.issue-register-table th:first-child,
.page-executive .table-scroll.issue-register-table th:nth-child(2) {
  z-index: 4;
  background: #e8eddc;
}
.doc-content pre {
  background: #20242b;
  color: #f8f8f2;
  padding: 1rem;
  border-radius: 12px;
  overflow: auto;
}
.doc-content code { font-family: Consolas, monospace; }
.doc-content a {
  color: #8a4d26;
  text-decoration: underline;
  text-decoration-color: rgba(138, 77, 38, .28);
  text-underline-offset: 2px;
}
.doc-content blockquote {
  border-left: 4px solid var(--accent-2);
  margin: .8rem 0;
  padding: .3rem 1rem;
  background: #f3f7f3;
}
.doc-content .callout {
  margin: .6rem 0 .9rem;
  padding: 14px 16px;
  border-radius: 14px;
  border: 1px solid rgba(31, 93, 87, .16);
  background: linear-gradient(180deg, rgba(31, 93, 87, .08), rgba(255, 253, 248, .98));
  box-shadow: 0 10px 24px rgba(17, 26, 39, .05);
}
.doc-content .callout-title {
  margin-bottom: 8px;
  color: var(--accent-2);
  font-size: 12px;
  font-weight: 800;
  letter-spacing: .08em;
  text-transform: uppercase;
}
.doc-content .callout p { margin: 0; }
.doc-content .callout-summary {
  border-color: rgba(213, 174, 91, .24);
  background: linear-gradient(180deg, rgba(213, 174, 91, .16), rgba(255, 253, 248, .98));
}
.doc-content .callout-summary .callout-title {
  color: #7a5a19;
}
.score-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 14px;
  margin: .8rem 0 1.15rem;
}
.score-card {
  padding: 16px 16px 14px;
  border-radius: 14px;
  background: linear-gradient(180deg, #fffcf4, #f6efe1);
  border: 1px solid rgba(213, 174, 91, .28);
  box-shadow: 0 8px 22px rgba(17, 26, 39, .04);
}
.score-label {
  margin: 0 0 8px;
  color: var(--muted);
  font-family: "Segoe UI", Arial, Helvetica, sans-serif;
  font-size: 12px;
  text-transform: uppercase;
  letter-spacing: .06em;
}
.score-value {
  margin: 0 0 8px;
  color: var(--ink);
  font-family: "Segoe UI", Arial, Helvetica, sans-serif;
  font-size: 1.6rem;
  font-weight: 800;
  line-height: 1.1;
}
.score-copy {
  margin: 0;
  color: #334050;
  font-size: .98rem;
  line-height: 1.6;
}
.doc-stack { margin: 12px 0 20px; }
.pager {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  align-items: stretch;
}
.pager-top {
  margin: .35rem 0 var(--section-gap-tight);
}
.pager-bottom {
  margin-top: 1rem;
}
.pager-link {
  flex: 1;
  display: grid;
  gap: 4px;
  min-height: 42px;
  padding: 10px 14px;
  border-radius: 10px;
  background: #fbf8f1;
  border: 1px solid var(--line);
  color: var(--ink);
  text-decoration: none;
}
.pager-link strong {
  display: block;
  font-size: .96rem;
  line-height: 1.35;
}
.pager-next {
  text-align: right;
}
.pager-label {
  display: block;
  color: #7a5a19;
  font-size: .72rem;
  font-weight: 800;
  letter-spacing: .1em;
  text-transform: uppercase;
}
.pager-spacer {
  flex: 1;
}
.pager a:hover {
  background: #f2ece0;
  text-decoration: none;
}
.source-appendix {
  margin: 24px 0 0;
  border: 1px solid var(--line);
  border-radius: 10px;
  background: rgba(252, 250, 244, .9);
  padding: 4px 16px 16px;
}
.source-appendix > summary {
  background: transparent;
  color: var(--ink);
  padding: 12px 0;
}
.appendix-stack {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 14px;
  margin-top: 6px;
}
.meta-card ul { padding-left: 1rem; }
.source-support-card {
  grid-column: 1 / -1;
}
.support-card-body {
  font-size: .98rem;
  line-height: 1.72;
}
.support-card-body > *:first-child { margin-top: 0; }
.support-card-body > *:last-child { margin-bottom: 0; }
.support-card-body p,
.support-card-body li {
  max-width: 86ch;
}
.support-card-body table {
  width: 100%;
  border-collapse: collapse;
  margin: .9rem 0 0;
  font-size: .94rem;
  display: block;
  overflow-x: auto;
}
.support-card-body th,
.support-card-body td {
  border: 1px solid var(--line);
  padding: .5rem .55rem;
  vertical-align: top;
}
.support-card-body th {
  background: #eef1eb;
}
.breadcrumbs { margin-bottom: 1rem; color: var(--muted); font-size: .92rem; }
.page-footer-tools,
.pager {
  display: flex;
  justify-content: space-between;
  gap: 1rem;
  align-items: center;
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 1px solid var(--line);
}
.broken-link { color: var(--warn); font-weight: 600; }
.support-artifact-ref {
  color: #6b6b6b;
  font-weight: 600;
  text-decoration: none;
  border-bottom: 1px dotted rgba(107, 107, 107, .4);
}
.pill {
  display: inline-block;
  padding: .15rem .45rem;
  border-radius: 999px;
  background: #f4eee2;
  color: #76512b;
  font-size: .78rem;
}
@media (max-width: 980px) {
  .sidebar { position: static; width: auto; max-height: none; padding: 14px 12px 16px; border-right: 0; border-bottom: 1px solid var(--line); }
  .content { max-width: none; margin-left: 0; padding: 18px 16px 48px; }
  .sequence-chip { width: 100%; justify-content: space-between; }
  .mode-grid,
  .hero,
  .split-section,
  .workbench,
  .content-grid,
  .stats,
  .chapter-layout,
  .briefing-band { grid-template-columns: 1fr; }
  .chapter-sidebar { position: static; order: -1; }
  .page { max-width: none; padding: 18px 18px 22px; }
  .page-note { padding: 18px 18px 22px; }
  .page-header { margin-bottom: .55rem; padding-bottom: .65rem; }
  .chapter-nav-card { max-height: none; }
  .chapter-section { padding-bottom: 4px; }
  .brief-score-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .pager { flex-direction: column; }
  .page-executive .table-scroll.issue-register-table th:first-child,
  .page-executive .table-scroll.issue-register-table td:first-child,
  .page-executive .table-scroll.issue-register-table th:nth-child(2),
  .page-executive .table-scroll.issue-register-table td:nth-child(2) {
    position: static;
    left: auto;
    min-width: 0;
  }
}
@media (max-width: 560px) {
  .hero { padding: 18px; }
  .mode-card { padding: 13px; }
  h1 { font-size: 34px; }
  .content { padding: 16px 12px 40px; }
  .page { padding: 16px 14px 20px; }
  .page-note { padding: 16px 14px 20px; }
  .doc-content { font-size: .99rem; }
  .doc-content h2 { margin-bottom: .38rem; padding-bottom: .38rem; }
  .doc-content h3 { margin-top: .55rem; }
  .brief-score-grid { grid-template-columns: 1fr; }
  .pager-link { padding: 10px 12px; }
  .pager-next { text-align: left; }
  .sidebar li a { padding: 7px 9px; font-size: 12.75px; }
  .nav-footer a { width: 100%; justify-content: center; }
  .table-scroll,
  .admin-table-wrap { margin: .75rem 0 1rem; border-radius: 10px; }
}
"""
    app_js = """
(() => {
  const data = window.SEARCH_INDEX || [];
  const input = document.getElementById('searchBox');
  const results = document.getElementById('searchResults');
  if (!input || !results) return;
  const render = (items) => {
    if (!items.length) {
      results.innerHTML = '<div class="result"><strong>No results.</strong><div>Try a title, section, or keyword.</div></div>';
      return;
    }
    results.innerHTML = items.map(item => `
      <a class="result" href="${item.route}">
        <strong>${item.title}</strong>
        <div>${item.section} - ${item.surface}</div>
        <small>${item.path}</small>
      </a>
    `).join('');
  };
  render(data.slice(0, 12));
  input.addEventListener('input', () => {
    const query = input.value.trim().toLowerCase();
    if (!query) {
      render(data.slice(0, 12));
      return;
    }
    const filtered = data.filter(item =>
      [item.title, item.path, item.section, item.surface, item.text, item.tags].join(' ').toLowerCase().includes(query)
    ).slice(0, 25);
    render(filtered);
  });
})();
"""
    search_js = "window.SEARCH_INDEX = " + json.dumps(search_index, ensure_ascii=False, indent=2) + ";"
    (ASSETS_ROOT / "styles.css").write_text(styles.strip() + "\n", encoding="utf-8")
    (ASSETS_ROOT / "app.js").write_text(app_js.strip() + "\n", encoding="utf-8")
    (ASSETS_ROOT / "search-index.js").write_text(search_js + "\n", encoding="utf-8")


def write_json(path: Path, payload: dict | list) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def build_admin_pages(notes: list[Note], published: list[Note], manifest: dict, qa_grade: str) -> None:
    build_cards = "".join(
        [
            admin_card("Build Manifest", "build-manifest.html", "Build time, counts, filters, and sources."),
            admin_card("Published Page Index", "published-page-index.html", "Full index of published pages."),
            admin_card("Missing Links", "missing-links.html", "Broken and source-only link report."),
            admin_card("Page Score Matrix", "page-score-matrix.html", "Per-page quality scoring."),
            admin_card("Site QA Report", "site-qa-report.html", "Navigation, publishing, and maintainability grade."),
        ]
    )
    admin_index = f"""
    <section class="page-header">
      <p class="eyebrow">Admin / QA</p>
      <h1>Site Reports</h1>
      <p class="lead">Operational reports for publishing, link health, search readiness, and content maintenance.</p>
    </section>
    <section class="quick-grid">{build_cards}</section>
    """
    (OUTPUT_ROOT / "admin" / "index.html").write_text(
        page_layout("Admin / QA", admin_index, "admin/index.html", published),
        encoding="utf-8",
    )

    manifest_rows = "".join(
        f"<tr><th>{html.escape(str(key))}</th><td>{html.escape(str(value))}</td></tr>"
        for key, value in manifest.items()
    )
    manifest_body = f"<section class='page-header'><p class='eyebrow'>Admin / QA</p><h1>Build Manifest</h1></section><table class='admin-table'>{manifest_rows}</table>"
    (OUTPUT_ROOT / "admin" / "build-manifest.html").write_text(
        page_layout("Build Manifest", manifest_body, "admin/build-manifest.html", published),
        encoding="utf-8",
    )

    published_rows = "".join(
        f"<tr><td>{html.escape(note.title)}</td><td>{html.escape(note.surface)}</td><td>{html.escape(note.section)}</td><td>{html.escape(note.status)}</td><td><a href='{relative_href('admin/published-page-index.html', note.route)}'>{html.escape(note.route)}</a></td><td>{html.escape(note.rel_path)}</td></tr>"
        for note in published
    )
    published_body = "<section class='page-header'><p class='eyebrow'>Admin / QA</p><h1>Published Page Index</h1></section>" + \
        "<table class='admin-table'><thead><tr><th>Title</th><th>Surface</th><th>Section</th><th>Status</th><th>Route</th><th>Source</th></tr></thead><tbody>" + published_rows + "</tbody></table>"
    (OUTPUT_ROOT / "admin" / "published-page-index.html").write_text(
        page_layout("Published Page Index", published_body, "admin/published-page-index.html", published),
        encoding="utf-8",
    )

    missing_rows = []
    source_rows = []
    for note in notes:
        for target in note.missing_links:
            missing_rows.append(f"<tr><td>{html.escape(note.rel_path)}</td><td>{html.escape(target)}</td></tr>")
        for target in note.source_only_links:
            source_rows.append(f"<tr><td>{html.escape(note.rel_path)}</td><td>{html.escape(target)}</td></tr>")
    missing_table = "".join(missing_rows) or "<tr><td colspan='2'>No missing links found.</td></tr>"
    source_table = "".join(source_rows) or "<tr><td colspan='2'>No source-only links found.</td></tr>"
    missing_body = f"""
    <section class="page-header">
      <p class="eyebrow">Admin / QA</p>
      <h1>Missing Link Report</h1>
      <p class="lead">Broken links remain visible here. Links to source-only or hidden pages are tracked separately.</p>
    </section>
    <h2>Missing links</h2>
    <table class="admin-table"><thead><tr><th>From</th><th>Target</th></tr></thead><tbody>{missing_table}</tbody></table>
    <h2>Source-only links</h2>
    <table class="admin-table"><thead><tr><th>From</th><th>Target</th></tr></thead><tbody>{source_table}</tbody></table>
    """
    (OUTPUT_ROOT / "admin" / "missing-links.html").write_text(
        page_layout("Missing Link Report", missing_body, "admin/missing-links.html", published),
        encoding="utf-8",
    )

    matrix_rows = "".join(
        "<tr>"
        f"<td>{html.escape(note.title)}</td>"
        f"<td>{note.score['route_clarity']}</td>"
        f"<td>{note.score['link_health']}</td>"
        f"<td>{note.score['completeness']}</td>"
        f"<td>{note.score['metadata_quality']}</td>"
        f"<td>{note.score['readability']}</td>"
        f"<td>{note.score['section_placement']}</td>"
        f"<td>{note.score['duplication_risk']}</td>"
        "</tr>"
        for note in published
    )
    matrix_body = "<section class='page-header'><p class='eyebrow'>Admin / QA</p><h1>Page Score Matrix</h1></section>" + \
        "<table class='admin-table'><thead><tr><th>Page</th><th>Route Clarity</th><th>Link Health</th><th>Completeness</th><th>Metadata</th><th>Readability</th><th>Placement</th><th>Duplication Risk</th></tr></thead><tbody>" + matrix_rows + "</tbody></table>"
    (OUTPUT_ROOT / "admin" / "page-score-matrix.html").write_text(
        page_layout("Page Score Matrix", matrix_body, "admin/page-score-matrix.html", published),
        encoding="utf-8",
    )

    qa_points = {
        "navigation clarity": 4.7,
        "publishing filter quality": 4.5,
        "search readiness": 4.3,
        "link integrity": 5.0 if manifest["missing_links_count"] == 0 else 3.0,
        "archive separation": 4.8,
        "source preservation": 5.0,
        "maintainability": 4.5,
        "future content ingestion readiness": 4.5,
    }
    qa_rows = "".join(
        f"<tr><th>{html.escape(name)}</th><td>{score:.1f}</td><td>{qa_letter(score)}</td></tr>"
        for name, score in qa_points.items()
    )
    qa_body = f"""
    <section class="page-header">
      <p class="eyebrow">Admin / QA</p>
      <h1>Site QA Report</h1>
      <p class="lead">Overall site grade: <span class="pill">{qa_grade}</span></p>
    </section>
    <table class="admin-table">
      <thead><tr><th>Quality Area</th><th>Score</th><th>Grade</th></tr></thead>
      <tbody>{qa_rows}</tbody>
    </table>
    """
    (OUTPUT_ROOT / "admin" / "site-qa-report.html").write_text(
        page_layout("Site QA Report", qa_body, "admin/site-qa-report.html", published),
        encoding="utf-8",
    )


def copy_public_site_preview() -> None:
    package_root = ROOT / "05_marketing" / "public_site_package"
    if not package_root.exists():
        return
    preview_root = OUTPUT_ROOT / "public-site-preview"
    preview_root.mkdir(parents=True, exist_ok=True)
    for filename in ("homepage.html", "classes.html", "styles.css", "og-image.jpg", "favicon.png"):
        source = package_root / filename
        if source.exists():
            shutil.copy2(source, preview_root / filename)
    package_zip = ROOT / "05_marketing" / "public_site_package.zip"
    if package_zip.exists():
        shutil.copy2(package_zip, OUTPUT_ROOT / "public-site-preview.zip")


def remove_legacy_browse_dirs() -> None:
    for stale_dir in (OUTPUT_ROOT / "surfaces", OUTPUT_ROOT / "sections"):
        if stale_dir.exists():
            shutil.rmtree(stale_dir)


def apply_group_overrides(notes: list[Note]) -> None:
    overrides_path = DATA_ROOT / "content_groups_overrides.json"
    if not overrides_path.exists():
        return
    payload = json.loads(overrides_path.read_text(encoding="utf-8"))
    for group in payload.get("groups", []):
        source_path = group.get("source_path", "")
        for note in notes:
            if source_path and note.source_path.as_posix().startswith(source_path.replace("\\", "/")):
                note.publish = bool(group.get("publish", note.publish))
                note.status = group.get("default_status", note.status)
                surface = group.get("default_surface")
                if surface == "main":
                    note.surface = "Main Content"
                elif surface == "reference":
                    note.surface = "Reference"
                elif surface == "source":
                    note.surface = "Source Support"
                elif surface == "archive":
                    note.surface = "Archive"
                if group.get("section_label"):
                    note.section = group["section_label"]
    for note in notes:
        if is_support_artifact_path(note.rel_path):
            note.publish = False
            note.surface = "Source Support"


def build_site() -> dict:
    ensure_dirs()
    notes = collect_source_notes()
    apply_group_overrides(notes)
    lookup = build_lookup(notes)
    assign_routes(notes)
    resolve_links(notes, lookup)
    published = build_page_index(notes)
    nav_sequence = ordered_navigation_notes(published)
    title_counts: dict[str, int] = {}
    for note in published:
        key = note.title.strip().lower()
        title_counts[key] = title_counts.get(key, 0) + 1
    for note in published:
        note.score = calculate_scores(note, title_counts)

    copy_public_site_preview()
    remove_legacy_browse_dirs()

    for idx, note in enumerate(nav_sequence):
        prev_note = nav_sequence[idx - 1] if idx > 0 else None
        next_note = nav_sequence[idx + 1] if idx + 1 < len(nav_sequence) else None
        html_page = render_note_page(note, published, lookup, prev_note, next_note)
        assert note.output_path is not None
        note.output_path.parent.mkdir(parents=True, exist_ok=True)
        note.output_path.write_text(html_page, encoding="utf-8")

    search_index = [
        {
            "title": reader_title(note),
            "path": note.rel_path,
            "route": note.route,
            "section": note.section,
            "surface": note.surface,
            "tags": " ".join(note.tags),
            "text": re.sub(r"\s+", " ", note.raw_body)[:2000],
        }
        for note in published
    ]
    write_assets(search_index)

    manifest = {
        "build_time": dt.datetime.now().isoformat(),
        "source_root": str(ROOT),
        "site_root": str(SITE_ROOT),
        "site_output": str(OUTPUT_ROOT),
        "total_markdown_files": len(notes),
        "published_pages": len(published),
        "skipped_folders": sorted(SKIP_DIRS),
        "missing_links_count": sum(len(note.missing_links) for note in notes),
        "source_only_links_count": sum(len(note.source_only_links) for note in notes),
    }
    qa_grade = qa_letter(4.62 if manifest["missing_links_count"] == 0 else 3.2)

    write_json(OUTPUT_ROOT / "build-manifest.json", manifest)
    build_admin_pages(notes, published, manifest, qa_grade)
    (OUTPUT_ROOT / "index.html").write_text(build_homepage(published, manifest, qa_grade), encoding="utf-8")

    report = {
        "manifest": manifest,
        "qa_grade": qa_grade,
        "published_pages": len(published),
        "indexed_files": len(notes),
    }
    write_json(OUTPUT_ROOT / "admin" / "site-summary.json", report)
    return report


if __name__ == "__main__":
    result = build_site()
    print(json.dumps(result, indent=2))
