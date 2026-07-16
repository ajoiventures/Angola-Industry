import fs from "fs";
import path from "path";

const root = process.cwd();
const skipDirs = new Set(["node_modules", ".git", ".obsidian"]);

const folderLabels = {
  "00_executive": "Executive MOC",
  "01_strategy": "Strategy MOC",
  "02_offers": "Offers MOC",
  "03_curriculum": "Curriculum MOC",
  "04_classes": "Classes MOC",
  "05_marketing": "Marketing MOC",
  "06_sales": "Sales MOC",
  "07_operations": "Operations MOC",
  "08_growth": "Growth MOC",
  "09_franchise": "Franchise and Lineage MOC",
  "10_business_plan": "Business Plan MOC",
  "11_factory_system": "Factory System MOC",
  "97_archive": "Archive MOC",
  "98_prompts": "Prompts MOC",
  "99_research": "Research MOC",
  "local_site": "Local Site Builder",
  "99_research/00_source_library": "Source Library",
  "99_research/00_source_library/book_briefs": "Book Briefs",
  "99_research/00_source_library/client_sources": "Client Sources",
  "99_research/00_source_library/deck_briefs": "Deck Briefs",
  "99_research/00_source_library/framework_cards": "Framework Cards",
};

const relatedByFolder = {
  "00_executive": [
    "[[Home]]",
    "[[00_executive/README|Executive MOC]]",
    "[[10_business_plan/README|Business Plan MOC]]",
  ],
  "01_strategy": [
    "[[Home]]",
    "[[01_strategy/README|Strategy MOC]]",
    "[[00_executive/00_gtm_strategy|GTM Strategy]]",
  ],
  "02_offers": [
    "[[Home]]",
    "[[02_offers/README|Offers MOC]]",
    "[[01_strategy/source-of-truth|Source of Truth]]",
  ],
  "03_curriculum": [
    "[[Home]]",
    "[[03_curriculum/README|Curriculum MOC]]",
    "[[04_classes/README|Classes MOC]]",
  ],
  "04_classes": [
    "[[Home]]",
    "[[04_classes/README|Classes MOC]]",
    "[[01_strategy/source-of-truth|Source of Truth]]",
  ],
  "05_marketing": [
    "[[Home]]",
    "[[05_marketing/README|Marketing MOC]]",
    "[[00_executive/00_gtm_strategy|GTM Strategy]]",
  ],
  "06_sales": [
    "[[Home]]",
    "[[06_sales/README|Sales MOC]]",
    "[[06_sales/gtm_funnel_playbook|GTM Funnel Playbook]]",
  ],
  "07_operations": [
    "[[Home]]",
    "[[07_operations/README|Operations MOC]]",
    "[[07_operations/gtm_kpi_dashboard_spec|GTM KPI Dashboard Spec]]",
  ],
  "08_growth": [
    "[[Home]]",
    "[[08_growth/README|Growth MOC]]",
    "[[08_growth/disciple-development-pipeline|Disciple Development Pipeline]]",
  ],
  "09_franchise": [
    "[[Home]]",
    "[[09_franchise/README|Franchise and Lineage MOC]]",
    "[[09_franchise/palmares-lineage-guardrails|Palmares Lineage Guardrails]]",
  ],
  "10_business_plan": [
    "[[Home]]",
    "[[10_business_plan/README|Business Plan MOC]]",
    "[[00_executive/00_ceo_recommendation|CEO Recommendation]]",
  ],
  "11_factory_system": [
    "[[Home]]",
    "[[11_factory_system/README|Factory System MOC]]",
    "[[98_prompts/factory-evaluation-master-prompt|Factory Evaluation Master Prompt]]",
  ],
  "97_archive": [
    "[[Home]]",
    "[[97_archive/README|Archive MOC]]",
    "[[99_research/README|Research MOC]]",
  ],
  "98_prompts": [
    "[[Home]]",
    "[[98_prompts/README|Prompts MOC]]",
    "[[01_strategy/README|Strategy MOC]]",
  ],
  "99_research": [
    "[[Home]]",
    "[[99_research/README|Research MOC]]",
    "[[99_research/00_source_library/README|Source Library]]",
  ],
  "99_research/00_source_library": [
    "[[Home]]",
    "[[99_research/00_source_library/README|Source Library]]",
    "[[99_research/00_source_library/source_index|Automated Source Index]]",
  ],
  "99_research/00_source_library/book_briefs": [
    "[[Home]]",
    "[[99_research/00_source_library/book_briefs/README|Book Briefs]]",
    "[[99_research/00_source_library/README|Source Library]]",
  ],
  "99_research/00_source_library/client_sources": [
    "[[Home]]",
    "[[99_research/00_source_library/client_sources/README|Client Sources]]",
    "[[99_research/00_source_library/README|Source Library]]",
  ],
  "99_research/00_source_library/deck_briefs": [
    "[[Home]]",
    "[[99_research/00_source_library/deck_briefs/README|Deck Briefs]]",
    "[[99_research/00_source_library/README|Source Library]]",
  ],
  "99_research/00_source_library/framework_cards": [
    "[[Home]]",
    "[[99_research/00_source_library/framework_cards/README|Framework Cards]]",
    "[[99_research/00_source_library/README|Source Library]]",
  ],
  "local_site": [
    "[[Home]]",
    "[[local_site/README|Local Site Builder]]",
    "[[11_factory_system/README|Factory System MOC]]",
  ],
};

