"""Gera os SVGs estáticos do perfil (banner, títulos, cards).

Uso: python profile/gen_assets.py   (gera tudo dentro de profile/)
"""
from pathlib import Path

from theme import (BG, BORDER, CYAN, GOLD, GREEN, MONO, MUTED, ORANGE, PANEL, PANEL2, PINK, SANS,
                   SILVER, TEXT, VIOLET, VIOLET2, chips, corners, esc, svg, text)

OUT = Path(__file__).parent


def save(name, content):
    (OUT / name).write_text(content, encoding="utf-8")


# ----------------------------------------------------------------- header
def header():
    W, H = 1200, 360
    phrases = [
        "automatizando ETL e análise com Python",
        "trabalhando com dados geoespaciais",
        "consultando PostgreSQL e PostGIS",
        "desenvolvendo aplicações full-stack",
    ]
    # cada frase: digita (1.2s), fica, apaga — ciclo total
    slot, total = 3.5, 3.5 * len(phrases)
    typer = []
    for i, p in enumerate(phrases):
        a = i * slot / total
        b = (i * slot + 1.3) / total
        c = (i * slot + slot - 0.35) / total
        d = (i * slot + slot) / total
        wfull = len(p) * 11.3 + 4
        kt = sorted({0.0, a, b, c, d, 1.0})
        vals = []
        for k in kt:
            if k < a or k >= d:
                vals.append(0)
            elif k < b:
                vals.append(0 if k == a else wfull)
            elif k <= c:
                vals.append(wfull)
            else:
                vals.append(0)
        typer.append(
            f'<clipPath id="ty{i}"><rect x="96" y="226" height="34" width="0">'
            f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" calcMode="linear" '
            f'keyTimes="{";".join(f"{k:.4f}" for k in kt)}" values="{";".join(str(round(v, 1)) for v in vals)}"/>'
            f"</rect></clipPath>"
        )
    typer_txt = "".join(
        f'<g clip-path="url(#ty{i})">'
        + text(96, 250, p, 19, TEXT, MONO)
        + "</g>"
        for i, p in enumerate(phrases)
    )

    code = [
        ("const", " arthur", " = {", None),
        ("  local", ": ", '"Brasília, DF"', ","),
        ("  estudo", ": ", '"Engenharia de Software · UnB"', ","),
        ("  atuação", ": ", '"Engenharia de Software · Censipam"', ","),
        ("  foco", ": ", '["dados", "ETL", "geoespacial"]', ","),
        ("  stack", ": ", '["Python", "PostgreSQL", "PostGIS", "Docker"]', ","),
        ("}", "", "", None),
    ]
    lines = []
    for i, (k, sep, v, end) in enumerate(code):
        y = 128 + i * 25
        delay = 0.6 + i * 0.22
        if i == 0:
            spans = (f'<tspan fill="{PINK}">const</tspan><tspan fill="{TEXT}"> arthur</tspan>'
                     f'<tspan fill="{MUTED}"> = {{</tspan>')
        elif k == "}":
            spans = f'<tspan fill="{MUTED}">}}</tspan>'
        else:
            spans = (f'<tspan fill="{CYAN}">{esc(k)}</tspan><tspan fill="{MUTED}">{esc(sep)}</tspan>'
                     f'<tspan fill="{GREEN}">{esc(v)}</tspan><tspan fill="{MUTED}">{esc(end or "")}</tspan>')
        lines.append(
            f'<text x="742" y="{y}" font-family="{MONO}" font-size="13.5" opacity="0" xml:space="preserve">{spans}'
            f'<animate attributeName="opacity" from="0" to="1" dur=".35s" begin="{delay:.2f}s" fill="freeze"/></text>'
            f'<text x="722" y="{y}" font-family="{MONO}" font-size="12" fill="#3b4058" text-anchor="end">{i+1}</text>'
        )

    body = f"""
<defs>
  <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.1" fill="{VIOLET}" fill-opacity=".10"/>
  </pattern>
  <radialGradient id="g1" cx=".16" cy=".2" r=".55"><stop offset="0" stop-color="{VIOLET2}" stop-opacity=".30"/><stop offset="1" stop-color="{VIOLET2}" stop-opacity="0"/></radialGradient>
  <radialGradient id="g2" cx=".85" cy=".9" r=".5"><stop offset="0" stop-color="{CYAN}" stop-opacity=".16"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
  <linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="{VIOLET}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
  <clipPath id="rv"><rect x="0" y="0" width="0" height="{H}"><animate attributeName="width" from="0" to="700" dur="1.3s" begin=".15s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".2 .7 .2 1"/></rect></clipPath>
  <style>@keyframes bl{{50%{{opacity:0}}}} .cur{{animation:bl 1s steps(1) infinite}}</style>
  {''.join(typer)}
</defs>
<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#dots)"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#g1)"/>
<rect width="{W}" height="{H}" rx="14" fill="url(#g2)"/>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{BORDER}"/>

<circle cx="66" cy="52" r="4.5" fill="{GREEN}"><animate attributeName="opacity" values="1;.25;1" dur="1.8s" repeatCount="indefinite"/></circle>
{text(80, 57, "~/arthurfernandesj  ·  online  ·  Brasília, DF", 12.5, MUTED, MONO, 400, "start", 'letter-spacing="1.5"')}

<g clip-path="url(#rv)">
{text(58, 150, "Arthur Fernandes Silva de Jesus", 44, "url(#name)", SANS, 800, "start", 'letter-spacing="-1"')}
</g>
<rect x="62" y="170" width="0" height="4" rx="2" fill="{VIOLET}"><animate attributeName="width" from="0" to="120" dur=".9s" begin=".9s" fill="freeze"/></rect>
<rect x="188" y="170" width="0" height="4" rx="2" fill="{CYAN}"><animate attributeName="width" from="0" to="36" dur=".6s" begin="1.3s" fill="freeze"/></rect>
{text(62, 206, "ENG. DE SOFTWARE · DADOS · FULL-STACK", 14, VIOLET, MONO, 600, "start", 'letter-spacing="2.5"')}

{text(64, 250, "›", 22, GREEN, MONO, 700)}
{typer_txt}
<g transform="translate(64 290)">
  {text(0, 0, "PYTHON · ETL · POSTGIS · DESENVOLVIMENTO WEB", 12, MUTED, MONO, 400, "start", 'letter-spacing="2.5"')}
</g>

<g>
  <rect x="690" y="70" width="456" height="224" rx="12" fill="{PANEL}" stroke="{BORDER}"/>
  <path d="M690 82 a12 12 0 0 1 12 -12 h432 a12 12 0 0 1 12 12 v18 h-456z" fill="{PANEL2}"/>
  <circle cx="710" cy="86" r="5.5" fill="#ff5f57"/><circle cx="728" cy="86" r="5.5" fill="#febc2e"/><circle cx="746" cy="86" r="5.5" fill="#28c840"/>
  {text(918, 90, "arthur.py", 12, MUTED, MONO, 400, "middle")}
  {''.join(lines)}
  <rect x="756" y="{128 + 6*25 - 13}" width="9" height="16" fill="{VIOLET}" class="cur" opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".1s" begin="2.2s" fill="freeze"/></rect>
</g>
"""
    save("header.svg", svg(W, H, body, "Arthur Fernandes Silva de Jesus — Engenharia de Software na UnB"))


