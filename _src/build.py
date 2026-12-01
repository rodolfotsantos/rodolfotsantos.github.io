#!/usr/bin/env python3
"""
Gera as páginas HTML do portfólio.

Uso:  python3 _src/build.py
O conteúdo de cada case fica em _src/cases.py; os textos da home e do
"Sobre" ficam aqui embaixo. Depois de rodar, os .html da raiz são
recriados. A pasta _src não é publicada pelo GitHub Pages.
"""
from pathlib import Path
import html as H

import json

from cases import CASES, ORDER

GLYPHS = json.loads((Path(__file__).resolve().parent / "glyphs.json").read_text(encoding="utf-8"))


def fit(text, pad=0.12):
    """Largura da palavra mais longa (em 'em') na fonte display, para o título
    ocupar a largura da tela sem quebrar palavra."""
    words = text.upper().split()
    return round(max(sum(GLYPHS.get(ch, 0.75) for ch in w) for w in words) + pad, 3)

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://rodolfotsantos.github.io"
LINKEDIN = "https://www.linkedin.com/in/rodolfotsantos/"
DRIBBBLE = "https://dribbble.com/rodolfotsantos"
ROLE_NOW = "Senior Product Designer no Grupo SBF"
TOTAL = len(ORDER)

ARROW = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
         'stroke-linecap="square" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>')
EXTERNAL = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
            'stroke-linecap="square" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>')
NEW_TAB = '<span class="visually-hidden"> (abre em nova aba)</span>'


def esc(s):
    return H.escape(s, quote=True)


def n2(i):
    return f"{i:02d}"


def img(base, widths, alt, sizes, eager=False, ratio=None):
    """<img> responsivo a partir dos .webp gerados em assets/img."""
    srcset = ", ".join(f"assets/img/{base}-{w}.webp {w}w" for w in widths)
    w = widths[-1]
    attrs = [f'src="assets/img/{base}-{widths[0]}.webp"', f'srcset="{srcset}"',
             f'sizes="{sizes}"', f'alt="{esc(alt)}"']
    if ratio:
        attrs += [f'width="{w}"', f'height="{round(w / ratio)}"']
    attrs.append('fetchpriority="high"' if eager else 'loading="lazy"')
    attrs.append('decoding="async"')
    return "<img " + " ".join(attrs) + ">"


def thumb(slug, sizes="(max-width: 900px) 100vw, 50vw", eager=False):
    return img(f"cases/{slug}-thumb", [800, 1400], CASES[slug]["thumb_alt"], sizes,
               eager=eager, ratio=1668 / 1120)


def split(text):
    """Quebra um título em linhas (palavras) e letras para a animação de entrada.
    O texto completo fica num aria-label; as letras são escondidas do leitor de tela."""
    lines = []
    for word in text.split(" "):
        chars = "".join(f'<span class="char">{esc(ch)}</span>' for ch in word)
        lines.append(f'<span class="line" aria-hidden="true">{chars}</span>')
    return "".join(lines)


# ------------------------------------------------------------------ layout

def header(current):
    def link(href, label, key, extra=""):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}>{label}{extra}</a>'
    return f"""<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
<header class="site-header" data-header>
  <a class="brand" href="./" aria-label="Rodolfo Santos, página inicial"><span class="dot" aria-hidden="true"></span>Rodolfo Santos</a>
  <p class="clock mono" aria-hidden="true">São Paulo, BR — <span data-clock>--:--</span></p>
  <nav class="nav" aria-label="Principal">
    {link("cases.html", "Cases", "cases", f'<sup>({n2(TOTAL)})</sup>')}
    {link("sobre.html", "Sobre", "sobre")}
    <a href="{LINKEDIN}" target="_blank" rel="noopener">Contato{NEW_TAB}</a>
  </nav>
</header>"""


def contact_block():
    return f"""<section class="contact" aria-labelledby="contato-titulo">
  <p class="label">(Contato)</p>
  <h2 id="contato-titulo" class="display fit" style="margin-top:1.25rem;--fit:{fit("Conversar?")};--max:13.5rem"><a href="{LINKEDIN}" target="_blank" rel="noopener">Vamos conversar?{NEW_TAB}</a></h2>
  <div class="contact-row">
    <p class="label">Me chama no LinkedIn</p>
    <div>
      <p>Quer ver algum case em detalhes ou trocar uma ideia sobre produto? Respondo por lá.</p>
      <div class="contact-links">
        <a class="u-link" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn {EXTERNAL}{NEW_TAB}</a>
        <a class="u-link" href="{DRIBBBLE}" target="_blank" rel="noopener">Dribbble {EXTERNAL}{NEW_TAB}</a>
      </div>
    </div>
  </div>
</section>"""