const topLevelRelated = {
  "README.md": ["[[Home]]", "[[00_executive/README|Executive MOC]]", "[[99_research/README|Research MOC]]"],
};

function walk(dir) {
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  const files = [];
  for (const entry of entries) {
    if (skipDirs.has(entry.name)) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) files.push(...walk(full));
    else if (entry.isFile() && entry.name.endsWith(".md")) files.push(full);
  }
  return files;
}

function rel(file) {
  return path.relative(root, file).replace(/\\/g, "/");
}

function humanizeSlug(slug) {
  const acronyms = new Map([
    ["gtm", "GTM"],
    ["kpi", "KPI"],
    ["mba", "MBA"],
    ["tam", "TAM"],
    ["sam", "SAM"],
    ["som", "SOM"],
    ["ceo", "CEO"],
    ["crm", "CRM"],
    ["sop", "SOP"],
    ["moc", "MOC"],
    ["phd", "PhD"],
  ]);
  return slug
    .replace(/\.md$/, "")
    .replace(/^\d+[_-]?/, "")
    .replace(/[-_]/g, " ")
    .split(" ")
    .filter(Boolean)
    .map((part) => {
      const lower = part.toLowerCase();
      if (acronyms.has(lower)) return acronyms.get(lower);
      return lower.charAt(0).toUpperCase() + lower.slice(1);
    })
    .join(" ");
}

function folderKey(relPath) {
  const dir = path.posix.dirname(relPath);
  const parts = dir.split("/");
  if (dir === ".") return "";
  if (dir.startsWith("99_research/00_source_library/")) {
    return parts.slice(0, 3).join("/");
  }
  if (dir.startsWith("99_research/00_source_library")) {
    return "99_research/00_source_library";
  }
  return parts[0];
}

function noteType(relPath) {
  const base = path.posix.basename(relPath);
  if (base === "README.md") return "moc";
  if (relPath.startsWith("00_executive/")) return "executive-note";
  if (relPath.startsWith("10_business_plan/")) return "business-plan-note";
  if (relPath.startsWith("local_site/")) return "backend-note";
  if (relPath.startsWith("98_prompts/")) return "prompt";
  if (relPath.startsWith("97_archive/")) return "archive-note";
  if (relPath.startsWith("99_research/00_source_library/book_briefs/")) return "book-brief";
  if (relPath.startsWith("99_research/00_source_library/deck_briefs/")) return "deck-brief";
  if (relPath.startsWith("99_research/00_source_library/client_sources/")) return "client-source";
  if (relPath.startsWith("99_research/00_source_library/framework_cards/")) return "framework";
  if (relPath.startsWith("99_research/00_source_library/")) return "source-library";
  if (relPath.startsWith("99_research/")) return "research";
  return "note";
}

function stripFrontmatter(content) {
  if (!content.startsWith("---\n")) return content;
  const end = content.indexOf("\n---\n", 4);
  if (end === -1) return content;
  return content.slice(end + 5);
}

function buildAlias(relPath) {
  const base = path.posix.basename(relPath, ".md");
  if (relPath === "README.md") {
    return "Capoeira Palmares Orlando Workspace";
  }
  if (base === "README") {
    return folderLabels[folderKey(relPath)] || humanizeSlug(path.posix.basename(path.posix.dirname(relPath)));
  }
  return humanizeSlug(base);
}

