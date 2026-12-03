import os, re

base = "content"
html_files = []
for dirpath, _, filenames in os.walk(base):
    for fn in filenames:
        if fn.endswith(".html"):
            html_files.append(os.path.join(dirpath, fn))

count = 0
for fp in html_files:
    with open(fp, encoding="utf-8") as f:
        txt = f.read()
    orig = txt

    # 1) Replace external URL stylesheet links -> ../style.css
    txt = re.sub(
        r'<link rel="stylesheet" href="https?://[^"]*\.knox-demand\.pages\.dev[^"]*">',
        '<link rel="stylesheet" href="../style.css">',
        txt,
    )

    # 2) If no stylesheet link and no embedded <style>, inject into <head>
    if '<link rel="stylesheet"' not in txt and '<style' not in txt:
        if '</head>' in txt:
            txt = txt.replace('</head>', '<link rel="stylesheet" href="../style.css">\n</head>', 1)
        else:
            txt = txt.replace('>\n<body>', '>\n<link rel="stylesheet" href="../style.css">\n<body>', 1)

    # 3) Fix stray 'article" /> artifact (mangled tag)
    txt = txt.replace('article" />', '</article>')

    if txt != orig:
        with open(fp, "w", encoding="utf-8") as f:
            f.write(txt)
        count += 1

print("Files modified:", count)
print("Total files processed:", len(html_files))