# ----------------------------------------------------------------- titles
def title(slug, num, cmd, tag):
    W, H = 880, 50
    body = f"""
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="{PANEL}" stroke="{BORDER}"/>
<rect x="0" y="12" width="4" height="26" rx="2" fill="{VIOLET}"/>
{text(22, 31, num, 13, VIOLET, MONO, 700)}
<text x="52" y="31" font-family="{MONO}" font-size="15"><tspan fill="{GREEN}">arthur@github</tspan><tspan fill="{MUTED}">:</tspan><tspan fill="{CYAN}">~</tspan><tspan fill="{MUTED}">$ </tspan><tspan fill="{TEXT}" font-weight="700">{esc(cmd)}</tspan></text>
<rect x="{52 + (len("arthur@github:~$ ") + len(cmd)) * 9.05 + 4}" y="18" width="9" height="17" fill="{VIOLET}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>
{text(W - 22, 30, tag, 11, MUTED, MONO, 400, "end", 'letter-spacing="2"')}
"""
    save(f"title-{slug}.svg", svg(W, H, body, f"{num} / {cmd}"))


# ----------------------------------------------------------------- about
def about():
    W, H = 880, 330
    para = [
        "Estudante de Engenharia de Software na Universidade de Brasília (UnB),",
        "e estagiário no Censipam, trabalhando com dados geoespaciais,",
        "ETL e análise usando Python, PostgreSQL e PostGIS.",
    ]
    rows = [
        ("ATUAÇÃO", "Estagiário de Engenharia de Software · Censipam", CYAN),
        ("FORMAÇÃO", "Engenharia de Software · Universidade de Brasília", VIOLET),
        ("EXPERIÊNCIA", "CJR · Finatec · Monitoria acadêmica na UnB", GREEN),
        ("FOCO", "Dados · ETL · Geoespacial · Full-stack", PINK),
    ]
    out = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>',
           corners(W, H)]
    out.append(f"""<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="12"/></clipPath>
<linearGradient id="sc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0"/><stop offset="1" stop-color="{VIOLET}" stop-opacity=".08"/></linearGradient></defs>
<g clip-path="url(#c)"><rect x="0" y="-70" width="{W}" height="70" fill="url(#sc)"><animateTransform attributeName="transform" type="translate" values="0 0;0 {H+70}" dur="7s" repeatCount="indefinite"/></rect></g>""")
    for i, l in enumerate(para):
        out.append(text(40, 52 + i * 28, l, 18, TEXT))
    out.append(f'<line x1="40" y1="134" x2="{W-40}" y2="134" stroke="{BORDER}"/>'
               f'<rect x="40" y="132" width="0" height="4" rx="2" fill="{VIOLET}"><animate attributeName="width" from="0" to="56" dur="1s" begin=".3s" fill="freeze"/></rect>')
    for i, (k, v, c) in enumerate(rows):
        y = 172 + i * 32
        d = 0.4 + i * 0.15
        out.append(
            f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".4s" begin="{d:.2f}s" fill="freeze"/>'
            f'<rect x="42" y="{y-10}" width="8" height="8" fill="{c}" transform="rotate(45 46 {y-6})"/>'
            + text(64, y - 1, k, 12, c, MONO, 700, "start", 'letter-spacing="2"')
            + text(200, y, v, 16, TEXT)
            + "</g>"
        )
    save("about-card.svg", svg(W, H, "\n".join(out), "Sobre Arthur Fernandes Silva de Jesus"))


