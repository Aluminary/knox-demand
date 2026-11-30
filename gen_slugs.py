import os, glob
os.chdir('C:/Users/Nathans first comput/knox')
html_files = glob.glob('*.html')
slugs = [os.path.splitext(f)[0] for f in html_files if f.endswith('.html')]
slugs.sort()
with open('all_slugs.txt','w') as f:
    f.write('\n'.join(slugs))
print("wrote", len(slugs), "slugs")
