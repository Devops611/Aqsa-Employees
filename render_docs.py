import re

base_style = """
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
  }
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  background-color: var(--bg);
  color: var(--text);
  line-height: 1.65;
  padding: 2.5rem 1rem;
}
.container {
  max-width: 920px;
  margin: 0 auto;
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 2.5rem;
  box-shadow: 0 10px 30px rgba(0,0,0,0.15);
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
  font-weight: 700;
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
  padding: 0.55rem 1.1rem;
  font-size: 0.875rem;
  font-weight: 600;
  border-radius: 6px;
  text-decoration: none;
  cursor: pointer;
  border: none;
  transition: all 0.2s;
}
.btn-primary { background: var(--accent); color: #0b1120; }
.btn-primary:hover { background: #7dd3fc; }
.btn-outline { background: transparent; border: 1px solid var(--border); color: var(--text); }
.btn-outline:hover { background: var(--code-bg); }
h1 { font-size: 2.2rem; color: var(--text); margin-bottom: 0.5rem; line-height: 1.25; }
h2 { font-size: 1.5rem; color: var(--accent); margin: 2.2rem 0 1rem; border-bottom: 1px solid var(--border); padding-bottom: 0.4rem; }
h3 { font-size: 1.2rem; color: var(--gold); margin: 1.5rem 0 0.75rem; }
h4 { font-size: 1.05rem; color: var(--text); margin: 1.25rem 0 0.5rem; }
p, ul, ol { margin-bottom: 1rem; }
ul, ol { padding-left: 1.75rem; }
li { margin-bottom: 0.35rem; }
table { width: 100%; border-collapse: collapse; margin: 1.5rem 0; font-size: 0.95rem; }
th, td { padding: 0.75rem 1rem; border: 1px solid var(--border); text-align: left; }
th { background: var(--code-bg); color: var(--accent); font-weight: 600; }
tr:nth-child(even) { background: rgba(125,125,125,0.03); }
pre, code { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }
code { background: var(--code-bg); padding: 0.2rem 0.4rem; border-radius: 4px; font-size: 0.88em; color: var(--accent); }
pre { background: var(--code-bg); padding: 1.25rem; border-radius: 8px; overflow-x: auto; margin: 1.5rem 0; border: 1px solid var(--border); }
pre code { background: none; padding: 0; color: inherit; font-size: 0.9rem; line-height: 1.5; }
.mermaid { background: var(--code-bg); padding: 1.5rem; border-radius: 8px; margin: 1.5rem 0; border: 1px solid var(--border); display: flex; justify-content: center; }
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
"""

def format_inline(text):
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', text)
    return text

def md_to_html(md_text):
    lines = md_text.split('\n')
    output = []
    in_code = False
    code_lang = ''
    code_lines = []
    in_table = False
    in_list = False
    list_tag = 'ul'

    for line in lines:
        if line.startswith('```'):
            if not in_code:
                in_code = True
                code_lang = line[3:].strip()
                code_lines = []
            else:
                in_code = False
                joined_code = '\n'.join(code_lines)
                if code_lang == 'mermaid':
                    output.append(f'<div class="mermaid">\n{joined_code}\n</div>')
                else:
                    escaped = joined_code.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                    output.append(f'<pre><code class="language-{code_lang}">{escaped}</code></pre>')
            continue

        if in_code:
            code_lines.append(line)
            continue

        stripped = line.strip()

        # Table detection
        if stripped.startswith('|') and stripped.endswith('|'):
            cells = [c.strip() for c in stripped.split('|')[1:-1]]
            if all(re.match(r'^:?-+:?$', c) for c in cells):
                continue
            if not in_table:
                in_table = True
                output.append('<table><thead><tr>')
                for c in cells:
                    output.append(f'<th>{format_inline(c)}</th>')
                output.append('</tr></thead><tbody>')
            else:
                output.append('<tr>')
                for c in cells:
                    output.append(f'<td>{format_inline(c)}</td>')
                output.append('</tr>')
            continue
        elif in_table:
            in_table = False
            output.append('</tbody></table>')

        # List detection
        if re.match(r'^[*-]\s', line):
            if not in_list or list_tag != 'ul':
                if in_list: output.append(f'</{list_tag}>')
                in_list = True
                list_tag = 'ul'
                output.append('<ul>')
            item_text = re.sub(r'^[*-]\s+', '', line)
            output.append(f'<li>{format_inline(item_text)}</li>')
            continue
        elif re.match(r'^\d+\.\s', line):
            if not in_list or list_tag != 'ol':
                if in_list: output.append(f'</{list_tag}>')
                in_list = True
                list_tag = 'ol'
                output.append('<ol>')
            item_text = re.sub(r'^\d+\.\s+', '', line)
            output.append(f'<li>{format_inline(item_text)}</li>')
            continue
        elif in_list:
            in_list = False
            output.append(f'</{list_tag}>')

        # Headers
        if line.startswith('# '):
            output.append(f'<h1>{format_inline(line[2:])}</h1>')
            continue
        if line.startswith('## '):
            output.append(f'<h2>{format_inline(line[3:])}</h2>')
            continue
        if line.startswith('### '):
            output.append(f'<h3>{format_inline(line[4:])}</h3>')
            continue
        if line.startswith('#### '):
            output.append(f'<h4>{format_inline(line[5:])}</h4>')
            continue

        # Horizontal rule
        if re.match(r'^---+', stripped):
            output.append('<hr>')
            continue

        if not stripped:
            continue

        output.append(f'<p>{format_inline(line)}</p>')

    if in_table:
        output.append('</tbody></table>')
    if in_list:
        output.append(f'</{list_tag}>')

    return '\n'.join(output)

def render_page(title, md_file, out_file):
    with open(md_file, 'r', encoding='utf-8') as f:
        md_text = f.read()

    body_html = md_to_html(md_text)
    md_name = md_file.split('/')[-1]

    full_html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | AL AQSA QATAR Documentation</title>
  <style>{base_style}</style>
  <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
  <script>
    document.addEventListener("DOMContentLoaded", () => {{
      if (window.mermaid) {{
        mermaid.initialize({{ startOnLoad: true, theme: 'dark' }});
      }}
    }});
  </script>
</head>
<body>
  <div class="container">
    <header>
      <div>
        <span class="badge">Official Documentation</span>
        <h1 style="margin-top:0.5rem; font-size:1.8rem;">{title}</h1>
      </div>
      <div class="btn-group no-print">
        <a class="btn btn-primary" href="/docs/{md_name}" download>📥 Download Markdown (.md)</a>
        <button class="btn btn-outline" onclick="window.print()">🖨️ Print / Save as PDF</button>
        <a class="btn btn-outline" href="/docs/">📚 Docs Hub</a>
      </div>
    </header>
    <main>
      {body_html}
    </main>
    <footer style="margin-top: 3rem; padding-top: 1.5rem; border-top: 1px solid var(--border); text-align: center; color: var(--muted); font-size: 0.85rem;">
      <p>AL AQSA QATAR Logistics & Workforce Solutions &bull; Confidential & Proprietary</p>
    </footer>
  </div>
</body>
</html>"""
    with open(out_file, 'w', encoding='utf-8') as f:
        f.write(full_html)
    print(f"Rendered {out_file} successfully.")

render_page("Product Requirements Document (PRD)", "docs/PRD.md", "docs/PRD.html")
render_page("System Design Document (SDD)", "docs/SYSTEM_DESIGN.md", "docs/SYSTEM_DESIGN.html")
