#!/usr/bin/env python3
"""Genera los mazos de muestra (9 diapositivas 16:9) y se convierten a PDF con render.js.
Uso: python3 generar_muestras.py && node render.js && node check.js
Reutiliza tokens.css, components.css y fuentes autoalojadas."""
import math, os
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"muestras"); os.makedirs(OUT,exist_ok=True)
REL="../../../"
CREST=REL+"06-activos/logos/halo-clan/halo-clan-escudo-provisional.png"
TOTAL=9

def spiral():
    r=[1,1,2,3,5,8,13,21,34]; k=300/(sum(r[-2:])); px=py=0.0; ang=0.0; d="M0 0"
    for rad in r:
        R=rad*k; h=math.radians(ang); nx,ny=-math.sin(h),math.cos(h); cx,cy=px+R*nx,py+R*ny
        vx,vy=px-cx,py-cy; a=math.radians(90)
        ex=cx+vx*math.cos(a)-vy*math.sin(a); ey=cy+vx*math.sin(a)+vy*math.cos(a)
        d+=f" A{R:.1f} {R:.1f} 0 0 1 {ex:.1f} {ey:.1f}"; px,py=ex,ey; ang+=90
    return d
def spiral_svg():
    return f'<svg class="spiral deco" viewBox="-420 -420 840 840" aria-hidden="true"><path d="{spiral()}" fill="none" stroke="url(#sg)" stroke-width="3" transform="translate(-120 60) rotate(200)"/><defs><linearGradient id="sg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F8E7B4"/><stop offset=".5" stop-color="#D4AF60"/><stop offset="1" stop-color="#9A7433"/></linearGradient></defs></svg>'