FOOTER = f"""<footer class="site-footer mono">
  <p>© <span data-year>2026</span> Rodolfo Santos</p>
  <p class="clock">São Paulo — <span data-clock>--:--</span></p>
  <nav aria-label="Rodapé">
    <a href="./">Início</a>
    <a href="cases.html">Cases</a>
    <a href="sobre.html">Sobre</a>
    <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
  </nav>
</footer>"""


def page(*, filename, title, description, current, body,
         og_image="assets/img/cases/tarefas-thumb-1400.webp", with_contact=True):
    url = SITE + "/" + ("" if filename == "index.html" else filename)
    base = '<base href="/">\n' if filename == "404.html" else ""
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
{base}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{og_image}">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f3f3f0">
<link rel="icon" href="assets/img/favicon.png" type="image/png">
<link rel="preload" href="assets/fonts/archivo-latin-standard-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/geist-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
<script>document.documentElement.classList.add("js")</script>
<script src="assets/js/lenis.min.js" defer></script>
<script src="assets/js/site.js" defer></script>
</head>
<body>
{header(current)}
<main id="conteudo" tabindex="-1">
{body}
</main>
{contact_block() if with_contact else ""}
{FOOTER}
</body>
</html>
"""
    (ROOT / filename).write_text(doc, encoding="utf-8")
    print("ok", filename)


# ------------------------------------------------------------------ blocos

def panel(slug, i, eager=False, heading="h3"):
    c = CASES[slug]
    kind = "Estudo completo" if c.get("sections") else "Resumo dos resultados"
    return f"""<li class="panel" data-cursor>
  <div class="panel-top">
    <div>
      <{heading} class="display"><a href="{slug}.html">{c["title"]}</a></{heading}>
      <span class="tag label">({n2(i + 1)}) {kind}</span>
    </div>
    <dl class="spec mono">
      <dt>Empresa</dt><dd>{c["company"]}</dd>
      <dt>Ano</dt><dd>{c["year"]}</dd>
      <dt>Resultado</dt><dd>{c["key"][0]}</dd>
    </dl>
  </div>
  <div class="panel-media" data-reveal style="view-transition-name: vt-{slug}">{thumb(slug, eager=eager)}</div>
  <div class="panel-foot">
    <p>{c["summary"]}</p>
    <span class="btn-box" aria-hidden="true">Ver case {ARROW}</span>
  </div>
</li>"""


def panels(heading="h3"):
    items = "\n".join(panel(s, i, eager=(i < 2), heading=heading) for i, s in enumerate(ORDER))
    return f'<ul class="panels" aria-label="Cases">\n{items}\n</ul>'


def metrics(items, label):
    cells = "\n".join(f"<div><dt data-count>{a}</dt><dd>{b}</dd></div>" for a, b in items)
    return f'<dl class="metrics" aria-label="{label}">\n{cells}\n</dl>'


# ------------------------------------------------------------------ páginas

def build_home():
    body = f"""<section class="hero" aria-labelledby="hero-titulo">
  <div class="hero-top label">
    <p>(Portfólio {2026})</p>
    <p>{ROLE_NOW}</p>
  </div>
  <h1 id="hero-titulo" class="hero-name display fit" style="--fit:{fit("Rodolfo")};--max:19rem" data-split aria-label="Rodolfo Santos">{split("Rodolfo Santos")}</h1>
  <div class="hero-bottom mono">
    <p>Product design · 10+ anos</p>
    <p>São Paulo, Brasil</p>
    <p><a href="#cases">Ver cases ↓</a></p>
  </div>
</section>

<section class="row" aria-labelledby="sobre-t">
  <h2 id="sobre-t" class="label">(Sobre)</h2>
  <div>
    <p class="statement" data-scrub>Olá, me chamo Rodolfo, pai da Luiza e Senior Product Designer no Grupo SBF. Há mais de 10 anos transformo problemas complexos em produtos simples, com resultado medido em números.</p>
    <p class="statement-link"><a class="u-link" href="sobre.html">Minha trajetória {ARROW}</a></p>
  </div>
</section>

