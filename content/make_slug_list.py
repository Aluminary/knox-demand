import os

os.makedirs("content/pages", exist_ok=True)

with open("content/search_index_slugs.txt") as f:
    slugs = [l.strip() for l in f if l.strip()]

with open("content/slugs_list.txt", "w") as f:
    f.write("\n".join(slugs))

print("slugs:", len(slugs))
print("wrote content/slugs_list.txt")
