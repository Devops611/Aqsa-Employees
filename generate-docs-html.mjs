import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const baseStyle = `
  :root {
    --bg: #0f172a;
    --card: #1e293b;
    --text: #f8fafc;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --accent-hover: #0284c7;
    --border: #334155;
    --gold: #fbbf24;
    --code-bg: #0b1120;
    --success: #34d399;
  }
  @media (prefers-color-scheme: light) {
    :root {
      --bg: #f8fafc;
      --card: #ffffff;
      --text: #0f172a;
      --muted: #64748b;
      --accent: #0284c7;
      --accent-hover: #0369a1;
      --border: #e2e8f0;
      --gold: #d97706;
      --code-bg: #f1f5f9;
      --success: #059669;
    }
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    background-color: var(--bg);
    color: var(--text);
    line-height: 1.65;
    padding: 2rem 1rem;
  }
  .container {
    max-width: 900px;
    margin: 0 auto;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 2.5rem;
    box-shadow: 0 10px 25px rgba(0,0,0,0.1);
  }
  header {
    border-bottom: 2px solid var(--border);
    padding-bottom: 1.5rem;
    margin-bottom: 2rem;
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    flex-wrap: wrap;
    gap: 1rem;
  }
  .badge {
    display: inline-block;
    padding: 0.25rem 0.75rem;
    font-size: 0.8rem;
    font-weight: 600;
    border-radius: 9999px;
    background: var(--gold);
    color: #000;
    text-transform: uppercase;
    letter-spacing: 0.05em;
  }
  .btn-group {
    display: flex;
    gap: 0.75rem;
    flex-wrap: wrap;
  }
  .btn {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.5rem 1rem;
    font-size: 0.875rem;
    font-weight: 500;
    border-radius: 6px;
    text-decoration: none;
    cursor: pointer;
    border: none;
    transition: all 0.2s;
  }
  .btn-primary { background: var(--accent); color: #fff; }
  .btn-primary:hover { background: var(--accent-hover); }
  .btn-outline { background: transparent; border: 1px solid var(--border); color: var(--text); }
  .btn-outline:hover { background: var(--code-bg); }
  h1 { font-size: 2.2rem; color: var(--text); margin-bottom: 0.5rem; line-height: 1.2; }
  h2 { font-size: 1.5rem; color: var(--accent); margin: 2rem 0 1rem; border-bottom: 1px solid var(--border); padding-bottom: 0.4rem; }
  h3 { font-size: 1.2rem; color: var(--gold); margin: 1.5rem 0 0.75rem; }
  p, ul, ol { margin-bottom: 1rem; color: var(--text); }
  ul, ol { padding-left: 1.75rem; }
  li { margin-bottom: 0.35rem; }
  table { width: 100%; border-collapse: collapse; margin: 1.5rem 0; font-size: 0.95rem; }
  th, td { padding: 0.75rem 1rem; border: 1px solid var(--border); text-align: left; }
  th { background: var(--code-bg); color: var(--accent); font-weight: 600; }
  tr:nth-child(even) { background: rgba(125,125,125,0.03); }
  pre, code { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }
  code { background: var(--code-bg); padding: 0.2rem 0.4rem; border-radius: 4px; font-size: 0.88em; color: var(--accent); }
  pre { background: var(--code-bg); padding: 1rem; border-radius: 8px; overflow-x: auto; margin: 1.25rem 0; border: 1px solid var(--border); }
  pre code { background: none; padding: 0; color: inherit; }
  blockquote { border-left: 4px solid var(--accent); padding-left: 1rem; color: var(--muted); margin: 1.25rem 0; font-style: italic; }
  hr { border: 0; border-top: 1px solid var(--border); margin: 2rem 0; }
  @media print {
    body { background: white; color: black; padding: 0; }
    .container { border: none; box-shadow: none; max-width: 100%; padding: 0; }
    .btn-group, .no-print { display: none !important; }
    h2 { border-color: #ccc; color: #0284c7; }
    th { background: #f0f0f0; color: black; }
    td, th { border-color: #ddd; }
  }
`;

