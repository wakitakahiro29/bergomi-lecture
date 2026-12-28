"""Build slides/bergomi_two_factor_three_effects.pptx in the style of the forward-variance deck.
Run: python3 make_figs.py && python3 build_deck.py   (needs python-pptx, Pillow, pdflatex, pdftocairo)"""
import copy, os, re, subprocess, tempfile
from lxml import etree
from pptx import Presentation
from pptx.util import Emu, Pt, Inches
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
from pptx.oxml.ns import qn
from PIL import Image, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); SL=os.path.dirname(HERE)
SRC=f"{SL}/bergomi_forward_variance_why_model_the_curve.pptx"; OUT=f"{SL}/bergomi_two_factor_three_effects.pptx"
NAVY,TEAL,ORANGE,GRAY,BODY="14213D","23696A","A84F0D","5F6875","4A5568"
prs=Presentation(SRC)
card_xml=[copy.deepcopy(s._element) for s in prs.slides[5].shapes if s.name in("Shape 3","Shape 4")]
ids=prs.slides._sldIdLst
for sid in list(ids): prs.part.drop_rel(sid.rId); ids.remove(sid)
# drop leftover section / slide-id extensions that point at removed slides
ext=prs.part._element.find(qn("p:extLst"))
if ext is not None: prs.part._element.remove(ext)
LAY=prs.slide_layouts.get_by_name("Title and body")
def rgb(h): return RGBColor.from_string(h)
def width(txt,pt,bold,spc):
    f=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf"%("Bold" if bold else "Regular"),int(pt*20))
    return f.getlength(txt)/20/72+len(txt)*spc/7200
def nlines(txt,pt,bold,spc,w):
    n,cur=1,""
    for wd in re.sub(r"[*{}_]","",txt).split():
        t=(cur+" "+wd).strip()
        if width(t,pt,bold,spc)>w*.985: n+=1; cur=wd
        else: cur=t
    return n
def runs(p,txt,pt,color,bold=False,spc=45,font="Arial",italic=False):
    for part in re.split(r"(\*[^*]+\*|_\{[^}]+\})",txt):
        if not part: continue
        b,sub=bold,False
        if part[0]=="*": part,b=part[1:-1],True
        elif part.startswith("_{"): part,sub=part[2:-1],True
        r=p.add_run(); r.text=part; f=r.font; f.size=Pt(pt); f.bold=b; f.italic=italic; f.name=font; f.color.rgb=rgb(color)
        rp=r._r.get_or_add_rPr(); rp.set("lang","en-US"); rp.set("spc",str(spc))
        if sub: rp.set("baseline","-25000")
def fill(tf,txt,pt,color,lh,**k):
    tf.word_wrap=True; tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0; tf.vertical_anchor=MSO_ANCHOR.TOP
    p=tf.paragraphs[0]; p.line_spacing=Pt(lh)
    for i,part in enumerate(txt.split("|")):
        if i: p.add_line_break()
        runs(p,part,pt,color,**k)
