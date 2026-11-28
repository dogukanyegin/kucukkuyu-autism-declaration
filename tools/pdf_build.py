from pathlib import Path
from declaration import D
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,KeepTogether,PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from xml.sax.saxutils import escape
P=Path(__file__).resolve().parents[1]
for name,file in [('Regular','DejaVuSans.ttf'),('Bold','DejaVuSans-Bold.ttf'),('Serif','DejaVuSerif.ttf')]:pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/'+file))
ink=HexColor('#14263b'); gold=HexColor('#936324')
styles={k:ParagraphStyle(k,fontName=f,fontSize=s,leading=l,textColor=c,spaceAfter=a) for k,f,s,l,c,a in [('title','Serif',24,30,ink,12),('sub','Regular',12,17,ink,10),('meta','Regular',9,13,gold,16),('head','Bold',11,14,ink,3),('body','Regular',10,12.8,ink,4)]}
def pp(t,k):return Paragraph(escape(t),styles[k])
def footer(c,d):
    c.setStrokeColor(gold);c.line(47,48,A4[0]-47,48);c.setFont('Regular',8);c.setFillColor(ink);c.drawString(47,33,'KAD  /  2026  /  v1.1');c.drawRightString(A4[0]-47,33,str(d.page))
for code,v in D.items():
    u=v['ui']; story=[pp(v['title'],'title'),pp(v['subtitle'],'sub'),pp(f"{u[7]}: Doğukan Yegin • Küçükkuyu • {u[13]} • {u[12]}",'meta'),pp(u[0],'head')]+[pp(p,'body') for p in v['preamble']]
    for i,(a,b) in enumerate(v['articles'],1):story.append(KeepTogether([Spacer(1,2),pp(f'{u[1]} {i:02d} — {a}','head'),pp(b,'body')]))
    story.append(KeepTogether([Spacer(1,8),pp(u[2],'head')]+[pp(p,'body') for p in v['closing']]))
    SimpleDocTemplate(str(P/'pdf'/f'KAD-{code}.pdf'),pagesize=A4,rightMargin=48,leftMargin=48,topMargin=48,bottomMargin=62,title=v['title'],author='Doğukan Yegin').build(story,onFirstPage=footer,onLaterPages=footer)