<section aria-labelledby="empresas-t">
  <h2 id="empresas-t" class="visually-hidden">Empresas</h2>
  <ul class="companies">
    <li><span class="label">Atual</span><b>Grupo SBF</b></li>
    <li><span class="label">Atual</span><b>Centauro</b></li>
    <li><span class="label">2022</span><b>Stone</b></li>
    <li><span class="label">2022 – 2023</span><b>Pagar.me</b></li>
    <li><span class="label">2022</span><b>Darwin</b></li>
    <li><span class="label">2015 – 2022</span><b>Loggi</b></li>
  </ul>
</section>

<section id="cases" aria-labelledby="cases-titulo">
  <div class="sec-head">
    <h2 id="cases-titulo" class="display">Cases<sup>({n2(TOTAL)})</sup></h2>
    <p>Primeiro os estudos completos, com processo e decisões. Depois, os resultados em resumo.</p>
  </div>
  {panels()}
</section>"""
    page(filename="index.html", title="Rodolfo Santos — Senior Product Designer",
         description="Portfólio de Rodolfo Santos, Senior Product Designer. Cases da Stone, Loggi e Darwin Seguros com processo e resultados.",
         current="home", body=body)


def build_cases():
    body = f"""<div class="case-hero">
  <div class="hero-top label"><p>(Índice)</p><p>{n2(TOTAL)} projetos</p></div>
  <h1 class="case-title display fit" style="--fit:{fit("Cases")}" data-split aria-label="Cases">{split("Cases")}</h1>
  <p class="statement" style="margin-top:2rem;max-width:18em" data-scrub>Cada projeto aqui é resultado de decisões que unem visão, propósito e impacto.</p>
</div>
<div style="margin-top: clamp(3rem, 6vw, 5rem)">
  {panels(heading="h2")}
</div>"""
    page(filename="cases.html", title="Cases — Rodolfo Santos",
         description="Todos os cases de Rodolfo Santos: Stone (Tarefas, Bússola, Bobinas), Loggi (Envios, Endereços) e Darwin Seguros.",
         current="cases", body=body)


def build_case(slug):
    c = CASES[slug]
    i = ORDER.index(slug)
    nxt = ORDER[(i + 1) % TOTAL]
    n = CASES[nxt]
    sections = c.get("sections", [])
    kind = "Estudo completo" if sections else "Resumo dos resultados"
    intro = "\n".join(f'<p class="intro-text" data-scrub>{p}</p>' for p in c["intro"])

    metrics_html = ""
    if c.get("metrics"):
        title = c.get("metrics_title", "Métricas de sucesso")
        metrics_html = f"""<section class="row row-wide" aria-labelledby="metricas-t">
  <h2 id="metricas-t" class="label">({title})</h2>
  {metrics(c["metrics"], title)}
</section>"""

    if sections:
        body_sections = "\n".join(
            f"""<section class="row" id="{sid}" aria-labelledby="{sid}-t">
  <p class="label" aria-hidden="true">({n2(k + 1)}/{n2(len(sections))})</p>
  <div class="prose"><h2 id="{sid}-t">{label}</h2>
{content}
  </div>
</section>""" for k, (sid, label, content) in enumerate(sections))
    else:
        body_sections = f"""<section class="row" aria-labelledby="ask-t">
  <p class="label">(Case completo)</p>
  <div class="ask">
    <div>
      <h2 id="ask-t">Quer ver o processo?</h2>
      <p>O processo e as soluções de design deste projeto eu apresento em conversa. Me chama no LinkedIn que eu compartilho.</p>
    </div>
    <a class="btn-box" href="{LINKEDIN}" target="_blank" rel="noopener">Pedir o case {EXTERNAL}{NEW_TAB}</a>
  </div>
</section>"""

    body = f"""<header class="case-hero">
  <div class="hero-top label">
    <nav class="breadcrumb" aria-label="Você está em">
      <ol><li><a href="./">Início</a></li><li><a href="cases.html">Cases</a></li><li aria-current="page">{c["title"]}</li></ol>
    </nav>
    <p>(Case {n2(i + 1)}/{n2(TOTAL)})</p>
  </div>
  <h1 class="case-title display fit" style="--fit:{fit(c['title'])}" data-split aria-label="{esc(c['title'])}">{split(c["title"])}</h1>
  <dl class="facts">
    <div><dt>Empresa</dt><dd>{c["company"]}</dd></div>
    <div><dt>Ano</dt><dd>{c["year"]}</dd></div>
    <div><dt>Cargo</dt><dd>{c["role"]}</dd></div>
    <div><dt>Formato</dt><dd>{kind}</dd></div>
  </dl>
