#!/usr/bin/env python3
"""Genera las muestras HTML del formato PDF (4 páginas A4) y las convierte a PDF con render.js.
Uso: python3 generar_muestras.py && node render.js
Reutiliza tokens.css, components.css y fuentes autoalojadas (sin dependencias externas)."""
import math, os
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(HERE,"muestras")
os.makedirs(OUT,exist_ok=True)
REL="../../../"          # desde muestras/ a la raíz del repo
CREST=REL+"06-activos/logos/halo-clan/halo-clan-escudo-provisional.png"

def spiral():
    r=[1,1,2,3,5,8,13,21,34]; k=300/ (sum(r[-2:]))  # escala
    px,py=0.0,0.0; ang=0.0   # rumbo en grados (0 = derecha)
    d="M0 0"; 
    for rad in r:
        R=rad*k
        h=math.radians(ang)
        nx_,ny_=-math.sin(h),math.cos(h)      # normal a la derecha (pantalla, y hacia abajo)
        cx,cy=px+R*nx_,py+R*ny_
        vx,vy=px-cx,py-cy
        a=math.radians(90)
        ex=cx+vx*math.cos(a)-vy*math.sin(a); ey=cy+vx*math.sin(a)+vy*math.cos(a)
        d+=f" A{R:.1f} {R:.1f} 0 0 1 {ex:.1f} {ey:.1f}"
        px,py=ex,ey; ang+=90
    return d

def spiral_svg():
    return f'<svg class="spiral" viewBox="-420 -420 840 840" aria-hidden="true"><path d="{spiral()}" fill="none" stroke="url(#sg)" stroke-width="3" transform="translate(-120 60) rotate(200)"/><defs><linearGradient id="sg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F8E7B4"/><stop offset=".5" stop-color="#D4AF60"/><stop offset="1" stop-color="#9A7433"/></linearGradient></defs></svg>'

