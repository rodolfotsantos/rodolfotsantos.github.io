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

from cases import CASES, ORDER, HOME_FEATURED

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://rodolfotsantos.github.io"
LINKEDIN = "https://www.linkedin.com/in/rodolfotsantos/"
DRIBBBLE = "https://dribbble.com/rodolfotsantos"
ROLE_NOW = "Senior Product Designer no Grupo SBF"

ARROW = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
         'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
         '<path d="M5 12h14M13 6l6 6-6 6"/></svg>')
EXTERNAL = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M7 17 17 7M8 7h9v9"/></svg>')


def esc(s):
    return H.escape(s, quote=True)


def img(base, widths, alt, sizes, cls="", eager=False, ratio=None):
    """<img> responsivo a partir dos .webp gerados em assets/img."""
    srcset = ", ".join(f"assets/img/{base}-{w}.webp {w}w" for w in widths)
    w = widths[-1]
    h = round(w / ratio) if ratio else ""
    attrs = [f'src="assets/img/{base}-{widths[0]}.webp"', f'srcset="{srcset}"',
             f'sizes="{sizes}"', f'alt="{esc(alt)}"']
    if ratio:
        attrs += [f'width="{w}"', f'height="{h}"']
    attrs.append('fetchpriority="high"' if eager else 'loading="lazy"')
    attrs.append('decoding="async"')
    if cls:
        attrs.append(f'class="{cls}"')
    return "<img " + " ".join(attrs) + ">"


def thumb(slug, sizes="(max-width: 820px) 100vw, 58vw", eager=False):
    c = CASES[slug]
    return img(f"cases/{slug}-thumb", [800, 1400], c["thumb_alt"], sizes, eager=eager, ratio=1668 / 1120)


# ------------------------------------------------------------------ layout

def header(current):
    def link(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return f"""<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
<header class="site-header" data-header>
  <div class="wrap">
    <a class="brand" href="./" aria-label="Rodolfo Santos, página inicial">
      <img src="assets/img/logo.svg" alt="" width="30" height="30">
      <span>Rodolfo Santos</span>
    </a>
    <nav class="nav" aria-label="Principal">
      {link("./", "Início", "home")}
      {link("cases.html", "Cases", "cases")}
      {link("sobre.html", "Sobre", "sobre")}
      <a class="nav-cta" href="{LINKEDIN}" target="_blank" rel="noopener">Contato<span class="visually-hidden"> (LinkedIn, abre em nova aba)</span></a>
    </nav>
  </div>
</header>"""


def contact_block(title="Vamos conversar?",
                  text="Quer ver algum case em detalhes ou trocar uma ideia sobre produto? Me chama no LinkedIn."):
    return f"""<section class="contact" aria-labelledby="contato-titulo">
  <div class="wrap">
    <h2 id="contato-titulo">{title}</h2>
    <p>{text}</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="{LINKEDIN}" target="_blank" rel="noopener">Falar no LinkedIn {EXTERNAL}<span class="visually-hidden"> (abre em nova aba)</span></a>
      <a class="btn btn-ghost" href="{DRIBBBLE}" target="_blank" rel="noopener">Ver no Dribbble {EXTERNAL}<span class="visually-hidden"> (abre em nova aba)</span></a>
    </div>
  </div>
</section>"""


FOOTER = f"""<footer class="site-footer">
  <div class="wrap"><div class="footer-inner">
    <p>© <span data-year>2026</span> Rodolfo Santos, Product Designer em São Paulo</p>
    <nav aria-label="Rodapé">
      <a href="./">Início</a>
      <a href="cases.html">Cases</a>
      <a href="sobre.html">Sobre</a>
      <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
      <a href="{DRIBBBLE}" target="_blank" rel="noopener">Dribbble</a>
    </nav>
  </div></div>
</footer>"""


def page(*, filename, title, description, current, body, og_image="assets/img/cases/tarefas-thumb-1400.webp",
         with_contact=True):
    url = SITE + "/" + ("" if filename == "index.html" else filename)
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
{'<base href="/">' if filename == "404.html" else ""}
<meta name="viewport" content="width=device-width, initial-scale=1">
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
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="assets/img/favicon.png" type="image/png">
<link rel="preload" href="assets/fonts/schibsted-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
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

def case_row(slug, eager=False, heading="h3"):
    c = CASES[slug]
    return f"""<li class="case-row">
  <div class="case-media">{thumb(slug, eager=eager)}</div>
  <div>
    <p class="case-meta"><span>{c["company"]}</span><span>{c["year"]}</span></p>
    <{heading} class="case-title"><a href="{slug}.html">{c["title"]}</a></{heading}>
    <p class="case-summary">{c["summary"]}</p>
    <p class="case-result"><strong>{c["key"][0]}</strong><span>{c["key"][1]}</span></p>
    <span class="case-cta" aria-hidden="true">Ver case {ARROW}</span>
  </div>
</li>"""


def metrics(items, label="Resultados"):
    cells = "\n".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in items)
    return f'<dl class="metrics" aria-label="{label}">\n{cells}\n</dl>'


