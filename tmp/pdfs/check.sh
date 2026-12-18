set -e
P=~/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python
$P tmp/pdfs/make.py
for f in output/pdf/VWL-*.pdf; do pdftoppm -scale-to 370 -png "$f" "tmp/pdfs/$(basename "$f")"; done
$P - <<'PY'
from PIL import Image
import glob
im=Image.new('RGB',(1320,740),'white')
for i,p in enumerate(sorted(glob.glob('tmp/pdfs/*.pdf-*.png'))):im.paste(Image.open(p),(264*(i%5),370*(i//5)))
im.save('tmp/pdfs/check.png')
PY