function markdownToHtml(md) {
  let lines = md.split('\\n');
  let html = [];
  let inCode = false;
  let codeLang = '';
  let inTable = false;
  let inList = false;
  let listType = '';

  for (let i = 0; i < lines.length; i++) {
    let line = lines[i];

    // Code block toggle
    if (line.startsWith('```')) {
      if (!inCode) {
        inCode = true;
        codeLang = line.slice(3).trim();
        html.push(`<pre><code class="language-\${codeLang}">`);
      } else {
        inCode = false;
        html.push('</code></pre>');
      }
      continue;
    }
    if (inCode) {
      html.push(line.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'));
      continue;
    }

    // Tables
    if (line.trim().startsWith('|') && line.trim().endsWith('|')) {
      let cells = line.split('|').slice(1, -1).map(c => c.trim());
      if (cells.every(c => /^:?-+:?$/.test(c))) {
        continue; // delimiter row
      }
      if (!inTable) {
        inTable = true;
        html.push('<table><thead><tr>');
        cells.forEach(c => html.push(`<th>\${formatInline(c)}</th>`));
        html.push('</tr></thead><tbody>');
      } else {
        html.push('<tr>');
        cells.forEach(c => html.push(`<td>\${formatInline(c)}</td>`));
        html.push('</tr>');
      }
      continue;
    } else if (inTable) {
      inTable = false;
      html.push('</tbody></table>');
    }

    // Headers
    if (line.startsWith('# ')) {
      html.push(`<h1>\${formatInline(line.slice(2))}</h1>`);
      continue;
    }
    if (line.startsWith('## ')) {
      html.push(`<h2>\${formatInline(line.slice(3))}</h2>`);
      continue;
    }
    if (line.startsWith('### ')) {
      html.push(`<h3>\${formatInline(line.slice(4))}</h3>`);
      continue;
    }
    if (line.startsWith('#### ')) {
      html.push(`<h4>\${formatInline(line.slice(5))}</h4>`);
      continue;
    }

    // Lists
    if (/^[*-] /.test(line)) {
      if (!inList) { inList = true; listType = 'ul'; html.push('<ul>'); }
      html.push(`<li>\${formatInline(line.replace(/^[*-] /, ''))}</li>`);
      continue;
    } else if (/^\\d+\\. /.test(line)) {
      if (!inList) { inList = true; listType = 'ol'; html.push('<ol>'); }
      html.push(`<li>\${formatInline(line.replace(/^\\d+\\. /, ''))}</li>`);
      continue;
    } else if (inList) {
      inList = false;
      html.push(`</\${listType}>`);
    }

    // Horizontal rule
    if (/^---+$/.test(line.trim())) {
      html.push('<hr>');
      continue;
    }

    // Empty line
    if (!line.trim()) {
      continue;
    }

    // Paragraph
    html.push(`<p>\${formatInline(line)}</p>`);
  }
  if (inTable) html.push('</tbody></table>');
  if (inList) html.push(`</\${listType}>`);

  return html.join('\\n');
}

function formatInline(str) {
  return str
    .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
    .replace(/\*([^*]+)\*/g, '<em>$1</em>')
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
}

function generateHtmlPage(title, mdContent, mdFilename) {
  const contentHtml = markdownToHtml(mdContent);
  return `<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>\${title} | AL AQSA QATAR Documentation</title>
  <style>\${baseStyle}</style>
  <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
  <script>
    document.addEventListener("DOMContentLoaded", () => {
      if (window.mermaid) {
        document.querySelectorAll('pre code.language-mermaid').forEach(el => {
          const pre = el.parentElement;
          const container = document.createElement('div');
          container.className = 'mermaid';
          container.textContent = el.textContent;
          pre.replaceWith(container);
        });
        mermaid.initialize({ startOnLoad: true, theme: 'dark' });
      }
    });
  </script>
</head>
<body>
  <div class="container">
    <header>
      <div>
        <span class="badge">Official Documentation</span>
        <h1 style="margin-top:0.5rem; font-size:1.8rem;">\${title}</h1>
      </div>
      <div class="btn-group no-print">
        <a class="btn btn-primary" href="/docs/\${mdFilename}" download>📥 Download Markdown (.md)</a>
        <button class="btn btn-outline" onclick="window.print()">🖨️ Print / Save as PDF</button>
        <a class="btn btn-outline" href="/docs/">📚 Docs Hub</a>
      </div>
    </header>
    <main>
      \${contentHtml}
    </main>
    <footer style="margin-top: 3rem; padding-top: 1.5rem; border-top: 1px solid var(--border); text-align: center; color: var(--muted); font-size: 0.85rem;">
      <p>AL AQSA QATAR Logistics & Workforce Solutions &bull; Confidential & Proprietary</p>
    </footer>
  </div>
</body>
</html>`;
}

// Read markdown files
const prdMd = readFileSync('docs/PRD.md', 'utf8');
const sddMd = readFileSync('docs/SYSTEM_DESIGN.md', 'utf8');

// Generate HTML files
writeFileSync('docs/PRD.html', generateHtmlPage('Product Requirements Document (PRD)', prdMd, 'PRD.md'));
writeFileSync('docs/SYSTEM_DESIGN.html', generateHtmlPage('System Design Document (SDD)', sddMd, 'SYSTEM_DESIGN.md'));

console.log('Successfully generated PRD.html and SYSTEM_DESIGN.html');