def experience_card():
    W, row_h, gap = 880, 116, 10
    entries = [
        ("Estagiário de Engenharia de Software", "Censipam · Ministério da Defesa", "dez/2025 — atual",
         "Automação de extração e integração de dados com Python; análise geoespacial em PostgreSQL/PostGIS; ETL, dashboards e ambientes Docker.", CYAN),
        ("Trainee de Engenharia de Software", "Empresa Júnior de Computação · CJR", "jun/2025 — ago/2025",
         "Desenvolvimento full-stack com Next.js, NestJS, React, Tailwind CSS, Prisma ORM e SQLite; colaboração com Git e métodos ágeis.", VIOLET),
        ("Bolsista de Engenharia de Software", "Finatec · aplicativo UnBTV", "abr/2024 — nov/2024",
         "Implementação de funcionalidades front-end com Angular e correção de bugs para melhorar estabilidade e desempenho.", GREEN),
        ("Monitor acadêmico", "Universidade de Brasília · UnB", "2023 — 2025",
         "Apoio em Algoritmos, Cálculo I e Matemática Discreta, com resolução de exercícios e esclarecimento de conceitos.", ORANGE),
    ]
    H = 24 + len(entries) * row_h + (len(entries) - 1) * gap
    out = []
    for i, (role, org, period, desc, color) in enumerate(entries):
        y = 12 + i * (row_h + gap)
        out.append(f'<rect x=".5" y="{y+.5}" width="{W-1}" height="{row_h-1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>')
        out.append(f'<rect x="1" y="{y+16}" width="4" height="{row_h-32}" rx="2" fill="{color}"/>')
        out.append(text(24, y+32, role, 17, TEXT, SANS, 700))
        out.append(text(W-24, y+30, period, 12, color, MONO, 600, "end"))
        out.append(text(24, y+54, org, 12, MUTED, MONO, 500))
        words, lines, current = desc.split(), [], ""
        for word in words:
            candidate = (current + " " + word).strip()
            if len(candidate) > 115 and current:
                lines.append(current)
                current = word
            else:
                current = candidate
        if current:
            lines.append(current)
        for j, line in enumerate(lines[:2]):
            out.append(text(24, y+81+j*18, line, 13, "#b9bccb"))
    save("experience-card.svg", svg(W, H, "\n".join(out), "Experiência profissional e acadêmica de Arthur Fernandes"))


