
#!/bin/bash

# Se placer dans le dossier du script
cd "$(dirname "$0")" || exit 1

echo "=================================="
echo "  CREATION DES MINIATURES PHOTOS"
echo "=================================="

# Créer le dossier mini s'il n'existe pas
mkdir -p "../mini"

compteur=0

# Parcourir les photos JPG
find . -maxdepth 1 -type f -iname '*.jpg' -print0 |
while IFS= read -r -d '' f; do

    nom="${f#./}"

    echo "Traitement : $nom"

    if sips -Z 600 -s format jpeg -s formatOptions 60 \
        "$f" --out "../mini/$nom" >/dev/null; then
        echo "  OK"
    else
        echo "  ERREUR"
    fi

done

echo "=================================="
echo "Traitement terminé."
echo "=================================="

read -p "Appuyer sur Entrée pour fermer..."
