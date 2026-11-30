#!/usr/bin/env python3
"""Build static pages: / (ar), /en/, /de/, /fr/ from src/template.html + src/i18n.json."""
import json, pathlib, re
from bs4 import BeautifulSoup
R = pathlib.Path(__file__).resolve().parent.parent
T = (R/'src/template.html').read_text(encoding='utf-8')
D = json.loads((R/'src/i18n.json').read_text(encoding='utf-8'))
BASE = 'https://smart7nurse.github.io'
META = {
 'ar': ('Smart Nurse — أدوات تمريضية ومصادر تعليمية للممرضين','أدوات سريرية احترافية للممرضين، 163 بروتوكول، دليل صلاحية 150 مستحضر، ومذاكرة امتحان SCFHS وNCLEX.'),
 'en': ('Smart Nurse — Clinical Tools, SCFHS & NCLEX Prep for Nurses','Clinical calculators, 163 protocols, a 150-item expiry guide, and SCFHS, SNLE and NCLEX question banks for nurses in the Gulf. Android and iOS.'),
 'de': ('Smart Nurse — Klinische Tools und Prüfungsvorbereitung für Pflegekräfte','Klinische Rechner, 163 Protokolle, Ablaufdatum-Leitfaden mit 150 Einträgen sowie SCFHS-, SNLE- und NCLEX-Fragen für Pflegekräfte im Golf. Android und iOS.'),
 'fr': ('Smart Nurse — Outils cliniques et préparation SCFHS, NCLEX','Calculateurs cliniques, 163 protocoles, guide de péremption de 150 éléments et banques de questions SCFHS, SNLE et NCLEX pour les infirmiers du Golfe. Android et iOS.'),
}
PATH = {'ar':'/','en':'/en/','de':'/de/','fr':'/fr/'}
LABEL = {'ar':'ع','en':'EN','de':'DE','fr':'FR'}
for lang in PATH:
    h = T
    langs = ''.join('<a class="lang-btn%s" href="%s" hreflang="%s">%s</a>' % (' active' if l==lang else '', PATH[l], l, LABEL[l]) for l in PATH)
    h = h.replace('@@LANGS@@', langs)
    soup = BeautifulSoup(h, 'html.parser')
    t = D[lang]
    for el in soup.select('[data-i]'):
        k = el['data-i']
        if k in t: el.string = t[k]
    html = soup.find('html')
    html['lang'] = lang; html['dir'] = 'rtl' if lang=='ar' else 'ltr'
    title, desc = META[lang]
    soup.title.string = title
    url = BASE + PATH[lang]
    def setm(sel, val, attr='content'):
        e = soup.select_one(sel)
        if e: e[attr] = val
    setm('meta[name=description]', desc)
    setm('meta[property="og:title"]', title)
    setm('meta[property="og:description"]', desc)
    setm('meta[property="og:url"]', url)
    setm('link[rel=canonical]', url, 'href')
    can = soup.select_one('link[rel=canonical]')
    for l in list(PATH)+['x-default']:
        tag = soup.new_tag('link', rel='alternate', hreflang=l, href=BASE+PATH['ar' if l=='x-default' else l])
        can.insert_after(tag)
    out = R/(PATH[lang].strip('/') or '.')/'index.html'
    out.parent.mkdir(exist_ok=True)
    out.write_text('<!DOCTYPE html>\n'+str(soup), encoding='utf-8')
    print(out, out.stat().st_size)
