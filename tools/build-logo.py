import math, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
F='/tmp/claude-0/s/615643831056/scratchpad/fonts/'
INK='#3b1d14'; RED='#7a2e1b'
def text_path(font, s, size, x, y, track=0.0):
    t=TTFont(F+font); gs=t.getGlyphSet(); cmap=t.getBestCmap(); upm=t['head'].unitsPerEm; hm=t['hmtx']
    sc=size/upm; d=[]; cx=x
    for ch in s:
        g=cmap.get(ord(ch))
        if g is None: continue
        pen=SVGPathPen(gs); tp=TransformPen(pen,(sc,0,0,-sc,cx,y)); gs[g].draw(tp)
        if pen.getCommands(): d.append(pen.getCommands())
        cx+=hm[g][0]*sc+track*size
    return ' '.join(d), cx-x-track*size
def plait(cx,cy,R,a,n,phase=0):
    out=[]
    for sgn in (1,-1):
        pts=[]
        for i in range(721):
            th=2*math.pi*i/720
            r=R+sgn*a*math.sin(n*th+phase)
            pts.append((cx+r*math.cos(th), cy+r*math.sin(th)))
        out.append('M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+'Z')
    return out
def mark(cx,cy,R,col):
    a=R*0.17; s1,s2=plait(cx,cy,R*0.78,a,8)
    w=R*0.105
    return (f'<path d="{s1}" fill="none" stroke="{col}" stroke-width="{w:.2f}"/>'
            f'<path d="{s2}" fill="none" stroke="{col}" stroke-width="{w:.2f}"/>')
def svg(w,h,body,title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n'
out=sys.argv[1]
# horizontal logo
word,ww=text_path('serif.ttf','Bonduma',64,96,58)
tag,tw=text_path('sansA.ttf','HAIR STUDIO',12.5,98,86,track=0.32)
W=96+max(ww,tw)+4; H=100
body=mark(42,50,40,RED)+f'<path d="{word}" fill="{INK}"/><path d="{tag}" fill="{INK}"/>'
open(out+'/logo.svg','w').write(svg(W,H,body,'Bonduma Hair Studio'))
# light version for dark band
body=mark(42,50,40,'#c99a3d')+f'<path d="{word}" fill="#f3e9da"/><path d="{tag}" fill="#f3e9da"/>'
open(out+'/logo-light.svg','w').write(svg(W,H,body,'Bonduma Hair Studio'))
# nav: mark + word only
word2,ww2=text_path('serif.ttf','Bonduma',64,96,72)
body=mark(42,50,40,RED)+f'<path d="{word2}" fill="{INK}"/>'
open(out+'/logo-nav.svg','w').write(svg(96+ww2+4,H,body,'Bonduma Hair Studio'))
# mark only and favicon
open(out+'/mark.svg','w').write(svg(100,100,mark(50,50,46,RED),'Bonduma Hair Studio'))
open(out+'/favicon.svg','w').write(svg(100,100,f'<rect width="100" height="100" rx="22" fill="#f3e9da"/>'+mark(50,50,42,RED),'Bonduma Hair Studio'))
print('ok',W,H)
body=mark(42,50,40,'#c99a3d')+f'<path d="{word2}" fill="#f3e9da"/>'
open(out+'/logo-nav-light.svg','w').write(svg(96+ww2+4,H,body,'Bonduma Hair Studio'))
