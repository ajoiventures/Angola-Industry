import fs from 'node:fs/promises';
import path from 'node:path';
import pdf from 'pdf-parse';

const root = process.cwd();
const configPath = path.join(root, 'scripts', 'source-library.config.json');
const sourceLibraryDir = path.join(root, '99_research', '00_source_library');
const clientSourcesDir = path.join(sourceLibraryDir, 'client_sources');
const bookBriefsDir = path.join(sourceLibraryDir, 'book_briefs');
const deckBriefsDir = path.join(sourceLibraryDir, 'deck_briefs');
const frameworkDir = path.join(sourceLibraryDir, 'framework_cards');

function bulletList(items = []) {
  return items.map((item) => `- ${item}`).join('\n');
}

function slugToFile(slug) {
  return `${slug}.md`;
}

function normalizePath(inputPath) {
  return inputPath.replaceAll('\\', '/');
}

function escapeCell(value) {
  return String(value).replaceAll('|', '\\|');
}

async function ensureDir(dir) {
  await fs.mkdir(dir, { recursive: true });
}

async function readConfig() {
  const raw = await fs.readFile(configPath, 'utf8');
  return JSON.parse(raw);
}

async function extractPdfInfo(pdfPath) {
  try {
    const buffer = await fs.readFile(pdfPath);
    const result = await pdf(buffer);
    const preview = (result.text || '')
      .replace(/\r/g, '')
      .replace(/\n{3,}/g, '\n\n')
      .trim()
      .slice(0, 3000);

    return {
      ok: true,
      pageCount: result.numpages ?? null,
      info: result.info ?? {},
      preview
    };
  } catch (error) {
    return {
      ok: false,
      error: `${error.name}: ${error.message}`
    };
  }
}

async function extractTextFileInfo(filePath) {
  try {
    const text = await fs.readFile(filePath, 'utf8');
    const preview = text
      .replace(/\r/g, '')
      .replace(/\n{3,}/g, '\n\n')
      .trim()
      .slice(0, 3000);

    return {
      ok: true,
      preview
    };
  } catch (error) {
    return {
      ok: false,
      error: `${error.name}: ${error.message}`
    };
  }
}

async function writeClientSourceCards(config) {
  const indexRows = [];

  for (const source of config.clientSources) {
    const fileName = slugToFile(`${source.slug}_source_card`);
    const filePath = path.join(clientSourcesDir, fileName);
    const hasLocalPath = source.pathKey && config[source.pathKey];
    let automationSection = '## Automation Status\n\n- No automated extraction attached to this source.\n';

    if (hasLocalPath) {
      const localPath = config[source.pathKey];
      const ext = path.extname(localPath).toLowerCase();
      const info = ext === '.pdf'
        ? await extractPdfInfo(localPath)
        : await extractTextFileInfo(localPath);

      if (info.ok) {
        const previewFile = path.join(clientSourcesDir, `${source.slug}_extracted_preview.md`);
        const previewHeader = ext === '.pdf'
          ? [`- Pages detected: ${info.pageCount ?? 'unknown'}`]
          : ['- Text source preview generated automatically'];
        const previewBody = [
          `# ${source.title} Extracted Preview`,
          '',
          `- Source path: \`${normalizePath(localPath)}\``,
          ...previewHeader,
          '',
          '## Extracted Preview',
          '',
          info.preview || '_No extractable text found._'
        ].join('\n');
        await fs.writeFile(previewFile, previewBody, 'utf8');

        const automationNotes = [
          '## Automation Status',
          '',
          '- Source ingestion is automated through `npm.cmd run build:sources`.'
        ];
        if (ext === '.pdf') {
          automationNotes.push(`- Pages detected: ${info.pageCount ?? 'unknown'}`);
        }
        automationNotes.push(`- Extracted preview: \`${path.relative(sourceLibraryDir, previewFile).replaceAll('\\', '/') }\``);
        automationSection = automationNotes.join('\n');
      } else {
        automationSection = [
          '## Automation Status',
          '',
          '- Source ingestion attempted automatically.',
          `- Current extraction status: \`${info.error}\``
        ].join('\n');
      }
    }

    const locationBlock = source.urls
      ? ['- URLs:', ...source.urls.map((url) => `  - \`${url}\``)].join('\n')
      : `- Original file path: \`${normalizePath(config[source.pathKey])}\``;

    const body = [
      `# ${source.title} Source Card`,
      '',
      `- Source: \`${source.title}\``,
      `- Type: ${source.type}`,
      `- Owner: ${source.owner}`,
      `- Date accessed: ${source.dateAccessed}`,
      locationBlock,
      '',
      '## Core Idea',
      '',
      source.coreIdea,
      '',
      '## Relevance To Palmares Orlando',
      '',
      bulletList(source.relevance),
      '',
      '## Where Used In Deliverable',
      '',
      bulletList(source.whereUsed),
      '',
      '## Client-Facing Or Internal',
      '',
      bulletList(source.audience),
      '',
      '## Confidence / Caveats',
      '',
      bulletList(source.caveats),
      '',
      automationSection
    ].join('\n');

    await fs.writeFile(filePath, body, 'utf8');
    indexRows.push(`- \`${source.title}\`  \n  type: ${source.type}  \n  file: \`client_sources/${fileName}\`  \n  notes: ${source.type === 'local PDF' ? 'supporting GTM primer' : 'primary client-facing audit source'}`);
  }

  return indexRows;
}

