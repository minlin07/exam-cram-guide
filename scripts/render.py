#!/usr/bin/env python3
"""Render the fixed-budget cram guide from structured JSON."""
import argparse, json, re, html
from pathlib import Path
import fitz
from weasyprint import HTML
ROOT = Path(__file__).resolve().parents[1]

def esc(s): return html.escape(str(s), quote=True)
def fmt(s): return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', esc(s))
def nonempty(x, label):
    if not isinstance(x, str) or not x.strip(): raise ValueError(f'Missing text: {label}')
    return x

def build(d):
    course=nonempty(d['course'],'course'); footer=nonempty(d['footer'],'footer')
    concepts=d['concepts']; reviews=d['reviews']; total=2+len(concepts)+len(reviews)
    if not 9<=len(concepts)<=12 or len(reviews)!=3: raise ValueError('Require 9–12 concept pages and exactly 3 review pages.')
    parts=[]
    def section(unit,content,cls='',i=None):
        ident=f' id="p{i}"' if i else ''
        parts.append(f'<section{ident} class="{esc(cls)}" data-course="{esc(course)}" data-footer="{esc(footer)}" data-unit="{esc(unit)}">{content}</section>')
    def theme(p):
        v=p.get('theme','d');
        if v not in ('a','b','c','d'): raise ValueError('theme must be a, b, c or d')
        return 'theme-'+v
    def title(p): return esc(nonempty(p['title'],'title'))
    def base(p): return f'<h1>{title(p)}</h1><p class="lead">{fmt(nonempty(p["lead"],"lead"))}</p>'
    def flow(s): return f'<div class="flow">{fmt(nonempty(s,"flow"))}</div>'
    def note(label,s): return f'<div class="note"><strong>{esc(label)}</strong> · {fmt(nonempty(s,"note"))}</div>'
    def source(s): return f'<p class="source">{fmt(nonempty(s,"source"))}</p>'
    section('표지', f'<div class="eyebrow">{esc(d.get("edition","FINAL EXAM · CRAM EDITION"))}</div><h1 class="big">{esc(course)}</h1><div class="sub">시험 직전<br>{total}쪽 벼락치기 참고서</div><p style="font-size:13pt;margin-bottom:15mm">{fmt(d["promise"])}</p><div class="coverblock"><b>01 &nbsp; 개념 스피드 1회독</b><p>{len(concepts)}쪽 · 핵심 개념과 흐름 이해</p></div><div class="coverblock"><b>02 &nbsp; 시험 직전 키워드</b><p>3쪽 · 관계, 간단 설명, 순서, 혼동 주의</p></div><div class="coverfoot">{fmt(d["cover_note"])}<br>예상 문제 제외</div>', 'cover',1)
    route=d['route']; x=f'<div class="eyebrow">START HERE</div><h1>{total}쪽을 어떻게 읽을까?</h1><p class="lead">{fmt(route["lead"])}</p><h2>전체 개념의 큰 그림</h2>'
    for g in route['map']: x+=flow(g['flow'])+f'<p>{fmt(g["explanation"])}</p>'
    x+='<h2>목차와 권장 학습 시간</h2>'
    # Ensure ranges cover concepts exactly once, consecutively; derive physical pages.
    expected=1
    for g in route['groups']:
        start,end=g['start'],g['end']
        if start!=expected or not start<=end<=len(concepts): raise ValueError('Route groups must cover concept pages in consecutive order.')
        expected=end+1
        rng=f'{start+2:02d}' if start==end else f'{start+2:02d}–{end+2:02d}'
        x+=f'<div class="toc"><b><a href="#p{start+2}">{esc(g["title"])}</a></b><span>{rng} / {esc(g["minutes"])}분</span></div>'
    if expected!=len(concepts)+1: raise ValueError('Route groups do not cover all concepts.')
    x+=f'<div class="toc"><b><a href="#p{total-2}">시험 직전 키워드 3쪽</a></b><span>{total-2:02d}–{total:02d} / {esc(route["review_minutes"])}분</span></div>'+note('읽는 법',route['method'])+source(route['scope'])
    section('학습 안내',x,i=2)
    for n,p in enumerate(concepts,1):
        x=f'<div class="eyebrow">01 / SPEED CONCEPT · {n:02d} of {len(concepts)}</div>'+base(p)+flow(p['flow'])
        if not 3<=len(p['sections'])<=4: raise ValueError(f'Concept {n} requires 3–4 passages.')
        for s in p['sections']: x+=f'<h2>{esc(nonempty(s["heading"],"heading"))}</h2><p>{fmt(nonempty(s["text"],"text"))}</p>'
        x+=note('기억의 연결',p['note'])+source(p['source']); section('개념 스피드 1회독',x,theme(p),n+2)
    for n,p in enumerate(reviews,1):
        x=f'<div class="eyebrow">02 / LAST-MINUTE REVIEW · {n} of 3</div>'+base(p)
        if not 2<=len(p['groups'])<=4: raise ValueError('Review requires 2–4 groups.')
        for g in p['groups']:
            x+=f'<h2>{esc(nonempty(g["heading"],"heading"))}</h2>'+flow(g['flow'])
            if not g['rows']: raise ValueError('Review group requires explanatory rows.')
            for r in g['rows']: x+=f'<div class="revrow"><div class="term">{esc(nonempty(r["term"],"term"))}</div><div class="ex">{fmt(nonempty(r["meaning"],"meaning"))}</div></div>'
        x+=note('마지막 확인',p['note'])+source(p['source']); section('시험 직전 키워드',x,'review '+theme(p)+(' dense' if p.get('dense') else ''),total-3+n)
    css=(ROOT/'assets/cram.css').read_text(encoding='utf-8')
    return '<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>'+esc(course)+' — 벼락치기 참고서</title><style>'+css+'</style></head><body>'+''.join(parts)+'</body></html>',total

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('manuscript',type=Path); ap.add_argument('output',type=Path); ap.add_argument('--html',type=Path); a=ap.parse_args()
    d=json.loads(a.manuscript.read_text(encoding='utf-8')); markup,total=build(d)
    if a.html: a.html.write_text(markup,encoding='utf-8')
    a.output.parent.mkdir(parents=True,exist_ok=True); HTML(string=markup,base_url=str(ROOT)).write_pdf(a.output)
    with fitz.open(a.output) as pdf:
        if len(pdf)!=total: raise SystemExit(f'OVERFLOW: planned {total}, actual {len(pdf)}. Revise manuscript and render again. Do not deliver this PDF.')
    print(f'Rendered {total} pages: {a.output}')
if __name__=='__main__': main()
