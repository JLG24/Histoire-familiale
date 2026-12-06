find . -maxdepth 1 -type f -iname '*.jpg' \
  ! -path '../miniatures/*' -print0 |
while IFS= read -r -d '' f; do
  nom="${f#./}"
  sips -Z 600 -s format jpeg -s formatOptions 60 \
    "$f" --out "../miniatures/$nom" >/dev/null
done