</header>
<figure class="cover" data-reveal style="view-transition-name: vt-{slug}">
  {img(f"cases/{slug}-capa", [900, 1668], c["cover_alt"], "100vw", eager=True, ratio=1668/900)}
</figure>
<section class="row" aria-labelledby="desafio-t">
  <h2 id="desafio-t" class="label">(O desafio)</h2>
  <div>{intro}</div>
</section>
{metrics_html}
{body_sections}
<section class="next-case" aria-label="Próximo case">
  <a href="{nxt}.html">
    <span><span class="label">(Próximo case — {n["company"]})</span><strong class="display next-title" style="--fit:{fit(n['title'])}">{n["title"]}</strong></span>
    <span class="next-media" style="view-transition-name: vt-{nxt}">{thumb(nxt, sizes="(max-width: 760px) 100vw, 448px")}</span>
  </a>
</section>"""
    page(filename=f"{slug}.html", title=f"{c['title']} ({c['company']}) — Rodolfo Santos",
         description=c["description"], current="cases", body=body,
         og_image=f"assets/img/cases/{slug}-thumb-1400.webp")


def build_sobre():
    tools = ["Figma", "Maze", "Miro", "Amplitude", "Hotjar", "Looker", "Google Analytics",
             "Notion", "Jira", "Confluence", "GitHub", "VS Code"]
    tags = "".join(f"<li>{t}</li>" for t in tools)
    body = f"""<header class="case-hero">
  <div class="hero-top label"><p>(Sobre)</p><p>São Paulo, Brasil</p></div>
  <h1 class="case-title display fit" style="--fit:{fit("Oi, bora lá?")}" data-split aria-label="Oi, bora lá?">{split("Oi, bora lá?")}</h1>
</header>

<section class="row" aria-label="Apresentação">
  <figure class="about-photo" data-reveal>
    {img("sobre/rodolfo-praia", [700, 1284], "Rodolfo de costas, de camiseta branca, numa praia com sol forte", "(max-width: 800px) 100vw, 33vw", eager=True, ratio=1284/1440)}
  </figure>
  <div>
    <p class="intro-text" data-scrub>Sou Rodolfo, tenho 39 anos, sou pai da Luiza e atuo como Senior Product Designer, com mais de 10 anos de experiência. Apaixonado por design e esportes, atualmente me aventurando no vôlei de praia.</p>
  </div>
</section>

<section class="row" aria-labelledby="jornada">
  <p class="label" aria-hidden="true">(01/03)</p>
  <div class="prose">
    <h2 id="jornada">Minha jornada</h2>
    <p>Hoje sou Senior Product Designer no Grupo SBF, dono da Centauro, onde desenho experiências mobile e de e-commerce para o app e o site.</p>
    <p>Antes, na Stone, cuidei da principal ferramenta de gestão de leads da empresa, responsável por captar mais de 80% da receita, e ajudei a tornar serviços financeiros mais acessíveis e justos para lojistas brasileiros.</p>
    <p>Passei quase 8 anos na Loggi, em projetos de logística com impacto nacional, atuando em diferentes squads e frentes estratégicas do negócio. Também construí o app core da Darwin Seguros, liderando o desenho das jornadas e entregando um design system completo, com style guide e documentação.</p>
    <p>Nos últimos anos venho me aprofundando em soluções baseadas em dados reais e feedback contínuo dos usuários, com foco em otimização, testes e acompanhamento de métricas.</p>
    <p>Meu perfil é de atuação ponta a ponta, da descoberta do problema à entrega e evolução do produto, com facilidade para:</p>
    <ul>
      <li>Navegar por times multidisciplinares (Produto, Engenharia, Dados)</li>
      <li>Comunicar com clareza e influenciar stakeholders</li>
      <li>Promover colaboração e uma cultura de design centrado no usuário</li>
    </ul>
    <h3>Ferramentas do dia a dia</h3>
    <ul class="tags" aria-label="Ferramentas">{tags}</ul>
    <p style="margin-top:1rem">Mais recentemente, venho explorando IA aplicada ao design para acelerar fluxos, gerar conteúdo e apoiar decisões.</p>
  </div>