BRANDS={
 "clan":{"name":"Halo Clan","mark":"HALO CLAN","title":"Código del Clan","sub":"Muestra del formato PDF"},
 "tech":{"name":"Tecnológica","mark":"ESTEBAN PINEDA","title":"Propuesta de estructura","sub":"Muestra del formato PDF"},
 "dios":{"name":"Di.Os","mark":"ESTEBAN PINEDA","title":"Alimentación","sub":"Muestra del formato PDF"},
 "brasa":{"name":"Reto 30 días","mark":"ESTEBAN PINEDA","title":"Reto 30 días","sub":"Muestra del formato PDF"},
}
COPY={
 "clan":{"h1":"Principios","lead":"El Clan es una hermandad de poder: pertenencia, lealtad y palabra dada.",
   "p":["La dureza viene de la calle y la elegancia de la mafia italiana. Ninguna de las dos se vende como espectáculo: se sostiene con disciplina.","Cada documento del Clan se lee como un libro de cuentas: pocas palabras, peso en cada una, jerarquía clara y nada de adorno que no tenga una razón."],
   "quote":"Aquí se entra por palabra.","list":[("Principios","Lo que no se negocia."),("Equipo","Quién camina contigo."),("Legado","Lo que dejas.")],
   "sec":["Principios","Datos del Clan","Cierre"]},
 "tech":{"h1":"Estructura de la propuesta","lead":"Plazo, comisión y garantías de cada broker en una sola vista.",
   "p":["Un documento Tech se lee de arriba hacia abajo: primero la conclusión, después las condiciones y al final los anexos. Las cifras van alineadas y con su unidad.","Cada dato lleva su fuente. Lo que no se puede medir se escribe como supuesto, y si una cifra es de ejemplo, la propia tabla lo dice."],
   "quote":"Tres condiciones. Un plazo. Una respuesta.","list":[("Conclusión","Qué se propone y por qué."),("Condiciones","Plazo, comisión y garantías."),("Anexos","Fuentes y supuestos.")],
   "sec":["Estructura","Datos","Cierre"]},
 "dios":{"h1":"Alimentación","lead":"Lo que entra en ti hoy es lo que crece mañana.",
   "p":["El primer nivel del sistema es el sustento: lo que te nutre y lo que siembras. Es el cimiento sobre el que se instalan Avatar, Propósito y Fortuna.","En Di.Os cada pieza sigue una proporción: los espacios crecen en la serie 8, 13, 21, 34, 55, 89 y los bloques mayores respetan 1 : 1,618."],
   "quote":"Como es arriba, es abajo.","list":[("Nivel 1.0","Alimentación"),("Nivel 2.0","Avatar"),("Nivel 3.0","Propósito"),("Nivel 4.0","Fortuna")],
   "sec":["Alimentación","Datos","Cierre"]},
 "brasa":{"h1":"Cumple el mínimo","lead":"Un día de supervivencia también cuenta.",
   "p":["El Reto 30 días es disciplina diaria: treinta casillas que se encienden como brasas. No hay adorno: hay una lista, un avance y un día.","El PDF de Brasa es corto y directo: título grande, un bloque por idea y una acción al final."],
   "quote":"Día 12. Cumple el mínimo.","list":[("Checklist","Lo mínimo del día."),("Mi día","Bloques y horarios."),("Comidas","Lo que sostiene el avance.")],
   "sec":["Cumple el mínimo","Datos","Cierre"]},
}
KPI={
 "clan":[("Pilares del Clan","III","Principios · Equipo · Legado"),("Reuniones · ejemplo","12","en el trimestre"),("Asistencia · ejemplo","86 %","promedio")],
 "tech":[("Spread · ejemplo","0,42 %","vs. semana anterior"),("Plazo · ejemplo","30 d","promedio de brokers"),("Brokers · ejemplo","3","en revisión")],
 "dios":[("Niveles del sistema","4","Alimentación · Avatar · Propósito · Fortuna"),("Nivel activo","1.0","Alimentación"),("Proporción","1 : 1,618","bloques mayores")],
 "brasa":[("Racha · ejemplo","12 / 30","días cumplidos"),("Días al 100 % · ejemplo","9","de 12"),("Supervivencia · ejemplo","3","días mínimos")],
}
TB={"clan":("Los tres pilares del Clan",["Pilar","Lema","Estado"],[["I · Principios","La palabra dada",("ok","Activo")],["II · Equipo","Hermandad",("ok","Activo")],["III · Legado","Lo que dejas",("ok","Activo")]],None),
    "tech":("Datos de ejemplo",["Broker","Plazo (días)","Estado"],[["Broker A","30",("warn","Revisión")],["Broker B","45",("signal","Enviado")],["Broker C","15",("ok","Aprobado")]],1),
    "dios":("Los 4 niveles, estados de ejemplo",["Nivel","Foco","Estado"],[["1.0","Alimentación",("ok","Activo")],["2.0","Avatar",("signal","Próximo")],["3.0","Propósito",("signal","Próximo")],["4.0","Fortuna",("signal","Próximo")]],None),
    "brasa":("Bloques del día, de ejemplo",["Bloque","Hora","Estado"],[["Mañana","6:00",("ok","Hecho")],["Trabajo profundo","10:00",("warn","En curso")],["Recarga","14:00",("signal","Pendiente")]],1)}

def table(b):
    cap,heads,rows,numcol=TB[b]
    th="".join(f'<th scope="col"{" class=num" if numcol==i else ""}>{h}</th>' for i,h in enumerate(heads))
    trs=""
    for r in rows:
        tds=""
        for i,c in enumerate(r):
            if isinstance(c,tuple):
                k,t=c; cls="" if k=="signal" else f" bo-badge--{k}"
                tds+=f'<td><span class="bo-badge{cls}">{t}</span></td>'
            else: tds+=f'<td{" class=num" if numcol==i else ""}>{c}</td>'
        trs+=f"<tr>{tds}</tr>"
    return f'<div class="bo-tablewrap"><table class="bo-table"><caption>{cap}</caption><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'

