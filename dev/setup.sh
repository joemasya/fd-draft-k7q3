#!/bin/bash
# Ставит всё для проверок. В облачном Claude Code запускается сам при старте чата (.claude/settings.json),
# браузеры качаются в фоне. Руками: ./dev/setup.sh — поставить и дождаться, ./dev/setup.sh status — что готово.
[ "$1" = hook ] && [ "$CLAUDE_CODE_REMOTE" != true ] && exit 0
cd "$(dirname "$0")" || exit 1
LOG=/tmp/fd-setup.log; PW=1.63.0
have(){ python3 - "$1" 2>/dev/null <<'PY'
import sys, os
from playwright.sync_api import sync_playwright
with sync_playwright() as p: sys.exit(not os.path.exists(getattr(p, sys.argv[1]).executable_path))
PY
}
status(){
  [ -d node_modules/jsdom ] && echo "✓ быстрые проверки (jsdom)" || echo "✗ jsdom: (cd dev && npm i)"
  for b in webkit chromium; do have $b && echo "✓ браузер $b" || echo "✗ браузер $b"; done
  git rev-parse -q --verify 739505b^{commit} >/dev/null && echo "✓ история git (старые сохранения)" || echo "✗ история git: git fetch --unshallow"
  if grep -qiE "ENOTFOUND|403|not allowed|Failed to download|Download failure" $LOG 2>/dev/null && ! have webkit; then
    echo "Браузеры не скачались: у окружения нет доступа к cdn.playwright.dev. Предложить владельцу карточку с изменением окружения: Network access — Limited, Allow package managers включён, в Allowed domains добавить cdn.playwright.dev. После этого ./dev/setup.sh"; fi; }
browsers(){ have webkit && have chromium && return 0; python3 -m playwright install --with-deps webkit chromium; }
[ "$1" = status ] && { status; exit 0; }
{ [ "$(git rev-parse --is-shallow-repository)" = true ] && git fetch -q --unshallow
  [ -d node_modules/jsdom ] || npm i --silent --no-package-lock --no-audit --no-fund
  python3 -c "import playwright" || pip install -q --break-system-packages playwright==$PW; } >$LOG 2>&1 </dev/null
if [ "$1" = hook ]; then
  export -f have browsers; setsid nohup bash -c 'browsers; echo "[готово: $?]"' >>$LOG 2>&1 </dev/null &
  echo "Проверки игры настраиваются: браузеры ставятся в фоне 1–3 минуты. Перед ./dev/check.sh посмотреть ./dev/setup.sh status."
else browsers >>$LOG 2>&1; status; fi
exit 0