# ------------------------------------------------------------------ páginas

PROCESS = [
    ("Descoberta orientada a oportunidades",
     "Investigo mercado, dados e comportamentos para encontrar oportunidades que movem o negócio, alinhando as necessidades do usuário à estratégia da empresa."),
    ("Definição estratégica do problema",
     "Traduzo insights e objetivos em problemas claros e priorizados, para que o time trabalhe no que gera impacto mensurável."),
    ("Ideação com foco em valor",
     "Conduzo processos criativos que equilibram inovação, viabilidade e ROI, com soluções que fortalecem a marca e a experiência do cliente."),
    ("Prototipagem e validação",
     "Crio protótipos de alta fidelidade para testes rápidos, para que as decisões se apoiem em evidências e nos indicadores do negócio."),
    ("Entrega e alinhamento",
     "Coordeno a entrega com times multidisciplinares, mantendo a visão de produto do conceito ao lançamento sem perder eficiência nem qualidade."),
    ("Mensuração e evolução",
     "Acompanho métricas de negócio e de experiência para otimizar sempre, transformando resultados em novos ciclos de crescimento."),
]


def build_home():
    rows = "\n".join(case_row(s, eager=(i == 0)) for i, s in enumerate(HOME_FEATURED))
    steps = "\n".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in PROCESS)
    body = f"""<section class="hero" aria-labelledby="hero-titulo">
  <img class="hero-mark" src="assets/img/fox-lines.svg" alt="">
  <div class="wrap">
    <p class="hero-role reveal">{ROLE_NOW}</p>
    <h1 id="hero-titulo" class="reveal">Liderando o crescimento através da experiência.</h1>
    <p class="hero-intro reveal">Olá, me chamo Rodolfo, pai da Luiza e designer de produto em São Paulo. Há mais de 10 anos transformo problemas complexos em produtos simples, com resultado medido em números.</p>
    <div class="hero-actions reveal">
      <a class="btn btn-primary" href="#cases">Ver cases</a>
      <a class="btn btn-ghost" href="sobre.html">Como cheguei até aqui</a>
    </div>
  </div>
</section>

<section class="section" id="cases" aria-labelledby="cases-titulo">
  <div class="wrap">
    <div class="section-head">
      <h2 id="cases-titulo">Cases recentes</h2>
      <a class="text-link" href="cases.html">Ver todos os {len(ORDER)} cases</a>
    </div>
    <ul class="case-list">
{rows}
    </ul>
  </div>
</section>

<section class="section section-alt" aria-labelledby="processo-titulo">
  <div class="wrap">
    <div class="section-head">
      <h2 id="processo-titulo">Meu processo</h2>
      <p>Da descoberta à evolução do produto, cada etapa termina em uma decisão que dá pra medir.</p>
    </div>
    <ol class="process">
{steps}
    </ol>
  </div>
</section>"""
    page(filename="index.html", title="Rodolfo Santos · Senior Product Designer",
         description="Portfólio de Rodolfo Santos, Senior Product Designer. Cases da Stone, Loggi e Darwin Seguros com processo e resultados.",
         current="home", body=body)