function buildTags(relPath) {
  const tags = ["vault/capoeira"];
  const folder = folderKey(relPath);
  const type = noteType(relPath);
  if (type === "moc") tags.push(`moc/${folder || "root"}`);
  tags.push(`type/${type}`);
  if (folder) {
    const cleanFolder = folder.split("/").pop().replace(/^\d+_/, "");
    tags.push(`section/${cleanFolder}`);
  } else {
    tags.push("section/root");
  }
  return Array.from(new Set(tags));
}

function buildFrontmatter(relPath, content) {
  const alias = buildAlias(relPath);
  const tags = buildTags(relPath);
  const body = stripFrontmatter(content).replace(/^\s+/, "");
  const frontmatter = [
    "---",
    "aliases:",
    `  - ${alias}`,
    "tags:",
    ...Array.from(new Set(tags)).map((tag) => `  - ${tag}`),
    "---",
    "",
  ].join("\n");
  return frontmatter + body;
}

function buildSummaryText(relPath) {
  const title = buildAlias(relPath);
  const folder = folderKey(relPath);
  const type = noteType(relPath);
  const folderName = folderLabels[folder] || humanizeSlug(folder.split("/").pop() || "workspace");

  switch (type) {
    case "moc":
      return `This map organizes the ${folderName.toLowerCase()} and links the active notes to use in Obsidian.`;
    case "executive-note":
      return `This executive note summarizes the ${title.toLowerCase()} for the Capoeira Palmares Orlando growth system.`;
    case "business-plan-note":
      return `This business-plan chapter defines the ${title.toLowerCase()} portion of the Capoeira Palmares Orlando flagship model.`;
    case "prompt":
      return `This prompt is a reusable instruction set for generating or reviewing ${title.toLowerCase()} work inside the Capoeira workspace.`;
    case "archive-note":
      return `This archived note is kept for continuity, reference, or audit history inside the Capoeira workspace.`;
    case "book-brief":
      return `This brief captures the key ideas from ${title} and how they apply to the Palmares Orlando strategy.`;
    case "deck-brief":
      return `This brief captures the storyline, models, and reusable lessons from ${title} for this project.`;
    case "client-source":
      return `This source card documents a client-specific source and explains how it informs the Palmares Orlando plan.`;
    case "framework":
      return `This framework note defines a reusable model that supports strategy, GTM, pricing, retention, or scale decisions.`;
    case "source-library":
      return `This source-library note helps index, organize, or interpret the evidence base supporting the Capoeira workspace.`;
    case "research":
      return `This research note captures market, curriculum, competitor, or evidence findings used across the Capoeira workspace.`;
    case "backend-note":
      return `This backend note defines part of the local publishing or support system behind the Capoeira workspace.`;
    default:
      return `This note defines the ${title.toLowerCase()} within the ${folderName.toLowerCase()} of the Capoeira Palmares Orlando workspace.`;
  }
}

function buildSummary(relPath, content) {
  if (content.includes("> [!summary]") || content.includes("## Summary")) return content;
  const summary = `> [!summary]\n> ${buildSummaryText(relPath)}\n`;
  const h1Match = content.match(/^# .+$/m);
  if (h1Match) {
    const index = h1Match.index + h1Match[0].length;
    return `${content.slice(0, index)}\n\n${summary}${content.slice(index).replace(/^\n*/, "\n")}`;
  }
  return `${summary}\n${content.replace(/^\n*/, "")}`;
}

function buildRelated(relPath, content) {
  if (content.includes("\n## Related Notes\n")) return content;
  let related = [];
  const folder = folderKey(relPath);
  if (folder && relatedByFolder[folder]) related = relatedByFolder[folder];
  else if (topLevelRelated[relPath]) related = topLevelRelated[relPath];
  else related = ["[[Home]]", "[[01_strategy/README|Strategy MOC]]"];
  const section = `\n## Related Notes\n\n${related.map((item) => `- ${item}`).join("\n")}\n`;
  return content.trimEnd() + section;
}

for (const file of walk(root)) {
  const relPath = rel(file);
  let content = fs.readFileSync(file, "utf8");
  content = buildFrontmatter(relPath, content);
  content = buildSummary(relPath, content);
  content = buildRelated(relPath, content);
  fs.writeFileSync(file, content.endsWith("\n") ? content : `${content}\n`, "utf8");
}

console.log("Obsidian metadata and related-note wiring complete.");