class S:
    n=0
    def __init__(s,eye,title,bg="F7F6F2",notes="",cover=False):
        S.n+=1; s.s=prs.slides.add_slide(LAY); s.i=0
        s.s.background.fill.solid(); s.s.background.fill.fore_color.rgb=rgb(bg)
        t=s.s.shapes.title
        for ph in list(s.s.placeholders):
            if ph.placeholder_format.type!=t.placeholder_format.type: ph._element.getparent().remove(ph._element)
        if cover:
            s.text(eye,.889,2.49,6.15,12,"F2A65A",14.4,bold=True,spc=150)
            t.left,t.top,t.width,t.height=[Inches(v) for v in(.889,2.92,6.15,1.45)]; fill(t.text_frame,title,48,"F7F6F2",50.4,bold=True,spc=0)
        else:
            s.text(eye,.889,.889,11.9,12,TEAL,14.4,bold=True,spc=150)
            t.left,t.top,t.width,t.height=[Inches(v) for v in(.889,1.172,11.9,.4555)]; fill(t.text_frame,title,28,NAVY,30.8,bold=True,spc=30)
            nb=s.s.shapes.add_textbox(Inches(11.56),Inches(6.86),Inches(.889),Inches(.23)); fill(nb.text_frame,"",12,GRAY,14.4)
            p=nb.text_frame.paragraphs[0]; p.alignment=3
            fld=etree.SubElement(p._p,qn("a:fld"),id="{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}",type="slidenum")
            rp=etree.SubElement(fld,qn("a:rPr"),lang="en-US",sz="1200"); sf=etree.SubElement(etree.SubElement(rp,qn("a:solidFill")),qn("a:srgbClr")); sf.set("val",GRAY)
            etree.SubElement(rp,qn("a:latin"),typeface="Arial"); etree.SubElement(fld,qn("a:t")).text=str(S.n); nb.name="Slide number"
        s.y=1.906; s.s.notes_slide.notes_text_frame.text=notes.strip()
    def text(s,txt,x,y,w,pt,color,lh,bold=False,spc=45,h=None,**k):
        h=h or nlines(txt,pt,bold,spc,w)*lh/72+.02
        b=s.s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); fill(b.text_frame,txt,pt,color,lh,bold=bold,spc=spc,**k); return h
    def p(s,txt): s.y+=s.text(txt,.889,s.y,5.15,14,BODY,19.6)+.12
    def key(s,txt): s.y+=s.text(txt,.889,s.y,5.15,17,NAVY,21.25,bold=True,spc=17)+.12
    def par(s,sym,txt):
        s.text(sym,.889,s.y,.48,22,ORANGE,26.4,h=.4,font="Times New Roman",italic=True,spc=0)
        s.text(txt,1.39,s.y+.067,4.65,14,NAVY,16.8,h=.26); s.y+=.436
    def eq(s,*eqs,scale=1.):
        pics=[eqpng(e,scale) for e in eqs]; h=sum(q[2] for q in pics)+.09*2+.08*(len(pics)-1)
        for el,nm in zip(card_xml,("Equation card","Equation card edge")):
            e=copy.deepcopy(el); s.s.shapes._spTree.append(e); e.nvSpPr.cNvPr.set("id",str(100+len(s.s.shapes._spTree))); e.nvSpPr.cNvPr.set("name",nm)
            H=int(h*914400); o=e.spPr.find(qn("a:xfrm")); o.find(qn("a:off")).set("y",str(int(s.y*914400))); old=int(o.find(qn("a:ext")).get("cy")); o.find(qn("a:ext")).set("cy",str(H))
            for pa in e.iter(qn("a:path")): pa.set("h",str(H))
            for pt in e.iter(qn("a:pt")):
                v=int(pt.get("y")); pt.set("y",str(H if v==old else H-63500 if v==old-63500 else v))
        y=s.y+.09
        for f,w,hh,alt in pics:
            pic=s.s.shapes.add_picture(f,Inches(1.097),Inches(y),Inches(w),Inches(hh)); pic._element.nvPicPr.cNvPr.set("descr",alt); pic.name="Equation"; y+=hh+.08
        s.y+=h+.15
    def fig(s,name,alt,x=6.333,y=1.778):
        pic=s.s.shapes.add_picture(f"{HERE}/fig/{name}.png",Inches(x),Inches(y),Inches(6.111),Inches(4.444)); pic._element.nvPicPr.cNvPr.set("descr",alt); pic.name="Figure"
    def table(s,rows,x,y,cw,rh,colors=None,ncol=2,pt=14):
        gf=s.s.shapes.add_table(len(rows),len(cw),Inches(x),Inches(y),Inches(sum(cw)),Inches(rh*len(rows))); T=gf.table; gf.name="Table"
        tp=T._tbl.tblPr; tp.set("bandRow","0"); tp.find(qn("a:tableStyleId")).text="{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
        for j,w in enumerate(cw): T.columns[j].width=Inches(w)
        for i,r in enumerate(rows):
            T.rows[i].height=Inches(rh)
            for j,v in enumerate(r):
                c=T.cell(i,j); c.vertical_anchor=MSO_ANCHOR.MIDDLE; c.margin_left=c.margin_right=Inches(.12); c.margin_top=c.margin_bottom=Inches(.04)
                c.fill.solid(); c.fill.fore_color.rgb=rgb("FDFDFB")
                col=NAVY if i else GRAY
                if colors and i and j<ncol: col=colors[i-1]
                pg=c.text_frame.paragraphs[0]; pg.line_spacing=1.1; runs(pg,v,12 if i==0 else pt,col,bold=(i==0 or (j==0)),spc=20)
                for tag in("a:lnL","a:lnR","a:lnT"): etree.SubElement(c._tc.get_or_add_tcPr(),qn(tag),w="0").append(etree.Element(qn("a:noFill")))
                ln=etree.SubElement(c._tc.tcPr,qn("a:lnB"),w="9525"); etree.SubElement(etree.SubElement(ln,qn("a:solidFill")),qn("a:srgbClr")).set("val","C9CED6")
                tc=c._tc.tcPr; sf=tc.find(qn("a:solidFill")); tc.remove(sf); tc.append(sf)