def projects_card():
    W, H, gap = 880, 256, 20
    cw = (W - gap) / 2
    projects = [
        ("CENSIPAM", "Plataforma de Simulação de Incidentes Críticos",
         "Sistema de missão crítica para simulações em tempo real e gerenciamento de cenários complexos de contingência. Atuação em arquitetura de software, consistência de dados e treinamento operacional.", CYAN),
        ("DEMO", "Sistema de Atividades Operacionais",
         "Aplicação web para registrar e acompanhar atividades da Diretoria Operacional do Censipam, com filtros por coordenação, natureza e mês, dashboards e geração de relatórios.", VIOLET),
    ]
    out = []
    for i, (label, name, desc, color) in enumerate(projects):
        x = i * (cw + gap)
        out.append(f'<rect x="{x+.5}" y=".5" width="{cw-1}" height="{H-1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>')
        out.append(f'<rect x="{x}" y="0" width="{cw}" height="4" rx="2" fill="{color}"/>')
        out.append(text(x+24, 34, label, 11, color, MONO, 700, "start", 'letter-spacing="2"'))
        words, lines, current = name.split(), [], ""
        for word in words:
            candidate = (current + " " + word).strip()
            if len(candidate) > 34 and current:
                lines.append(current)
                current = word
            else:
                current = candidate
        if current:
            lines.append(current)
        for j, line in enumerate(lines[:2]):
            out.append(text(x+24, 68+j*25, line, 19, TEXT, SANS, 700))
        words, lines, current = desc.split(), [], ""
        for word in words:
            candidate = (current + " " + word).strip()
            if len(candidate) > 48 and current:
                lines.append(current)
                current = word
            else:
                current = candidate
        if current:
            lines.append(current)
        base_y = 126 if len(lines) > 2 else 112
        for j, line in enumerate(lines[:5]):
            out.append(text(x+24, base_y+j*22, line, 13, "#b9bccb"))
    save("projects-card.svg", svg(W, H, "\n".join(out), "Projetos de software de Arthur Fernandes"))