def barchart(b):
    vals=[38,52,47,63,58,81]; W,H=520,140; l,r,t,bm=34,8,16,26
    pw=W-l-r; ph=H-t-bm; n=len(vals); step=pw/n; bw=step*0.58; gid=f"gb-{b}"
    if b=="dios": st='<stop offset="0" style="stop-color:var(--gold-hi)"/><stop offset=".5" style="stop-color:var(--gold)"/><stop offset="1" style="stop-color:var(--gold-lo)"/>'
    else: st='<stop offset="0" style="stop-color:var(--signal)"/><stop offset="1" style="stop-color:var(--signal)"/>'
    g=""
    for v in (0,50,100):
        y=t+ph-ph*v/100
        g+=f'<line class="ch-grid" x1="{l}" x2="{W-r}" y1="{y:.1f}" y2="{y:.1f}"/><text x="{l-6}" y="{y+4:.1f}" text-anchor="end">{v}</text>'
    bars=""
    for i,v in enumerate(vals):
        x=l+step*i+(step-bw)/2; h=ph*v/100; y=t+ph-h; hi=i==n-1
        fill=f' style="fill:url(#{gid})"' if hi else ""
        bars+=f'<rect class="ch-bar"{fill} x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{h:.1f}" rx="2"/><text x="{x+bw/2:.1f}" y="{H-8}" text-anchor="middle">{i+1}</text>'
        if hi: bars+=f'<text class="ch-val" x="{x+bw/2:.1f}" y="{y-5:.1f}" text-anchor="middle">{v}</text>'
    return f'<svg class="bo-chart" viewBox="0 0 {W} {H}" role="img" aria-label="Barras de ejemplo, seis periodos, el último destacado con valor 81"><defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>{g}<line class="ch-axis" x1="{l}" x2="{W-r}" y1="{t+ph}" y2="{t+ph}"/>{bars}</svg>'

def runh(b,doc):
    return f'<div class="run-h"><span class="mark"><i></i>{BRANDS[b]["mark"]}</span><span>{doc}</span></div>'
def runf(b,n,total=4):
    return f'<div class="run-f"><span>{BRANDS[b]["name"]} · Muestra de formato</span><span class="pn">{n:02d} / {total:02d}</span></div>'

def cover(b):
    B=BRANDS[b]
    meta=f'<div><b>Versión</b>0.1 · 21 dic 2026</div><div style="text-align:right"><b>Clasificación</b>[Pública / Confidencial]</div>'
    top=f'<div class="c-top"><span class="mark"><i></i>{B["mark"]}</span><span class="label label--mute">Muestra de formato · PDF</span></div>'
    bot=f'<div class="c-bot">{meta}</div>'
    if b=="clan":
        return f'<section class="pg cover clan" data-brand="clan"><div class="frame"></div><div class="c-mid"><img class="crest" src="{CREST}" alt="Escudo del Halo Clan (versión provisional)"><div class="c-rule"></div><h1 class="c-title">{B["title"]}</h1><p class="c-sub">{B["sub"]}</p></div>{bot}</section>'
    if b=="tech":
        return f'<section class="pg cover tech" data-brand="tech">{top}<div class="c-mid"><div class="c-bar"></div><h1 class="c-title">{B["title"]}</h1><p class="c-sub">{B["sub"]}</p><div class="meta">REF · [PENDIENTE]<br>PARA · [DESTINATARIO]<br>ESTADO · BORRADOR</div></div>{bot}</section>'
    if b=="dios":
        return f'<section class="pg cover dios" data-brand="dios"><span class="corner tl"></span><span class="corner tr"></span><span class="corner bl"></span><span class="corner br"></span>{spiral_svg()}<div class="c-top" style="justify-content:center"><span class="mark"><i></i>{B["mark"]}</span></div><div class="c-mid"><p class="label">Nivel 1.0 · Sistema Operativo Nivel Di.Os</p><div class="c-diamond"></div><h1 class="c-title">{B["title"]}</h1><p class="c-sub">{B["sub"]}</p></div>{bot}</section>'
    days="".join(f'<i class="{"on" if i<12 else ""}"></i>' for i in range(30))
    return f'<section class="pg cover brasa" data-brand="brasa">{top}<div class="c-mid"><h1 class="c-title">{B["title"]}</h1><p class="c-sub">{B["sub"]}</p><div class="days">{days}</div><p class="cap">Ejemplo: día 12 de 30.</p></div>{bot}</section>'

