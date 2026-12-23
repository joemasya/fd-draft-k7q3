#!/bin/bash
# Все проверки. ./dev/check.sh — быстрые (~3 мин), ./dev/check.sh full — полные (~20 мин)
# Всё нужное ставит ./dev/setup.sh (в облачном Claude Code он запускается сам)
cd "$(dirname "$0")" || exit 1
S=$(./setup.sh status); if grep -q "✗" <<<"$S"; then echo "$S"; echo "Не всё установлено: ./dev/setup.sh"; exit 2; fi
T=tests; bad=0; export PYTHONDONTWRITEBYTECODE=1
LIM=""; command -v timeout >/dev/null && LIM="timeout 420"
run(){ # название, что не должно встретиться, что должно встретиться, команда…
  local n="$1" no="$2" yes="$3" o c s=$SECONDS re=""; shift 3
  for try in 1 2 3; do o=$($LIM "$@" 2>&1); c=$?
    # Падение самого браузера (Linux-сборка WebKit роняет свой ThreadedCompositor) — перезапуск, и об этом написано в строке
    if [ $c -eq 124 ] || grep -q "TargetClosedError" <<<"$o"; then re="$re, браузер упал или завис: попытка $try"; else break; fi; done
  if [ $c -ne 0 ] || { [ -n "$no" ] && grep -qE "$no" <<<"$o"; } || { [ -n "$yes" ] && ! grep -qE "$yes" <<<"$o"; }; then bad=1; echo "✗ $n$re"; tail -25 <<<"$o" | cut -c1-400; else echo "✓ $n ($((SECONDS-s)) c$re)"; fi; }
run "сборка"                     ""                    "кэш fd-"      python3 build.py
run "экраны и правила, 2–7 чел." "FAIL "               "FAILS 0"      node $T/ui.js
run "статистика матчей"          '"bad":[1-9]'         '"bad":0'      node $T/sim.js
run "честность расчёта"          "НЕЧЕСТНО"            "ЧЕСТНО"       node $T/fair.js
run "движок матча"               ""                    "BAD 0 "       node $T/engine.js 30
run "авторы голов на поле"      "НЕ СХОДИТСЯ"         "сходятся"     node $T/goals.js 40
run "борьба и длина матча"      "ВЯЛО"                "живо"         node $T/fight.js 35
run "случайные нажатия, Safari"  "ANIM_ERR"            "errors \[\] bad \[\]" python3 $T/monkey.py webkit 90 $RANDOM
run "экран матча, гол, повтор"   "ПЛОХО|Traceback"     "всё ok"       env FD_ENGINE=webkit python3 $T/live.py
run "рейтинг и сохранения"        "ПЛОХО"               "всё ок"       node $T/safe.js
run "двойные касания везде"       "ПЛОХО|Traceback"     "всё ок"       env FD_ENGINE=webkit python3 $T/dbl.py
run "офлайн"                     "ПЛОХО|Traceback"     "всё ок"       python3 $T/offline.py
if [ "$1" = full ]; then
  run "прыжки карточек, Safari"  "Traceback"           "ok"           env FD_ENGINE=webkit python3 $T/jump.py
  run "порядок списка матчей"    "Traceback"           "7 11 всё ok"  env FD_ENGINE=webkit python3 $T/order2.py
  run "двойные касания"          "'(другой|мимо)': [1-9]" "тот же"    env FD_ENGINE=webkit python3 $T/tap.py
  run "сохранения v3.1"          "Traceback"           "7 sim11full OK" env FD_ENGINE=webkit python3 $T/old.py
  run "пропуск до финала"        "Traceback"           "done "        env FD_ENGINE=webkit python3 $T/flow.py
  for g in "2 390 844" "4 375 667" "7 1280 800"; do run "полная партия, Safari: $g" "Traceback" "ошибки \{'err': \[\], 'supa': 0\}" env FD_ENGINE=webkit python3 $T/full.py $g; done
  run "полная партия, Chrome: 5 390 844" "Traceback" "ошибки \{'err': \[\], 'supa': 0\}" env FD_ENGINE=chromium python3 $T/full.py 5 390 844
  for e in webkit chromium; do echo "— слипшиеся надписи, $e (смотреть глазами; текст под открытой шторкой или закреплённой кнопкой — не ошибка):"; python3 $T/overlap.py $e | cut -c1-300; done
fi
[ $bad = 0 ] && echo "ВСЁ ЧИСТО" || echo "ЕСТЬ ПРОБЛЕМЫ"; exit $bad
