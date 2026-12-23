"""Собирает тестовую версию и обновляет имя кэша в sw.js. Запуск: python3 dev/build.py

Результат: /tmp/fd/test/index.html — один файл без внешних зависимостей, рейтинг в общую базу не пишет.
Рядом кладёт старые версии из истории git (/tmp/fd/v30.html, v31.html): на них проверяются старые сохранения."""
import re, base64, hashlib, os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = '/tmp/fd'
OLD = {'v30': '739505b', 'v31': 'c339f8f'}

def p(f): return os.path.join(ROOT, f)
def b64(f): return base64.b64encode(open(p(f), 'rb').read()).decode()

def test_version(s):
    s = re.sub(r'"faces/(f\d+\.webp)"', lambda m: '"data:image/webp;base64,' + b64('faces/' + m[1]) + '"', s)
    s = re.sub(r'"snd/(\w+\.mp3)"', lambda m: '"data:audio/mpeg;base64,' + b64('snd/' + m[1]) + '"', s)
    s = re.sub(r'<link rel="(manifest|apple-touch-icon|icon)"[^>]*>\n', '', s)
    s = s.replace('src="icon-192.png"', 'src="data:image/png;base64,' + b64('icon-192.png') + '"')
    s, n = re.subn(r'<script src="config\.js[^>]*></script>', '<script>window.FD_CONFIG={test:true};</script>', s)
    assert n == 1, 'не найдено подключение config.js: тестовая версия писала бы в настоящий рейтинг'
    return s.replace('<title>Битва составов', '<title>ТЕСТ · Битва составов', 1)

def main():
    os.makedirs(OUT + '/test', exist_ok=True); os.makedirs(OUT + '/shots', exist_ok=True)
    s = open(p('index.html'), encoding='utf8').read()
    h = hashlib.sha1(s.encode()).hexdigest()[:8]
    w = open(p('sw.js'), encoding='utf8').read()
    w, n = re.subn(r"var CACHE='fd-[0-9a-f]+'", "var CACHE='fd-%s'" % h, w, count=1); assert n == 1
    open(p('sw.js'), 'w', encoding='utf8').write(w)
    t = test_version(s); open(OUT + '/test/index.html', 'w', encoding='utf8').write(t)
    for name, sha in OLD.items():
        r = subprocess.run(['git', '-C', ROOT, 'show', sha + ':index.html'], capture_output=True)
        if r.returncode: print('нет', name, '(нужна полная история: git fetch --unshallow)'); continue
        open('%s/%s.html' % (OUT, name), 'w', encoding='utf8').write(test_version(r.stdout.decode()))
    print('кэш fd-' + h, '| версия', re.search(r"\{v:'([\d.]+)'", s)[1], '| тест', OUT + '/test/index.html', len(t.encode()) // 1024, 'КБ')
main()