BR={
 "clan":{"name":"Halo Clan","mark":"HALO CLAN","title":"Código del Clan","cta":"Entra al Clan","btn":"Entrar al Clan"},
 "tech":{"name":"Tecnológica","mark":"ESTEBAN PINEDA","title":"Propuesta de estructura","cta":"Pide la propuesta","btn":"Solicitar propuesta"},
 "dios":{"name":"Di.Os","mark":"ESTEBAN PINEDA","title":"Alimentación","cta":"Instala el Nivel 1.0","btn":"Instalar Nivel 1.0"},
 "brasa":{"name":"Reto 30 días","mark":"ESTEBAN PINEDA","title":"Reto 30 días","cta":"Empieza hoy","btn":"Empezar el reto"},
}
C={
 "clan":{"sec":"Principios","s3":"El Clan es una hermandad de poder","lead":"Pertenencia, lealtad y palabra dada.","bul":[("Calle","La dureza viene de la calle."),("Clase","La elegancia, de la mafia italiana."),("Medida","Nada se vende como espectáculo.")],
   "l":("Lo que se negocia",["Plazos","Formas"]),"r":("Lo que no se negocia",["La palabra dada","La lealtad"]),
   "fig":"III","figcap":"Pilares del Clan: Principios · Equipo · Legado","ct":"Reuniones por periodo · ejemplo","take":"El periodo actual se destaca; los anteriores quedan en tono suave.","q":"Aquí se entra por palabra."},
 "tech":{"sec":"Estructura","s3":"Primero la conclusión","lead":"Qué se propone y por qué, antes que el detalle.","bul":[("Conclusión","Qué se propone y por qué."),("Condiciones","Plazo, comisión y garantías."),("Anexos","Fuentes y supuestos.")],
   "l":("Lo que se mide",["Plazo","Comisión","Spread"]),"r":("Lo que se supone",["Condiciones de mercado","Respuesta del broker"]),
   "fig":"0,42 %","figcap":"Spread · dato de ejemplo","ct":"Spread semanal · ejemplo","take":"El periodo actual se destaca; los anteriores quedan en tono suave.","q":"Tres condiciones. Un plazo. Una respuesta."},
 "dios":{"sec":"Alimentación","s3":"El primer nivel es el sustento","lead":"Lo que te nutre y lo que siembras.","bul":[("Nivel 1.0","Alimentación"),("Nivel 2.0","Avatar"),("Nivel 3.0","Propósito"),("Nivel 4.0","Fortuna")],
   "l":("Hoy",["Lo que entra en ti"]),"r":("Mañana",["Lo que crece"]),
   "fig":"4","figcap":"Niveles del sistema: Alimentación · Avatar · Propósito · Fortuna","ct":"Avance del nivel · ejemplo","take":"El periodo actual se destaca; los anteriores quedan en tono suave.","q":"Como es arriba, es abajo."},
 "brasa":{"sec":"Cumple el mínimo","s3":"Una lista, un avance, un día","lead":"Treinta casillas que se encienden como brasas.","bul":[("Checklist","Lo mínimo del día."),("Mi día","Bloques y horarios."),("Comidas","Lo que sostiene el avance.")],
   "l":("Día normal",["Todo el checklist"]),"r":("Día de supervivencia",["Solo el mínimo"]),
   "fig":"12 / 30","figcap":"Racha · dato de ejemplo","ct":"Días cumplidos por semana · ejemplo","take":"El periodo actual se destaca; los anteriores quedan en tono suave.","q":"Día 12. Cumple el mínimo."},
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
                k,t=c; cls="" if k=="signal" else f" bo-badge--{k}"; tds+=f'<td><span class="bo-badge{cls}">{t}</span></td>'
            else: tds+=f'<td{" class=num" if numcol==i else ""}>{c}</td>'
        trs+=f"<tr>{tds}</tr>"
    return f'<div class="bo-tablewrap"><table class="bo-table"><caption>{cap}</caption><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'

def barchart(b):
    vals=[38,52,47,63,58,81]; W,H=520,190; l,r,t,bm=34,8,16,26
    pw=W-l-r; ph=H-t-bm; n=len(vals); step=pw/n; bw=step*0.58; gid=f"gb-{b}"
    st=('<stop offset="0" style="stop-color:var(--gold-hi)"/><stop offset=".5" style="stop-color:var(--gold)"/><stop offset="1" style="stop-color:var(--gold-lo)"/>' if b=="dios"
        else '<stop offset="0" style="stop-color:var(--signal)"/><stop offset="1" style="stop-color:var(--signal)"/>')
    g=""
    for v in (0,50,100):
        y=t+ph-ph*v/100; g+=f'<line class="ch-grid" x1="{l}" x2="{W-r}" y1="{y:.1f}" y2="{y:.1f}"/><text x="{l-6}" y="{y+4:.1f}" text-anchor="end">{v}</text>'
    bars=""
    for i,v in enumerate(vals):
        x=l+step*i+(step-bw)/2; h=ph*v/100; y=t+ph-h; hi=i==n-1
        fill=f' style="fill:url(#{gid})"' if hi else ""
        bars+=f'<rect class="ch-bar"{fill} x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{h:.1f}" rx="2"/><text x="{x+bw/2:.1f}" y="{H-8}" text-anchor="middle">{i+1}</text>'
        if hi: bars+=f'<text class="ch-val" x="{x+bw/2:.1f}" y="{y-5:.1f}" text-anchor="middle">{v}</text>'
    return f'<svg class="bo-chart" viewBox="0 0 {W} {H}" style="max-width:none" role="img" aria-label="Barras de ejemplo, seis periodos, el último destacado con valor 81"><defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>{g}<line class="ch-axis" x1="{l}" x2="{W-r}" y1="{t+ph}" y2="{t+ph}"/>{bars}</svg>'

def foot(b,n):
    return f'<div class="s-foot deco"><span class="mark"><i></i>{BR[b]["mark"]}</span><span class="pn">{n:02d} / {TOTAL:02d}</span></div>'

def s_cover(b):
    B=BR[b]
    top=f'<div class="c-top"><span class="mark"><i></i>{B["mark"]}</span><span class="s-label s-label--mute">Muestra de formato · Presentación</span></div>'
    bot='<div class="c-bot"><div><b>Versión</b>0.1 · 21 dic 2026</div><div style="text-align:right"><b>Clasificación</b>[Pública / Confidencial]</div></div>'
    if b=="clan":
        return f'<section class="sl cover clan" data-brand="clan"><div class="frame deco"></div><img class="crest deco" src="{CREST}" alt="Escudo del Halo Clan (versión provisional)"><div class="c-mid"><div class="c-rule"></div><h1 class="c-title">{B["title"]}</h1><p class="c-sub">Muestra del formato de presentación</p></div>{bot}</section>'
    if b=="tech":
        return f'<section class="sl cover tech" data-brand="tech">{top}<div class="c-mid"><div class="c-bar"></div><h1 class="c-title">{B["title"]}</h1><p class="c-sub">Muestra del formato de presentación</p><div class="meta">REF · [PENDIENTE]<br>PARA · [DESTINATARIO]<br>ESTADO · BORRADOR</div></div>{bot}</section>'
    if b=="dios":
        return f'<section class="sl cover dios" data-brand="dios"><span class="corner tl deco"></span><span class="corner tr deco"></span><span class="corner bl deco"></span><span class="corner br deco"></span>{spiral_svg()}<div class="c-top" style="justify-content:center"><span class="mark"><i></i>{B["mark"]}</span></div><div class="c-mid"><p class="s-label">Nivel 1.0 · Sistema Operativo Nivel Di.Os</p><div class="c-diamond deco"></div><h1 class="c-title">{B["title"]}</h1><p class="c-sub">Muestra del formato de presentación</p></div>{bot}</section>'
    days="".join(f'<i class="{"on" if i<12 else ""}"></i>' for i in range(30))
    return f'<section class="sl cover brasa" data-brand="brasa">{top}<div class="c-mid"><h1 class="c-title">{B["title"]}</h1><p class="c-sub">Muestra del formato de presentación</p><div class="days deco">{days}</div><p class="s-cap" style="margin-top:21px">Ejemplo: día 12 de 30.</p></div>{bot}</section>'

def s_section(b):
    c=C[b]
    return f'<section class="sl sec">{foot(b,2)}<div class="num deco">01</div><h2 class="s-h1">{c["sec"]}</h2></section>'
def s_content(b):
    c=C[b]; lst="".join(f'<li><b>{a}</b><span>{d}</span></li>' for a,d in c["bul"])
    return f'<section class="sl"><div class="stack"><p class="s-label">01 · {c["sec"]}</p><h2 class="s-h2">{c["s3"]}</h2><p class="s-lead">{c["lead"]}</p><ul class="s-list" style="margin-top:21px">{lst}</ul></div>{foot(b,3)}</section>'
def s_two(b):
    c=C[b]
    def col(t,items,hi):
        li="".join(f"<p class=s-body>{i}</p>" for i in items)
        return f'<div class="col{" hi" if hi else ""}"><h3 class="s-h3">{t}</h3>{li}</div>'
    return f'<section class="sl"><div class="stack"><p class="s-label">02 · Comparación</p><h2 class="s-h2">Dos columnas, una decisión</h2><div class="two" style="margin-top:34px">{col(*c["l"],False)}{col(*c["r"],True)}</div></div>{foot(b,4)}</section>'
def s_big(b):
    c=C[b]
    return f'<section class="sl"><div class="big"><p class="s-label">03 · Cifra</p><div class="fig-wrap"><div class="fig-bar deco"></div><div class="fig">{c["fig"]}</div></div><p class="s-lead">{c["figcap"]}</p></div>{foot(b,5)}</section>'
def s_table(b):
    return f'<section class="sl"><div class="stack"><p class="s-label">04 · Tabla</p><h2 class="s-h2">Lectura por filas</h2><div class="z2" style="width:760px">{table(b)}</div><p class="s-cap">Los estados y cifras de esta diapositiva son de ejemplo.</p></div>{foot(b,6)}</section>'
def s_chart(b):
    c=C[b]
    return f'<section class="sl"><div class="stack"><p class="s-label">05 · Gráfico</p><h2 class="s-h2">{c["ct"]}</h2><div class="chartrow"><div class="z2" style="width:520px">{barchart(b)}</div><div class="stack"><p class="s-body">{c["take"]}</p><p class="s-cap">Datos de ejemplo, no reales.</p></div></div></div>{foot(b,7)}</section>'
def s_quote(b):
    c=C[b]
    return f'<section class="sl"><div class="qt"><div class="rule deco"></div><p class="q">{c["q"]}</p></div>{foot(b,8)}</section>'
def s_close(b):
    B=BR[b]
    seal=f'<img class="seal deco" src="{CREST}" alt="" style="height:620px;width:auto">' if b=="clan" else ""
    return f'<section class="sl"><div class="close"><p class="s-label">06 · Cierre</p><h2 class="s-h1" style="font-size:110px">{B["cta"]}</h2><div class="z2"><button class="bo-btn bo-btn--primary" type="button">{B["btn"]}</button></div><div class="meta"><p class="s-body">[Nombre y apellido] · [Cargo]</p><p class="s-cap">[Correo · WhatsApp]</p></div>{seal}</div>{foot(b,9)}</section>'

def build(b):
    B=BR[b]
    slides="".join(f(b) for f in (s_cover,s_section,s_content,s_two,s_big,s_table,s_chart,s_quote,s_close))
    html=f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><title>{B["title"]} · Muestra de presentación</title>
<link rel="stylesheet" href="{REL}06-activos/fuentes/fuentes.css">
<link rel="stylesheet" href="{REL}03-tokens/tokens.css">
<link rel="stylesheet" href="{REL}04-componentes/components.css">
<link rel="stylesheet" href="../slides.css">
</head><body>
<div class="deck bo" data-brand="{b}">{slides}</div></body></html>'''
    open(os.path.join(OUT,b+".html"),"w").write(html)
names=list(BR); [build(b) for b in names]
open(os.path.join(HERE,"muestras.json"),"w").write('["'+'","'.join(names)+'"]'); print(names)
