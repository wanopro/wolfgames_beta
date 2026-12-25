"""🗣️ 회화 발음 표기 생성 (cwd = 저장소)
원본: tools/pron/<읽는 사람 언어>_<현지어>.txt 또는 tools/pron/<현지어>.txt(= 한국어 읽는 사람용, 한글 발음) — 한 줄에 한 문장, phrases 순서 그대로 95줄
→ web/pron.js, app/.../i18n/Pron.kt
"""
import json, os, re
D = 'tools/pron'; LANGS = ['ko', 'en', 'ja', 'zh', 'th', 'vi']
P = {}
for f in sorted(os.listdir(D)):
    m = re.fullmatch(r'(?:(\w\w)_)?(\w\w)\.txt', f)
    if not m: continue
    reader, target = m.group(1) or 'ko', m.group(2)
    lines = open(os.path.join(D, f), encoding='utf-8').read().rstrip('\n').split('\n')
    assert len(lines) == 95, (f, len(lines))
    P.setdefault(reader, {})[target] = lines
open('web/pron.js', 'w', encoding='utf-8').write('// 자동 생성: tools/gen_pron.py — 회화 발음 표기 PRON[읽는 사람 언어][현지어] = 문장별 발음\nexport const PRON = ' + json.dumps(P, ensure_ascii=False, indent=0) + ';\n')
kq = lambda v: json.dumps(v, ensure_ascii=False).replace('$', '\\$')
out = ['package com.wolfgames.app.i18n', '', '// 자동 생성: tools/gen_pron.py — 회화 발음 표기 (읽는 사람 언어 → 현지어 → 문장별 발음)', 'object Pron {']
for r, tg in P.items():
    for t, lines in tg.items():
        out.append(f'    private val {r}_{t} = listOf(' + ', '.join(kq(x) for x in lines) + ')')
out.append('    fun of(reader: String, target: String): List<String>? = when ("$reader-$target") {')
for r, tg in P.items():
    for t in tg: out.append(f'        "{r}-{t}" -> {r}_{t}')
out.append('        else -> null')
out.append('    }')
out.append('}')
open('app/src/main/java/com/wolfgames/app/i18n/Pron.kt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print({r: list(t) for r, t in P.items()})
