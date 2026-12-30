"""Докачивает 4 CSS-файла, которые первый скрипт сохранил повреждёнными. Запуск: python fix_css.py"""
import gzip, pathlib, urllib.request
for name in ('tilda-grid-3.0.min.css','tilda-popup-1.1.min.css','tilda-animation-2.0.min.css','fonts-tildasans.css'):
    data = urllib.request.urlopen(urllib.request.Request('https://static.tildacdn.com/css/'+name, headers={'User-Agent':'Mozilla/5.0'}), timeout=60).read()
    if data[:2] == b'\x1f\x8b': data = gzip.decompress(data)
    (pathlib.Path(__file__).parent/'assets/static.tildacdn.com/css'/name).write_bytes(data)
    print('OK', name)