def stack_card():
    W, H = 880, 338
    groups = [
        ("LINGUAGENS", "Python · SQL · JavaScript · TypeScript · PHP · HTML · CSS", CYAN),
        ("DADOS E GEOESPACIAL", "ETL · PostgreSQL · PostGIS · análise de dados · sensoriamento remoto · dashboards", VIOLET),
        ("BACK-END E BANCO DE DADOS", "NestJS · Prisma ORM · Flask · MySQL · SQLite", GREEN),
        ("FRONT-END", "Angular · Next.js · React · Tailwind CSS · Bootstrap", PINK),
        ("FERRAMENTAS E MÉTODOS", "Git · GitHub · GitLab · Docker · Postman · Scrum · Kanban", ORANGE),
    ]
    out = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>', corners(W, H)]
    row_h, gap, top = 53, 8, 18
    for i, (label, items, color) in enumerate(groups):
        y = top + i * (row_h + gap)
        out.append(f'<rect x="18" y="{y}" width="{W-36}" height="{row_h}" rx="9" fill="{PANEL2}" stroke="{BORDER}"/>')
        out.append(text(34, y+22, label, 10.5, color, MONO, 700, "start", 'letter-spacing="1.7"'))
        out.append(text(34, y+42, items, 13, TEXT, MONO, 400))
    save("stack-card.svg", svg(W, H, "\n".join(out), "Tecnologias e ferramentas de Arthur Fernandes"))


def contact_card():
    W, H = 880, 118
    body = f'''<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>
<rect x="1" y="18" width="4" height="82" rx="2" fill="{VIOLET}"/>
{text(28, 43, "Entre em contato para conversar sobre tecnologia, dados e projetos.", 16, TEXT, SANS, 600)}
{text(28, 82, "arthurfsjesus@gmail.com", 13, CYAN, MONO, 600)}
{text(852, 82, "LINKEDIN  ·  CURRÍCULO  ·  GITHUB", 11, MUTED, MONO, 600, "end", 'letter-spacing="1.5"')}'''
    save("contact-card.svg", svg(W, H, body, "Contato de Arthur Fernandes"))


# ----------------------------------------------------------------- footer
def footer():
    W, H = 1200, 150
    body = f"""
<defs><linearGradient id="w" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET2}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient></defs>
<path fill="url(#w)" fill-opacity=".18" d="M0 70 C 200 30 400 110 600 70 S 1000 30 1200 70 V150 H0Z">
  <animate attributeName="d" dur="9s" repeatCount="indefinite" values="M0 70 C 200 30 400 110 600 70 S 1000 30 1200 70 V150 H0Z;M0 80 C 200 110 400 30 600 80 S 1000 110 1200 60 V150 H0Z;M0 70 C 200 30 400 110 600 70 S 1000 30 1200 70 V150 H0Z"/></path>
<path fill="url(#w)" fill-opacity=".35" d="M0 100 C 250 80 450 130 650 100 S 1000 80 1200 105 V150 H0Z">
  <animate attributeName="d" dur="7s" repeatCount="indefinite" values="M0 100 C 250 80 450 130 650 100 S 1000 80 1200 105 V150 H0Z;M0 105 C 250 125 450 85 650 108 S 1000 125 1200 95 V150 H0Z;M0 100 C 250 80 450 130 650 100 S 1000 80 1200 105 V150 H0Z"/></path>
<text x="600" y="34" text-anchor="middle" font-family="{MONO}" font-size="14"><tspan fill="{GREEN}">✓</tspan><tspan fill="{MUTED}">  build passed · </tspan><tspan fill="{TEXT}">obrigado pela visita</tspan><tspan fill="{VIOLET}"> ▌</tspan></text>
"""
    save("footer.svg", svg(W, H, body, "Obrigado pela visita"))


if __name__ == "__main__":
    header()
    for slug, num, cmd, tag in [
        ("about", "01", "whoami", "SOBRE"),
        ("experience", "02", "cat experiencia.log", "EXPERIÊNCIA"),
        ("projects", "03", "ls projetos/ --destaque", "PROJETOS"),
        ("stack", "04", "cat stack.json", "TECNOLOGIAS"),
        ("stats", "05", "git log --stat --all", "ATIVIDADE"),
        ("contact", "06", "./contato.sh", "CONTATO"),
    ]:
        title(slug, num, cmd, tag)
    about()
    experience_card()
    projects_card()
    stack_card()
    contact_card()
    footer()
    print("ok")