async function writeBookBriefs(config) {
  const rows = [];

  for (const book of config.books) {
    const fileName = slugToFile(book.slug);
    const filePath = path.join(bookBriefsDir, fileName);
    const body = [
      `# ${book.title}`,
      '',
      `- Source: \`${book.title}\``,
      '- Type: book brief',
      '- Date accessed: 2026-04-07',
      `- Reference: \`${book.reference}\``,
      '',
      '## Core Idea',
      '',
      book.coreIdea,
      '',
      '## Key Models',
      '',
      bulletList(book.models),
      '',
      '## Relevance To Palmares Orlando',
      '',
      bulletList(book.relevance),
      '',
      '## Where Used',
      '',
      bulletList(book.whereUsed),
      '',
      '## Caveat',
      '',
      book.caveat
    ].join('\n');

    await fs.writeFile(filePath, body, 'utf8');
    rows.push(`- \`${book.title}\`  \n  file: \`book_briefs/${fileName}\`  \n  role: ${book.models[0]}`);
  }

  return rows;
}

async function writeDeckBriefs(config) {
  const rows = [];

  for (const deck of config.decks) {
    const fileName = slugToFile(deck.slug);
    const filePath = path.join(deckBriefsDir, fileName);
    const body = [
      `# ${deck.title}`,
      '',
      `- Source: \`${deck.title}\``,
      '- Type: firm article / deck brief',
      '- Date accessed: 2026-04-07',
      `- URL: \`${deck.url}\``,
      '',
      '## Core Idea',
      '',
      deck.coreIdea,
      '',
      '## Use Here',
      '',
      deck.useHere
    ].join('\n');

    await fs.writeFile(filePath, body, 'utf8');
    rows.push(`- \`${deck.title}\`  \n  file: \`deck_briefs/${fileName}\`  \n  role: ${deck.useHere}`);
  }

  return rows;
}

async function writeFrameworkCatalog(config) {
  const sections = ['# Framework Catalog', ''];

  for (const [category, frameworks] of Object.entries(config.frameworks)) {
    sections.push(`## ${category}`, '');
    for (const framework of frameworks) {
      sections.push(`### ${framework.name}`, '', framework.use, '');
    }
  }

  await fs.writeFile(path.join(frameworkDir, 'framework_catalog.md'), sections.join('\n'), 'utf8');
}

async function writeSourceIndex(clientRows, bookRows, deckRows) {
  const body = [
    '# Source Index',
    '',
    '## Client Sources',
    '',
    ...clientRows,
    '',
    '## Book Briefs',
    '',
    ...bookRows,
    '',
    '## Deck Briefs',
    '',
    ...deckRows,
    '',
    '## Framework Cards',
    '',
    '- `Framework catalog`  ',
    '  file: `framework_cards/framework_catalog.md`  ',
    '  role: consolidated method library',
    '',
    '## Access Notes',
    '',
    '- Source cards should be the first stop when tracing a recommendation.',
    '- Book briefs should be used for logic and storyline, not as proof of local market facts.',
    '- Deck briefs should be used as benchmark structure, not copied verbatim into the final deliverable.'
  ].join('\n');

  await fs.writeFile(path.join(sourceLibraryDir, 'source_index.md'), body, 'utf8');
}

async function main() {
  await ensureDir(clientSourcesDir);
  await ensureDir(bookBriefsDir);
  await ensureDir(deckBriefsDir);
  await ensureDir(frameworkDir);

  const config = await readConfig();
  const clientRows = await writeClientSourceCards(config);
  const bookRows = await writeBookBriefs(config);
  const deckRows = await writeDeckBriefs(config);
  await writeFrameworkCatalog(config);
  await writeSourceIndex(clientRows, bookRows, deckRows);

  console.log('Source library build complete.');
}

await main();
