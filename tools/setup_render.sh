#!/usr/bin/env bash
# Source the resulting env.sh in a fresh shell before running the browser suites.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
target=$(realpath -m "${1:-$HOME/.cache/urun-render-149}")
[[ "$target/" != "$root/"* ]] || { echo 'Depo dışında bir dizin seç.' >&2; exit 2; }
[[ "$(uname -sm)" == 'Linux x86_64' ]] || { echo 'Referans platform Linux x86_64.' >&2; exit 2; }
mkdir -p "$target/bin" "$target/tmp"
py=$(command -v python3)
if ! "$py" -c "import playwright, PIL, importlib.metadata as m; assert m.version('playwright')=='1.62.0' and PIL.__version__=='13.0.0'" 2>/dev/null; then
    python3 -m venv "$target/venv"
    py="$target/venv/bin/python3"
    "$py" -m pip install 'playwright==1.62.0' 'Pillow==13.0.0'
fi
cd "$target"
node -e 'let [m,n]=process.versions.node.split(".").map(Number); if(!(m>=24 || (m===22 && n>=17))) process.exit(1)'
npm install --no-fund --no-audit --ignore-scripts --save-exact @sparticuz/chromium@149.0.0
browser=$(TMPDIR="$target/tmp" node --input-type=module -e 'import chromium from "@sparticuz/chromium"; console.log(await chromium.executablePath())')
test -x "$browser"
printf 'export CHROMIUM_PATH=%q\nexport PATH=%q:$PATH\n' "$browser" "$(dirname "$py")" > env.sh
source env.sh
if [[ ${2:-reference} != behavior ]]; then "$py" -B "$root/tools/visuals.py" --profile; fi
printf 'source %q\n' "$target/env.sh"