def page_text(b,doc):
    c=COPY[b]
    toc="".join(f'<li><span>{i+1:02d}</span><span>{s}</span><i></i><span>{i+2:02d}</span></li>' for i,s in enumerate(c["sec"]))
    lst="".join(f'<li><b>{a}</b><span>{d}</span></li>' for a,d in c["list"])
    ps="".join(f"<p>{p}</p>" for p in c["p"])
    return f'''<section class="pg">{runh(b,doc)}
<div class="cols"><aside class="stack"><p class="label">Contenido</p><ul class="toc">{toc}</ul></aside>
<div class="stack"><div><p class="label">01 · {c["sec"][0]}</p><h2 class="h1" style="margin-top:4mm">{c["h1"]}</h2></div><p class="lead">{c["lead"]}</p><div class="txt">{ps}</div><p class="quote">{c["quote"]}</p><ul class="list">{lst}</ul></div></div>
{runf(b,2)}</section>'''

def kpis(b):
    out=""
    for lab,val,cap in KPI[b]:
        out+=f'<article class="bo-card"><p class="bo-kicker bo-kicker--mute">{lab}</p><p class="bo-kpi__value">{val}</p><p class="cap">{cap}</p></article>'
    return f'<div class="kpis">{out}</div>'

def page_data(b,doc):
    c=COPY[b]
    return f'''<section class="pg">{runh(b,doc)}
<div class="stack data"><div><p class="label">02 · {c["sec"][1]}</p><h2 class="h1" style="margin-top:4mm">Datos</h2></div>
{kpis(b)}
{table(b)}
<div><p class="label label--mute" style="margin-bottom:3mm">Gráfico de barras · datos de ejemplo</p>{barchart(b)}<p class="cap" style="margin-top:3mm">El periodo actual se destaca; los anteriores quedan en tono suave. Las cifras de esta página son de ejemplo, no reales.</p></div></div>
{runf(b,3)}</section>'''

def page_close(b,doc):
    c=COPY[b]
    if b=="clan":
        seal=f'<img src="{CREST}" alt="" style="height:46mm;width:auto;display:block;margin:0 auto 6mm">'
    else:
        seal=f'<div class="mark mark--lg" style="justify-content:center;margin-bottom:6mm"><i></i>{BRANDS[b]["mark"]}</div>'
    return f'''<section class="pg">{runh(b,doc)}
<div class="stack"><div><p class="label">03 · {c["sec"][2]}</p><h2 class="h1" style="margin-top:4mm">Cierre</h2></div>
<div class="callout"><p class="bo-kicker" style="margin-bottom:3mm">Cómo usar este formato</p><p class="bo-text">Cada documento nuevo parte de esta plantilla: portada oscura, páginas de contenido y un cierre. Si una página no cabe, se divide en dos; el texto nunca baja de 9 pt.</p></div>
<p class="bo-rule" role="separator" style="margin:6mm 0"><i></i></p>
<div style="text-align:center">{seal}</div>
<div class="sign"><div class="line"><p class="h3">[Nombre y apellido]</p><p class="cap">[Cargo]</p></div><p class="cap">[Correo · WhatsApp]</p></div></div>
{runf(b,4)}</section>'''

def build(b,mode="dark"):
    B=BRANDS[b]; doc=B["title"]
    suf="" if mode=="dark" else "-claro"
    html=f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><title>{doc} · Muestra de formato</title>
<link rel="stylesheet" href="{REL}06-activos/fuentes/fuentes.css">
<link rel="stylesheet" href="{REL}03-tokens/tokens.css">
<link rel="stylesheet" href="{REL}04-componentes/components.css">
<link rel="stylesheet" href="../pdf.css">
</head><body>
<div class="pdf bo" data-brand="{b}" data-mode="{mode}">
{cover(b)}{page_text(b,doc)}{page_data(b,doc)}{page_close(b,doc)}
</div></body></html>'''
    name=f"{b}{suf}"
    open(os.path.join(OUT,name+".html"),"w").write(html)
    return name

names=[build(b) for b in BRANDS]+[build("tech","light")]
open(os.path.join(HERE,"muestras.json"),"w").write(str(names).replace("'",'"'))
print(names)
