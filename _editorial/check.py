"""Run from the repository root with Python 3. Outputs published posts only."""
import csv, re, sys
from pathlib import Path

categories = ['Originality','Investigative depth','Source discipline','Technical accuracy',
              'Legal precision','Narrative pacing','General accessibility','Gothic atmosphere',
              'Dark humor','Independent reporting','Opening','Ending']

def inventory():
    for file in sorted(Path('_posts').glob('*.md'), reverse=True):
        _, header, body = file.read_text().split('---\n', 2)
        fields = dict(re.findall(r'^([\w-]+):[ \t]*(.*)$', header, re.M))
        if fields.get('published','').strip().lower() == 'false':
            continue
        tags = fields.get('tags','')
        kind = 'Field note' if 'field-notes' in tags else 'Writeup' if 'writeup' in tags else 'Brief' if re.search(r"\btil\b",tags) else 'Feature'
        missing = [key for key in ('title','subtitle','date','description','tags') if not fields.get(key)]
        image = fields.get('image','/assets/og/default.png').strip('"\'').split('?')[0]
        if image.startswith('/') and not Path(image[1:]).is_file(): missing.append('image file')
        body = re.sub(r'<(style|script)\b.*?</\1>', '', body, flags=re.S|re.I)
        destinations = set(re.findall(r'https?://[^\s>)"]+', body))
        body = re.sub(r'^\[[^]\n]*\]:[^\n]*', '', body, flags=re.M)
        blocks = list(re.finditer(r'^```[^\n]*\n.*?^```[ \t]*$|<pre\b.*?</pre>',body,re.M|re.S))
        prose = body
        for block in reversed(blocks):
            prose = prose[:block.start()]+'\n\n'+prose[block.end():]
        prose = re.sub(r'<[^>]*>|\]\([^)]*\)|https?://\S+',' ',prose)
        paragraphs = [p for p in re.split(r'\n\s*\n',prose.strip()) if p and not p.startswith(('#','|','- ','* '))]
        lengths = [len(p.split()) for p in paragraphs]
        first = bool(blocks and len(body[:blocks[0].start()].split()) < 220 and re.match(r'<pre|```(text|plaintext|ascii)?\s',blocks[0][0]))
        last = bool(blocks and (len(body[blocks[-1].end():].split()) < 150 or re.search(r'\bEOF\b|NO CARRIER',blocks[-1][0],re.I)) and re.match(r'<pre|```(text|plaintext|ascii)?\s',blocks[-1][0]) and (not first or len(blocks)>1))
        automatic = kind in ('Field note','Brief') and fields.get('custom_frame') != 'true'
        yield {'Frame':'Layout' if automatic else 'Author','File':file.name,'Format':kind,'Metadata gaps':', '.join(missing),'Preview':'Custom' if 'image' in fields else 'Default',
               'Intro candidate':int(automatic or first),'Outro candidate':int(automatic or last),'Prose words':sum(lengths),
               'Paragraphs over 100':sum(x>100 for x in lengths),'Sections':len(re.findall(r'^(?:##+ |<h[2-6]\b)',body,re.M)),
               'Link destinations':len(destinations),
               'Blocks':len(blocks)}

if __name__ == '__main__':
    rows = list(inventory())
    writer = csv.DictWriter(sys.stdout, [*rows[0],*categories])
    writer.writeheader()
    writer.writerows(rows)