def build_cases():
    rows = "\n".join(case_row(s, eager=(i == 0), heading="h2") for i, s in enumerate(ORDER))
    body = f"""<div class="wrap">
  <header class="page-head">
    <h1>Cases</h1>
    <p class="lede">Cada projeto aqui é resultado de decisões que unem visão, propósito e impacto. Mais do que design, é sobre direcionar times e marcas para resultados claros e relevantes.</p>
  </header>
  <ul class="case-list" style="padding-bottom: var(--section)">
{rows}
  </ul>
</div>"""
    page(filename="cases.html", title="Cases · Rodolfo Santos",
         description="Todos os cases de Rodolfo Santos: Stone (Bússola, Tarefas, Bobinas), Loggi (Envios, Endereços) e Darwin Seguros.",
         current="cases", body=body)


def build_case(slug):
    c = CASES[slug]
    i = ORDER.index(slug)
    nxt = ORDER[(i + 1) % len(ORDER)]
    n = CASES[nxt]
    sections = c.get("sections", [])
    ledes = "\n".join(f'<p class="lede">{p}</p>' for p in c["intro"])

    if sections:
        toc_items = "\n".join(f'<li><a href="#{sid}">{label}</a></li>' for sid, label, _ in sections)
        sec_html = "\n".join(
            f'<section id="{sid}" aria-labelledby="{sid}-t"><h2 id="{sid}-t">{label}</h2>\n{content}\n</section>'
            for sid, label, content in sections)
        main = f"""<div class="case-body" style="padding-bottom: var(--section)">
  <nav class="toc" aria-label="Nesta página">
    <p>Nesta página</p>
    <ol>
{toc_items}
    </ol>
  </nav>
  <div class="prose">
{sec_html}
  </div>
</div>"""
    else:
        main = f"""<div style="padding-bottom: var(--section)">
  <aside class="ask" aria-labelledby="ask-t">
    <div>
      <h2 id="ask-t">Quer ver o case completo?</h2>
      <p>O processo e as soluções de design deste projeto eu apresento em conversa. Me chama no LinkedIn que eu compartilho.</p>
    </div>
    <a class="btn btn-primary" href="{LINKEDIN}" target="_blank" rel="noopener">Pedir o case completo {EXTERNAL}<span class="visually-hidden"> (LinkedIn, abre em nova aba)</span></a>
  </aside>
</div>"""

    metrics_html = ""
    if c.get("metrics"):
        metrics_html = f"""<section aria-labelledby="metricas-t" style="padding: clamp(3rem, 2rem + 3vw, 4.5rem) 0">
  <h2 id="metricas-t" class="visually-hidden">{c.get("metrics_title", "Métricas de sucesso")}</h2>
  {metrics(c["metrics"], c.get("metrics_title", "Métricas de sucesso"))}
</section>"""

    body = f"""<div class="wrap">
  <header class="page-head">
    <nav class="breadcrumb" aria-label="Você está em">
      <ol><li><a href="./">Início</a></li><li><a href="cases.html">Cases</a></li><li aria-current="page">{c["title"]}</li></ol>
    </nav>
    <h1>{c["title"]}</h1>
    {ledes}
    <dl class="facts">
      <div><dt>Cargo</dt><dd>{c["role"]}</dd></div>
      <div><dt>Empresa</dt><dd>{c["company"]}</dd></div>
      <div><dt>Ano</dt><dd>{c["year"]}</dd></div>
    </dl>
  </header>
  <figure class="cover">
    {img(f"cases/{slug}-capa", [900, 1668], c["cover_alt"], "(max-width: 1272px) 100vw, 1216px", eager=True, ratio=1668/900)}
  </figure>
  {metrics_html}
  {main}
</div>
<section class="next-case" aria-label="Próximo case">
  <div class="wrap">
    <a href="{nxt}.html">
      <span><small>Próximo case</small><strong>{n["title"]}</strong></span>
      {thumb(nxt, sizes="(max-width: 700px) 100vw, 352px")}
    </a>
  </div>
</section>"""
    page(filename=f"{slug}.html", title=f"{c['title']} · {c['company']} · Rodolfo Santos",
         description=c["description"], current="cases", body=body,
         og_image=f"assets/img/cases/{slug}-thumb-1400.webp")