</section>

<section class="row" aria-labelledby="experiencia">
  <p class="label" aria-hidden="true">(02/03)</p>
  <div class="prose" style="max-width:none">
    <h2 id="experiencia">Experiência</h2>
    <ol class="ledger">
      <li><span class="label">Atual</span><h3>Grupo SBF</h3><span class="role">Senior Product Designer · Centauro</span></li>
      <li>
        <span class="label">2022</span><h3>Stone</h3><span class="role">Product Designer · Marcopolo</span>
        <details>
          <summary>Ver detalhes</summary>
          <div class="desc">
            <p>Fui responsável pela evolução contínua do Marcopolo, a principal ferramenta de gestão de leads da empresa. O objetivo: tornar a operação comercial mais inteligente, integrada e centrada nas necessidades reais dos agentes de vendas e da liderança.</p>
            <p>O Marcopolo é usado todos os dias por centenas de pessoas para organizar, acompanhar e converter oportunidades comerciais, com a liderança na plataforma web e agentes e especialistas no mobile e tablet. Ao longo do processo:</p>
            <ul>
              <li>Conduzi imersões com usuários e mapeamento de jornadas para encontrar gargalos e simplificar fluxos.</li>
              <li>Testei protótipos e melhorias incrementais que reduziram a fricção nas interações mais críticas e aumentaram a produtividade dos times nos Polos regionais.</li>
              <li>Reestruturei partes da interface com foco em clareza visual, consistência e performance, deixando a curva de aprendizado mais suave.</li>
              <li>Defini e acompanhei métricas para decidir com base em dados e priorizar o que gerava valor.</li>
            </ul>
          </div>
        </details>
      </li>
      <li>
        <span class="label">2022 – 2023</span><h3>Pagar.me</h3><span class="role">Product Designer · Risco</span>
        <details>
          <summary>Ver detalhes</summary>
          <div class="desc">
            <p>No time de Risco, criei o Sistema de Chargeback que empresas clientes usam para gerenciar disputas de forma mais eficiente e transparente. Também evoluí as ferramentas internas de monitoramento de risco (Investigar.me, Rex e Watson), melhorando usabilidade, clareza dos fluxos e eficiência operacional.</p>
            <p>Fiz desde entrevistas com usuários internos e análise de dados de uso até prototipação e testes de interface, junto com engenharia, analistas de risco e PMs.</p>
          </div>
        </details>
      </li>
      <li><span class="label">2022</span><h3>Darwin Seguros</h3><span class="role">Product Designer (freelance)</span></li>
      <li><span class="label">2015 – 2022</span><h3>Loggi</h3><span class="role">Product Designer</span></li>
    </ol>
  </div>
</section>

<section class="row" aria-labelledby="estudos">
  <p class="label" aria-hidden="true">(03/03)</p>
  <div class="prose" style="max-width:none">
    <h2 id="estudos">Estudos</h2>
    <ol class="ledger">
      <li><span class="label">2012 – 2015</span><h3>Propaganda e Marketing</h3><span class="role">Universidade Paulista · Análise de mercado e estudo de marca</span></li>
      <li><span class="label">2018</span><h3>UX Design</h3><span class="role">Tera · Foco em experiência do usuário</span></li>
    </ol>
  </div>
</section>"""
    page(filename="sobre.html", title="Sobre — Rodolfo Santos",
         description="Rodolfo Santos, Senior Product Designer com mais de 10 anos de experiência em Grupo SBF, Stone, Pagar.me, Loggi e Darwin Seguros.",
         current="sobre", body=body, og_image="assets/img/sobre/rodolfo-1408.webp")


def build_404():
    body = f"""<div class="not-found">
  <p class="label">(Erro 404)</p>
  <h1 class="display fit" style="--fit:{fit("Página não encontrada")}">Página não encontrada</h1>
  <p>O endereço pode ter mudado com o novo site. Os cases continuam todos aqui.</p>
  <div class="contact-links">
    <a class="btn-box" href="/cases.html">Ver todos os cases {ARROW}</a>
    <a class="u-link" href="/">Ir para o início</a>
  </div>
</div>"""
    page(filename="404.html", title="Página não encontrada — Rodolfo Santos",
         description="Página não encontrada.", current="", body=body, with_contact=False)


if __name__ == "__main__":
    build_home()
    build_cases()
    for s in ORDER:
        build_case(s)
    build_sobre()
    build_404()
