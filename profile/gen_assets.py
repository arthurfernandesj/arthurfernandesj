from pathlib import Path
from html import escape

OUT = Path(__file__).parent
BG, PANEL, BORDER = '#081827', '#10263B', '#21445D'
CYAN, BLUE, TEXT, MUTED = '#00BFBF', '#168AAD', '#EAF4F8', '#9CB4C4'


def svg(w, h, body, title=''):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(title)}</title>{body}</svg>'''

def txt(x,y,s,size=16,color=TEXT,weight=400,anchor='start',family='Arial, sans-serif'):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>'

def panel(w,h):
    return f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>'

def save(name, content):
    (OUT/name).write_text(content, encoding='utf-8')

# Header
body = f'''<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{BG}"/><stop offset=".58" stop-color="#0B3855"/><stop offset="1" stop-color="{BLUE}"/></linearGradient><radialGradient id="r"><stop stop-color="{CYAN}" stop-opacity=".28"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient></defs><rect width="1200" height="330" rx="22" fill="url(#g)"/><circle cx="1030" cy="70" r="300" fill="url(#r)"/><path d="M0 270 Q280 210 520 275 T1200 230 V330 H0Z" fill="#00BFBF" opacity=".09"/><path d="M0 290 Q300 240 560 295 T1200 260" fill="none" stroke="{CYAN}" stroke-opacity=".35" stroke-width="2"/>{txt(70,115,'ARTHUR FERNANDES',43,TEXT,800)}{txt(73,158,'ENGENHARIA DE SOFTWARE  /  DESENVOLVEDOR',18,CYAN,700)}{txt(73,211,'Universidade de Brasília  •  CENSIPAM',20,TEXT,500)}{txt(73,250,'Desenvolvimento web, APIs e soluções geoespaciais',16,MUTED,400)}<rect x="73" y="275" width="92" height="5" rx="3" fill="{CYAN}"/>'''
save('header.svg', svg(1200,330,body,'Arthur Fernandes — Engenharia de Software'))

body = f'''<defs><linearGradient id="f" x1="0" x2="1"><stop stop-color="{BLUE}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient></defs><rect width="1200" height="100" rx="18" fill="{BG}"/><path d="M0 2 H1200" stroke="url(#f)" stroke-width="3"/>{txt(600,48,'OBRIGADO PELA VISITA',16,TEXT,700,'middle')}{txt(600,73,'ARTHUR FERNANDES  •  GITHUB',11,MUTED,500,'middle')}'''
save('footer.svg',svg(1200,100,body,'Obrigado pela visita'))

# Section title assets
sections = [('title-about.svg','01 / SOBRE'),('title-wins.svg','02 / EXPERIÊNCIA'),('title-projects.svg','03 / PROJETOS'),('title-building.svg','04 / EM DESENVOLVIMENTO'),('title-stack.svg','05 / TECNOLOGIAS'),('title-stats.svg','06 / ATIVIDADE'),('title-contact.svg','07 / CONTATO')]
for fn,label in sections:
    b = f'<rect x="0" y="8" width="7" height="34" rx="3" fill="{CYAN}"/>{txt(24,33,label,22,TEXT,700)}<path d="M260 25 H1180" stroke="{BORDER}" stroke-width="2"/>'
    save(fn,svg(1200,52,b,label))

# About card
b = panel(1200,190)+f'<circle cx="75" cy="72" r="27" fill="{CYAN}" fill-opacity=".15" stroke="{CYAN}"/>{txt(75,80,"AF",20,CYAN,700,"middle")}{txt(125,58,"ESTUDANTE DE ENGENHARIA DE SOFTWARE · UnB",20,TEXT,700)}{txt(125,91,"Estagiário em Engenharia de Software · CENSIPAM",16,CYAN,600)}{txt(35,137,"Desenvolvimento Full Stack, aplicações web, APIs, bancos de dados e",15,MUTED)}{txt(35,163,"soluções geoespaciais. Interesse em construir software útil e bem estruturado.",15,MUTED)}'
save('about-card.svg',svg(1200,190,b,'Sobre Arthur Fernandes'))

# Experience / achievements card without unverified awards
b = panel(1200,150)+f'{txt(34,48,"EXPERIÊNCIA PROFISSIONAL",13,CYAN,700)}{txt(34,82,"CENSIPAM",22,TEXT,700)}{txt(34,108,"Estágio em Engenharia de Software",15,MUTED)}<path d="M590 35 V118" stroke="{BORDER}"/>{txt(630,48,"FORMAÇÃO",13,CYAN,700)}{txt(630,82,"Universidade de Brasília",22,TEXT,700)}{txt(630,108,"Bacharelado em Engenharia de Software",15,MUTED)}'
save('achievements.svg',svg(1200,150,b,'Experiência e formação'))

projects = {
 'project-sipam-qbrn':('SIPAM / QBRN','Sistema geoespacial para apoio à resposta a emergências DQBRN','PHP  •  Laravel  •  Python  •  PostGIS','PROJETO PROFISSIONAL · ACESSO RESTRITO'),
 'project-lumina':('LUMINA','Análise de sentimentos relacionados à plataforma Brasil Participativo','Python  •  Análise de dados','PROJETO ACADÊMICO'),
 'project-imc':('APLICATIVO IMC','Aplicação mobile para cálculo do Índice de Massa Corporal','React Native  •  JavaScript','PROJETO PESSOAL / ACADÊMICO'),
 'project-requisitos':('ENGENHARIA DE REQUISITOS','Projeto acadêmico de levantamento e documentação de requisitos','Engenharia de Software  •  Documentação','PROJETO ACADÊMICO')
}
for name,(title,desc,tags,kind) in projects.items():
    b = panel(580,210)+f'<rect x="22" y="22" width="5" height="166" rx="2" fill="{CYAN}"/>{txt(48,58,title,19,TEXT,700)}{txt(48,96,desc[:57],13,MUTED)}{txt(48,117,desc[57:],13,MUTED)}<rect x="48" y="139" width="490" height="28" rx="8" fill="{BG}" stroke="{BORDER}"/>{txt(62,158,tags,11,CYAN,600)}{txt(48,192,kind,10,MUTED,600)}'
    save(name+'.svg',svg(580,210,b,title))

# Branded static cards for data visualizations; gen_stats.py refreshes available profile/repo metrics.
for fn,title,sub in [
 ('stats.svg','ESTATÍSTICAS DO GITHUB','Resumo público do perfil e dos repositórios'),
 ('langs.svg','LINGUAGENS DOS REPOSITÓRIOS','Distribuição calculada a partir das linguagens dos repositórios públicos'),
 ('heatmap.svg','CONTRIBUIÇÕES','Atividade de contribuições do perfil no GitHub'),
 ('heatmap-3d.svg','CONTRIBUIÇÕES · VISÃO 3D','Visualização complementar da atividade')]:
    b = panel(1200,170)+txt(34,58,title,17,CYAN,700)+txt(34,92,sub,15,TEXT)+txt(34,132,'Execute profile/gen_stats.py com GH_TOKEN para atualizar os dados disponíveis.',12,MUTED)
    save(fn,svg(1200,170,b,title))

print('SVG assets generated in', OUT)
