from pathlib import Path
import csv, hashlib, struct
root=Path(__file__).resolve().parent
games=root/'decorations'/'fighting_instructions'/'games'
rows=list(csv.DictReader((root/'Fighting Game Inventory.csv').open(encoding='utf-8-sig',newline='')))
expected=set()
for row in rows:
    system,rom=row['System'],row['ROM']
    assert system and rom and all(c not in system+rom for c in '/\\:'), (system,rom)
    png=games/system/(rom+'.png');cfg=games/system/(rom+'.cfg')
    assert png.is_file() and cfg.is_file(),(system,rom)
    data=png.read_bytes()
    assert data[:8]==b'\x89PNG\r\n\x1a\n' and len(data)>32, png
    assert hashlib.sha256(data).hexdigest().lower()==row['SHA256'].lower(), png
    expected.update((png,cfg))
actual={p for p in games.rglob('*') if p.is_file()}
assert actual==expected, (len(actual),len(expected))
print(f'Validated {len(rows)} PNG/CFG pairs in {len({r["System"] for r in rows})} systems.')
