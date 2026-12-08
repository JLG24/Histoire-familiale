
import os
import json
import re

# --------------------------------------------------
# CHEMINS (conservés depuis le script original)
# --------------------------------------------------

PHOTOS_DIR = "../ancetres/photos/mini"
OUTPUT_FILE = "../ancetres/photos/data/photos.js"

photos = []
erreurs = 0

# --------------------------------------------------
# VERIFICATION DU DOSSIER SOURCE
# --------------------------------------------------

if not os.path.isdir(PHOTOS_DIR):
    print(f"ERREUR : dossier introuvable : {PHOTOS_DIR}")
    raise SystemExit(1)

fichiers = sorted(os.listdir(PHOTOS_DIR))

# Ne conserver que les images
fichiers = [
    f for f in fichiers
    if f.lower().endswith((".jpg", ".jpeg", ".png"))
]

if not fichiers:
    print("Aucune photo trouvée dans le dossier.")
    
# --------------------------------------------------
# TRAITEMENT DES PHOTOS
# --------------------------------------------------

for filename in fichiers:

    name_without_ext = os.path.splitext(filename)[0]

    # Séparer la date du reste
    parts = name_without_ext.split("_", 1)

    if len(parts) < 2 or not parts[0] or not parts[1]:
        print(f"ATTENTION : nom incorrect : {filename}")
        erreurs += 1
        continue

    date = parts[0]
    reste = parts[1]

    # Extraction des personnes
    match = re.search(r"_p(\d+(?:-p?\d+)*)$", reste)

    if match:
        persons_str = match.group(1)
        personnes = [
            int(p) for p in re.findall(r"\d+", persons_str)
        ]
        reste = reste[:match.start()]

    else:
        personnes = []

        # Un suffixe _p mal formé est signalé
        if re.search(r"_p", reste):
            print(f"ATTENTION : identifiants incorrects : {filename}")
            erreurs += 1
            continue

    # Nettoyage du titre
    titre = reste.replace("_", " ").strip()
    titre = titre.replace("=", ":")
    titre = titre[0].upper() + titre[1:] if titre else ""

    if not titre:
        print(f"ATTENTION : titre manquant : {filename}")
        erreurs += 1
        continue

    # Construction de l'objet photo
    photos.append({
        "file": filename,
        "titre": titre,
        "date": date,
        "personnes": personnes
    })

    print(f"Traitement : {filename}")

# --------------------------------------------------
# GENERATION DE PHOTOS.JS
# --------------------------------------------------

os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write("const photos = ")
    json.dump(photos, f, indent=2, ensure_ascii=False)
    f.write(";")

# --------------------------------------------------
# BILAN
# --------------------------------------------------

print("\n----------------------------------")
print("GENERATION DE PHOTOS.JS TERMINEE")
print("----------------------------------")
print(f"Photos enregistrées : {len(photos)}")
print(f"Fichiers ignorés    : {erreurs}")
print(f"Fichier généré      : {OUTPUT_FILE}")
print("----------------------------------")
