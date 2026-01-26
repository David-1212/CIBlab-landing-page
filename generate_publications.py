from scholarly import scholarly
import json
import time

students = {
    "omar": "uHG4WpAAAAAJ",
    "octavio": "kJq0xtUAAAAJ",
    "salvador": "G-GXb7oAAAAJ",
    "jorge": "bX344o8AAAAJ",
    "fernando": "yabiCf8AAAAJ",
    "primitivo": "rNlryGoAAAAJ",
    "erik": "V8BEdgcAAAAJ",
    "fausto": "HYG2wK4AAAAJ",
    "luque": "DNmKviEAAAAJ",
    "marco": "7fH_0XQAAAAJ",
    "dani": "acEnwRgAAAAJ",

    

    
}

all_data = {}

for key, user_id in students.items():
    print(f"\n📚 Fetching FULL profile for {key}...")

    author = scholarly.search_author_id(user_id)
    author = scholarly.fill(author)

    profile_data = {
        "name": author.get("name", ""),
        "affiliation": author.get("affiliation", ""),
        "interests": author.get("interests", []),
        "total_citations": author.get("citedby", 0),
        "h_index": author.get("hindex", 0),
        "i10_index": author.get("i10index", 0),
        "scholar_url": f"https://scholar.google.com/citations?user={user_id}",
        "photo": author.get("url_picture", "")
    }

    publications = []

    for pub in author.get("publications", []):
        try:
            pub_filled = scholarly.fill(pub)

            publications.append({
                "title": pub_filled["bib"].get("title", ""),
                "authors": pub_filled["bib"].get("author", ""),
                "year": pub_filled["bib"].get("pub_year", ""),
                "venue": pub_filled["bib"].get("venue", ""),
                "citations": pub_filled.get("num_citations", 0),
                "link": pub_filled.get("pub_url", "")
            })

            time.sleep(1)

        except Exception as e:
            print(f"⚠️ Error loading publication: {e}")

    all_data[key] = {
        "profile": profile_data,
        "publications": publications
    }

print("\n💾 Saving publications.json ...")
with open("publications.json", "w", encoding="utf-8") as f:
    json.dump(all_data, f, ensure_ascii=False, indent=2)

print("✅ DONE: All publications retrieved")
