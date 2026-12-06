import re, glob, json, os

entries = {}
for f in sorted(glob.glob('raw/OPS/ch*.xhtml')):
    html = open(f, encoding='utf-8').read()
    # split into sections by title4 blocks
    # find each title-p (headword) and following p.p paragraphs until next title
    parts = re.split(r'<div class="title4">', html)
    for part in parts[1:]:
        m = re.search(r'<p class="title-p">(.*?)</p>', part, re.S)
        if not m: continue
        word = re.sub(r'<[^>]+>', '', m.group(1))
        word = re.sub(r'\s+', ' ', word).strip()
        if not word: continue
        # interpretation = all p.p after headword up to end of this part
        after = part[m.end():]
        paras = re.findall(r'<p class="p">(.*?)</p>', after, re.S)
        text = ' '.join(re.sub(r'<[^>]+>', '', p) for p in paras)
        text = re.sub(r'\s+', ' ', text).strip()
        if word and text:
            entries[word] = text

# write full json
out = [{"w": w, "t": t} for w, t in entries.items()]
with open('/home/claude/sonnik.json', 'w', encoding='utf-8') as fh:
    json.dump(out, fh, ensure_ascii=False)

print("entries:", len(out))
print("json size KB:", round(os.path.getsize('/home/claude/sonnik.json')/1024,1))
# sample multiword keywords
mw = [e['w'] for e in out if ' ' in e['w']]
print("multiword count:", len(mw))
print("sample multiword:", mw[:8])
print("avg text len:", round(sum(len(e['t']) for e in out)/len(out)))