TMP=tempfile.mkdtemp(); cnt=[0]
def eqpng(tex,scale):
    cnt[0]+=1; b=f"{TMP}/e{cnt[0]}"
    open(b+".tex","w").write(r"\documentclass[border=1pt]{standalone}\usepackage{amsmath,amssymb,xcolor}\definecolor{ink}{HTML}{14213D}\begin{document}\color{ink}$\displaystyle "+tex+r"$\end{document}")
    subprocess.run(["pdflatex","-interaction=batchmode","-halt-on-error","-output-directory",TMP,b+".tex"],check=True,capture_output=True)
    subprocess.run(["pdftocairo","-png","-transp","-r","580","-singlefile",b+".pdf",b],check=True)
    w,h=Image.open(b+".png").size; k=min(1.9*scale/580,4.68/w)
    return b+".png",w*k,h*k,tex
exec(open(f"{HERE}/content.py").read())
prs.core_properties.title="Bergomi's two-factor model: controlling three effects"
# --- package clean-up: keep PowerPoint's strict loader happy
from pptx.opc.package import Part
from pptx.opc.packuri import PackURI
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
# 1. the notes master gets its own theme part (it shared theme1.xml with the slide master)
nm=prs.notes_master.part
for rid,rel in list(nm.rels.items()):
    if rel.reltype==RT.THEME:
        t=rel.target_part; new=Part(PackURI("/ppt/theme/theme2.xml"),t.content_type,prs.part.package,t.blob); nm.rels.pop(rid); nm.relate_to(new,RT.THEME)
# 2. schema order: master list, notes master list, slide list
root=prs.part._element; nl=root.find(qn("p:notesMasterIdLst")); root.remove(nl); root.find(qn("p:sldMasterIdLst")).addnext(nl)
# 3. notes slides: drop the slide-number placeholder that has no text body
for sl in prs.slides:
    for ph in list(sl.notes_slide.placeholders):
        if ph.element.find(qn("p:txBody")) is None and "Number" in ph.name: ph.element.getparent().remove(ph.element)
# 4. docProps/app.xml still described the 11 slides of the source deck
for rel in prs.part.package._rels.values():
    if rel.reltype.endswith("/extended-properties"):
        n=len(prs.slides)
        rel.target_part._blob=('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>Microsoft Office PowerPoint</Application><Slides>%d</Slides><Notes>%d</Notes></Properties>'%(n,n)).encode()
prs.save(OUT); print(OUT,len(prs.slides))