def build_sobre():
    tools = ["Figma", "Maze", "Miro", "Amplitude", "Hotjar", "Looker", "Google Analytics",
             "Notion", "Jira", "Confluence", "GitHub", "VS Code"]
    tags = "".join(f"<li>{t}</li>" for t in tools)
    body = f"""<div class="wrap">
  <header class="page-head">
    <h1>Oi, bora lá?</h1>
    <p class="lede">Sou Rodolfo, tenho 39 anos, sou pai da Luiza e atuo como Senior Product Designer, com mais de 10 anos de experiência no mercado. Apaixonado por design e esportes, atualmente me aventurando no vôlei de praia.</p>
  </header>

  <div class="about-grid" style="padding-bottom: var(--section)">
    <div class="prose">
      <section aria-labelledby="jornada">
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
      </section>

      <section aria-labelledby="experiencia">
        <h2 id="experiencia">Experiência</h2>
        <ol class="timeline">
          <li>
            <p class="when">Atual</p>
            <div><h3>Grupo SBF · Centauro</h3><p class="role">Senior Product Designer</p></div>
          </li>
          <li>
            <p class="when">2022</p>
            <div><h3>Stone</h3><p class="role">Product Designer · Marcopolo</p></div>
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
          </li>
          <li>
            <p class="when">2022 – 2023</p>
            <div><h3>Pagar.me</h3><p class="role">Product Designer · Risco</p></div>
            <div class="desc">
              <p>No time de Risco, criei o Sistema de Chargeback que empresas clientes usam para gerenciar disputas de forma mais eficiente e transparente. Também evoluí as ferramentas internas de monitoramento de risco (Investigar.me, Rex e Watson), melhorando usabilidade, clareza dos fluxos e eficiência operacional.</p>
              <p>Fiz desde entrevistas com usuários internos e análise de dados de uso até prototipação e testes de interface, junto com engenharia, analistas de risco e PMs.</p>
            </div>
          </li>
          <li>
            <p class="when">2022</p>
            <div><h3>Darwin Seguros</h3><p class="role">Product Designer (freelance)</p></div>
          </li>
          <li>
            <p class="when">2015 – 2022</p>
            <div><h3>Loggi</h3><p class="role">Product Designer</p></div>
          </li>
        </ol>
      </section>

      <section aria-labelledby="estudos">
        <h2 id="estudos">Estudos</h2>
        <ol class="timeline">
          <li><p class="when">2012 – 2015</p><div><h3>Propaganda e Marketing</h3><p class="role">Universidade Paulista · Análise de mercado e estudo de marca</p></div></li>
          <li><p class="when">2018</p><div><h3>UX Design</h3><p class="role">Tera · Foco em experiência do usuário</p></div></li>
        </ol>
      </section>
    </div>

    <figure class="about-photo">
      {img("sobre/rodolfo-praia", [700, 1284], "Rodolfo de costas, de camiseta branca, numa praia com sol forte", "(max-width: 900px) 28rem, 416px", eager=True, ratio=1284/1440)}
    </figure>
  </div>
</div>"""
    page(filename="sobre.html", title="Sobre · Rodolfo Santos",
         description="Rodolfo Santos, Senior Product Designer com mais de 10 anos de experiência em Grupo SBF, Stone, Pagar.me, Loggi e Darwin Seguros.",
         current="sobre", body=body, og_image="assets/img/sobre/rodolfo-1408.webp")


def build_404():
    body = f"""<div class="wrap not-found">
  <h1>Esta página não existe.</h1>
  <p>O endereço pode ter mudado com o novo site. Os cases continuam todos aqui.</p>
  <div class="hero-actions">
    <a class="btn btn-primary" href="/cases.html">Ver todos os cases</a>
    <a class="btn btn-ghost" href="/">Ir para o início</a>
  </div>
</div>"""
    page(filename="404.html", title="Página não encontrada · Rodolfo Santos",
         description="Página não encontrada.", current="", body=body, with_contact=False)


if __name__ == "__main__":
    build_home()
    build_cases()
    for s in ORDER:
        build_case(s)
    build_sobre()
    build_404()
