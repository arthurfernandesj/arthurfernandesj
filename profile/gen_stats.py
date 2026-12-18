"""Atualiza cards simples com dados públicos do GitHub.

Uso (Linux/macOS):
  export GH_TOKEN=seu_token_github
  python profile/gen_stats.py

O token é usado somente para consultar a API GraphQL do GitHub. Não o publique.
"""
import json, os, urllib.request
from pathlib import Path

OUT = Path(__file__).parent
USER = 'arthurfernandesj'
TOKEN = os.environ.get('GH_TOKEN')
if not TOKEN:
    raise SystemExit('Defina GH_TOKEN antes de executar. Nenhum arquivo foi alterado.')

query = '''query($login:String!){ user(login:$login){ name login repositories( first:100, ownerAffiliations:OWNER, privacy:PUBLIC ){ totalCount nodes { name primaryLanguage { name } stargazerCount forkCount } } contributionsCollection { contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } } } } }'''
payload = json.dumps({'query':query,'variables':{'login':USER}}).encode()
req = urllib.request.Request('https://api.github.com/graphql', data=payload, headers={
    'Authorization':f'Bearer {TOKEN}', 'Content-Type':'application/json', 'User-Agent':'arthur-github-profile'
})
with urllib.request.urlopen(req, timeout=30) as response:
    data = json.load(response)
if data.get('errors'):
    raise SystemExit('Erro na API GitHub: '+str(data['errors']))
u = data['data']['user']
repos = u['repositories']['nodes']
stars = sum(r['stargazerCount'] for r in repos)
forks = sum(r['forkCount'] for r in repos)
langs = {}
for r in repos:
    lang = r.get('primaryLanguage')
    if lang:
        langs[lang['name']] = langs.get(lang['name'],0)+1
calendar = u['contributionsCollection']['contributionCalendar']
contrib = calendar['totalContributions']

# Update the metric card while keeping all text escaped for valid SVG.
def esc(s):
    return str(s).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def card(title, lines):
    body = ['<rect x="1" y="1" width="1198" height="168" rx="18" fill="#10263B" stroke="#21445D" stroke-width="2"/>',
            f'<text x="34" y="48" fill="#00BFBF" font-family="Arial" font-size="17" font-weight="700">{esc(title)}</text>']
    for i,line in enumerate(lines):
        body.append(f'<text x="34" y="88" fill="#EAF4F8" font-family="Arial" font-size="16">{esc(line)}</text>' if i == 0 else f'<text x="34" y="{88+i*30}" fill="#9CB4C4" font-family="Arial" font-size="14">{esc(line)}</text>')
    return '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="170" viewBox="0 0 1200 170">'+''.join(body)+'</svg>'

(OUT/'stats.svg').write_text(card('ESTATÍSTICAS DO GITHUB',[
    f"{u['login']}  ·  {u['repositories']['totalCount']} repositórios públicos  ·  {stars} stars  ·  {forks} forks",
    f"{contrib} contribuições no período disponibilizado pela API do GitHub"
]),encoding='utf-8')
ranked = sorted(langs.items(), key=lambda x:x[1], reverse=True)
(OUT/'langs.svg').write_text(card('LINGUAGENS DOS REPOSITÓRIOS',[
    '  ·  '.join(f'{k}: {v} repositório(s)' for k,v in ranked[:8]) or 'Sem linguagens públicas identificadas.'
]),encoding='utf-8')
(OUT/'heatmap.svg').write_text(card('CONTRIBUIÇÕES',[
    f'{contrib} contribuições no calendário retornado pela API do GitHub.',
    'O mapa diário detalhado pode ser consultado diretamente na aba Contributions do perfil.'
]),encoding='utf-8')
(OUT/'heatmap-3d.svg').write_text(card('CONTRIBUIÇÕES · VISÃO 3D',[
    'Card de atividade em estilo complementar. Não representa uma série 3D diária.',
    'Consulte a aba Contributions do GitHub para visualizar o calendário diário.'
]),encoding='utf-8')
print('Cards de estatísticas atualizados.')
