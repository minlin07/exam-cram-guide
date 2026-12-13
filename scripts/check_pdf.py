#!/usr/bin/env python3
"""Structural preflight for a cram guide created with the bundled renderer."""
import argparse,re,sys
import fitz

def main():
    p=argparse.ArgumentParser(); p.add_argument('pdf'); a=p.parse_args(); errors=[]
    with fitz.open(a.pdf) as doc:
        total=len(doc); concepts=total-5
        if not 14<=total<=17: errors.append(f'Page count: {total}, expected 14–17.')
        for i,page in enumerate(doc,1):
            text=page.get_text(); r=page.rect
            if abs(r.width-595.28)>1 or abs(r.height-841.89)>1: errors.append(f'Page {i}: not A4 portrait.')
            if len(text.strip())<80 or '\ufffd' in text: errors.append(f'Page {i}: sparse or damaged extracted text.')
            marker='FINAL EXAM' if i==1 else 'START HERE' if i==2 else f'SPEED CONCEPT · {i-2:02d} of {concepts}' if i<=total-3 else f'LAST-MINUTE REVIEW · {i-(total-3)} of 3'
            if marker not in text: errors.append(f'Page {i}: expected marker {marker!r} absent.')
            if i>1 and not re.search(rf'{i:02d}\s*/\s*{total:02d}',text): errors.append(f'Page {i}: footer number missing.')
            for b in page.get_text('blocks'):
                if b[0]<-1 or b[1]<-1 or b[2]>r.width+1 or b[3]>r.height+1: errors.append(f'Page {i}: text outside page bounds.'); break
        bookmarks=doc.get_toc(); print(f'{total} pages; {len(bookmarks)} bookmarks')
        if len(bookmarks)<total-1: errors.append('Missing navigation bookmarks.')
    for e in errors: print('FAIL:',e)
    if errors: sys.exit(1)
    print('PASS: structural checks only. Inspect every rendered page and validate content against sources.')
if __name__=='__main__': main()
