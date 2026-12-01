"""Conteúdo dos cases. Edite aqui e rode `python3 _src/build.py`."""

# Ordem na página Cases (mais recente primeiro) e destaques da home
ORDER = ["bussola", "tarefas", "bobinas", "envios", "darwin", "enderecos"]
HOME_FEATURED = ["bussola", "tarefas", "bobinas", "envios"]


def fig(base, alt, caption=None, ratio=2880 / 1092):
    w = [1000, 2000]
    srcset = ", ".join(f"assets/img/{base}-{x}.webp {x}w" for x in w)
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return (f'<figure class="wide-figure"><img src="assets/img/{base}-1000.webp" srcset="{srcset}" '
            f'sizes="(max-width: 960px) 100vw, 900px" width="2000" height="{round(2000 / ratio)}" '
            f'alt="{alt}" loading="lazy" decoding="async">{cap}</figure>')


def points(items):
    rows = "\n".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in items)
    return f'<dl class="points">\n{rows}\n</dl>'


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def finding(title, text, quote):
    return (f'<div class="finding"><h3>{title}</h3><p>{text}</p>'
            f'<blockquote class="quote"><p>{quote}</p><footer>Usuário entrevistado</footer></blockquote></div>')


ARROW_RIGHT = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
               'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')


CASES = {
    # ------------------------------------------------------------ BÚSSOLA
    "bussola": dict(
        title="Bússola",
        company="Stone",
        year="2025",
        role="Product Designer",
        summary="Ferramenta de diagnóstico que analisa o estabelecimento e orienta agentes e especialistas durante a venda na rua.",
        key=("+13%", "de credenciamento nos Polos que usam a Bússola"),
        description="Case Bússola (Stone): ferramenta de diagnóstico que aumentou em 13% o credenciamento de estabelecimentos na venda de rua.",
        intro=["Aumento de 13% no credenciamento de estabelecimentos por agentes e especialistas com uma ferramenta de diagnóstico que analisa, direciona e apoia o processo de vendas na rua."],
        thumb_alt="Tela da Bússola em um tablet, com perguntas de diagnóstico sobre o estabelecimento",
        cover_alt="Interface da Bússola no desktop e no celular, com o diagnóstico do estabelecimento",
        metrics_title="Resultados",
        metrics=[
            ("+13%", "de credenciamento nos Polos que usam a Bússola no dia a dia."),
            ("+15% de TPV", "entre os usuários contínuos da ferramenta."),
            ("Mais produtos contratados", "A Bússola sugere produtos com base no perfil do estabelecimento."),
            ("~79% de adesão", "O engajamento foi um desafio no primeiro mês, principalmente entre agentes com mais tempo de casa."),
        ],
    ),

    # ------------------------------------------------------------ TAREFAS
    "tarefas": dict(
        title="Tarefas",
        company="Stone",
        year="2024",
        role="Product Designer",
        summary="Redesenho da alocação de tarefas do Marcopolo para times comerciais que movimentam mais de 40 mil tarefas por mês.",
        key=("−77%", "no tempo de alocação de tarefas"),
        description="Case Tarefas (Stone): redesenho da alocação de tarefas comerciais com ações em massa, que reduziu em 77% o tempo da jornada.",
        intro=[
            "Imagine precisar alocar milhares de visitas por mês, mas mexer em uma tarefa de cada vez, sem contexto nem visão clara de prioridade.",
            "Esse era o cenário dos times comerciais: alto volume, pouca informação e muito retrabalho. Com mais de 40 mil movimentações mensais, ficou evidente que a experiência precisava evoluir.",
        ],
        thumb_alt="Tela de tarefas do Marcopolo no desktop e no celular",
        cover_alt="Interface de tarefas do Marcopolo com cards de estabelecimentos e alocação em massa",
        metrics=[
            ("−77%", "no tempo de alocação, com ações em massa e cards mais ricos."),
            ("Mais conversão", "de leads, priorizando estabelecimentos de maior potencial."),
            ("Segundos", "para resolver processos repetitivos que antes levavam minutos."),
            ("+40 mil", "movimentações mensais, com clareza mesmo em alto volume."),
        ],
        sections=[
            ("responsabilidades", "Principais responsabilidades", ul([
                "Discovery com entrevistas com agentes, especialistas de campo e líderes operacionais",
                "Mapeamento de fluxos individuais, em massa e por agrupamentos",
                "Redesenho das interfaces para desktop, tablet e mobile, respeitando o contexto de uso",
                "Definição dos eventos rastreados para validar a eficiência da solução",
            ])),
            ("problema", "O problema", "<p>Antes da reformulação, estes eram os principais ofensores:</p>" + points([
                ("Cards de tarefa com pouca informação", "Para entender o histórico do cliente, os usuários recorriam a planilhas e ferramentas externas."),
                ("Alocação individual e manual", "Era preciso movimentar tarefa por tarefa, mesmo em cenários repetitivos. Um processo lento e cansativo para quem lida com milhares delas."),
                ("Falta de contexto da “piscina”", "Era difícil entender quais tarefas priorizar ou quais perfis de cliente estavam sendo atribuídos. Tudo parecia igual."),
                ("Baixa visibilidade da qualidade do lead", "O que impactava diretamente a conversão de visitas em vendas."),
            ]) + "<p>Somados, esses fatores aumentavam o tempo de execução e a frustração do usuário, e diminuíam a eficácia da operação.</p>"),
            ("pesquisa", "A pesquisa",
             "<p>No discovery, conversei com agentes e especialistas de campo e com líderes operacionais, que trouxeram dores claras:</p>"
             + finding("O design precisa refletir o contexto operacional",
                       "Muitos usuários consultavam outras ferramentas ou planilhas para entender o histórico de um cliente antes de alocar uma tarefa, o que deixava o processo lento e sujeito a erros. Trazer as informações críticas para dentro do card era essencial para decisões mais ágeis e informadas.",
                       "Às vezes eu perco mais tempo indo atrás da informação do que alocando a tarefa em si.")
             + finding("Agilidade sem abrir mão da qualidade",
                       "Mesmo precisando de rapidez, os usuários deixaram claro que agilidade sem contexto gerava retrabalho e visitas improdutivas. A demanda era alocar em massa, sim, mas enxergando o perfil e o potencial de cada lead. Isso nos guiou a equilibrar velocidade e profundidade na interface.",
                       "Já aconteceu de eu alocar rápido e depois descobrir que o cliente nem era elegível pro tipo de ação que eu planejei.")
             + finding("Segmentar e agrupar é fundamental para escalar",
                       "Com a base de tarefas crescendo, ficou difícil navegar entre perfis e tipos de lead. Piscinas temáticas e filtros automáticos vieram como resposta direta, permitindo que os times lidassem com milhares de tarefas mantendo controle e clareza.",
                       "Quando tudo fica misturado, a gente acaba priorizando o que está mais em cima, e não necessariamente o que é mais importante.")),
            ("solucao", "A solução",
             "<p>Desenhei dois fluxos: um para desktop e tablet, voltado aos especialistas, que trabalham em ambientes operacionais com mais espaço de tela; e outro exclusivo para mobile, pensado para os agentes em campo. Cada versão respeita os comportamentos e limitações do seu contexto de uso.</p>"
             "<p>As principais mudanças:</p>"
             "<h3>Novo card de tarefa</h3><p>Mostra informações críticas, como a última tarefa realizada, o tipo de cliente (PF ou PJ), o TPV e a presença de concorrência, com indicadores visuais rápidos (tags, cores e ícones) que ajudam a priorizar.</p>"
             "<h3>Alocação em massa</h3><p>Agora dá para selecionar vários estabelecimentos e alocar as tarefas com um clique.</p>"
             + fig("cases/tarefas-1", "Tela de alocação em massa, com vários estabelecimentos selecionados e o painel de agendamento aberto") +
             "<h3>Piscinas inteligentes</h3><p>As tarefas são agrupadas em piscinas por contexto (Planejado, Qualificação, Mapeado e outras), com filtros automáticos que ajudam a operação a manter o foco.</p>"
             "<h3>Automação e inteligência comercial</h3><p>Leads recomendados aparecem com base em dados históricos e na temperatura da oportunidade.</p>"
             + fig("cases/tarefas-2", "Piscinas de tarefas com filtros e cards de estabelecimentos recomendados") +
             points([
                 ("Fluxo desktop e tablet", "Para especialistas e agentes em ambientes operacionais."),
                 ("Fluxo mobile", "Para agentes em campo: nativo e ágil."),
             ])),
            ("resultados", "Resultados",
             "<h3>77% menos tempo para alocar tarefas</h3><p>Antes, a alocação exigia várias etapas manuais e análise individual de cada tarefa. Com a alocação em massa e as informações-chave direto nos cards, o tempo médio da jornada caiu 77%, impactando diretamente a produtividade dos agentes.</p>"
             "<h3>Processos repetitivos resolvidos em segundos</h3><p>Com a seleção múltipla, o usuário agenda tarefas para vários estabelecimentos de uma vez, sem navegar por várias telas. O que levava minutos por tarefa passou a levar poucos cliques, algo essencial em uma operação com mais de 40 mil movimentações por mês.</p>"
             "<h3>Mais conversão de leads</h3><p>A integração com a qualificação automática de leads aumentou consideravelmente a conversão. Mostrando primeiro os estabelecimentos de maior potencial, com base em dados históricos e comportamento recente, os agentes passaram a priorizar contatos mais estratégicos.</p>"
             "<h3>Contexto completo para decidir</h3><p>Cada card passou a mostrar últimas interações, tipo de cliente, TPV, concorrência ativa e rotas, de forma visual e acessível. As decisões de alocação ficaram mais rápidas e assertivas, com menos dependência de planilhas.</p>"
             "<h3>Escala para mais de 40 mil movimentações por mês</h3><p>A divisão por piscinas, os filtros e as automações deram estrutura a um volume expressivo de tarefas. A interface acompanhou o crescimento da operação sem perder usabilidade.</p>"),
            ("eventos", "Eventos rastreados", ul([
                "<code>time_on_task</code>: tempo médio de alocação por tarefa.",
                "<code>bulk_allocation_used</code>: uso da alocação em massa em comparação com a unitária.",
                "<code>card_info_clicked</code>: se o usuário expandiu o card antes de alocar.",
                "<code>recommended_lead_allocated</code>: adoção das sugestões automáticas.",
                "<code>pool_filter_changed</code>: uso de filtros e piscinas para priorizar.",
            ])),
            ("resumo", "Resumo",
             "<p>A reformulação transformou um processo manual, demorado e fragmentado em uma experiência rápida, contextual e escalável. O resultado foi um salto de eficiência operacional e de confiança dos usuários, consolidando o Marcopolo como a principal ferramenta de planejamento comercial.</p>"),
        ],
    ),

    # ------------------------------------------------------------ BOBINAS
    "bobinas": dict(
        title="Bobinas",
        company="Stone",
        year="2024",
        role="Product Designer",
        summary="Fluxo automatizado para pedir bobinas de papel das maquininhas, de mais de 10 cliques para só 2.",
        key=("R$ 6 mi", "economizados nos três primeiros meses"),
        description="Case Bobinas (Stone): fluxo automatizado de pedido de bobinas que economizou cerca de R$ 6 milhões em três meses.",
        intro=["Fluxo de solicitação de bobinas automatizado, com economia aproximada de R$ 6 milhões nos três primeiros meses."],
        thumb_alt="Telas do app de logística da Stone com a lista de maquininhas e o pedido de bobina",
        cover_alt="Telas do fluxo de pedido de bobinas no app da Stone",
        metrics=[
            ("R$ 6 milhões", "economizados nos três primeiros meses de operação."),
            ("17 segundos", "é o novo tempo médio de solicitação. Antes eram 3min53s."),
            ("2 cliques", "para pedir bobinas. Antes eram mais de 10."),
            ("−23%", "de chamados para o time de logística."),
        ],
    ),

    # ------------------------------------------------------------ ENVIOS
    "envios": dict(
        title="Loggi Envios",
        company="Loggi",
        year="2021 – 2022",
        role="Product Designer",
        summary="Uma plataforma única e self-service para pequenos e médios negócios enviarem pacotes pela malha da Loggi.",
        key=("2 mi", "de pacotes coletados por semana"),
        description="Case Loggi Envios: plataforma self-service que abriu a malha logística da Loggi para pequenos e médios negócios.",
        intro=[
            "Como você imagina enviar um pacote sendo um pequeno negócio?",
            "Agora pense que, para enviar esse volume, você precisa negociar com uma transportadora grande, lidar com burocracia e ainda pagar mais caro que uma grande empresa. Parece desigual, certo? Foi exatamente essa dor que encontramos no mercado SMB.",
        ],
        thumb_alt="Tela do Loggi Envios perguntando o endereço de coleta",
        cover_alt="Formulário de coleta do Loggi Envios no desktop",
        metrics=[
            ("658", "coletas por dia, 91% delas recorrentes e automatizadas."),
            ("83%", "das coletas criadas são realizadas com sucesso."),
            ("2 milhões", "de pacotes coletados por semana, com SLA acima de 97%."),
            ("66,3%", "de retenção após 6 semanas, considerada baixa."),
        ],
        sections=[
            ("desafio", "Desafio e problema",
             "<p>Pequenos e médios negócios (SMB) não tinham volume nem estrutura para usar a malha logística da Loggi. Ao mesmo tempo, a Loggi oferecia uma plataforma diferente para cada caso de uso, o que gerava alto custo e inconsistência entre os produtos.</p>"
             "<p>Só os grandes negócios tinham acesso à malha, deixando o mercado SMB desassistido, com custos mais altos e baixa aderência ao produto. E manter vários produtos era caro: atualizações e correções de bugs atrasavam e prejudicavam a experiência.</p>"),
            ("objetivo", "Objetivo",
             "<p>Unificar todos os produtos oferecidos pela empresa e colocar todo o volume na malha logística, independente do perfil do cliente, com uma plataforma cada vez mais self-service.</p>"
             f'<p class="shift"><s>Loggi Corp, Presto e Pro</s>{ARROW_RIGHT}<span class="visually-hidden"> viram </span><span class="to">Loggi Envios</span></p>'),
            ("discovery", "Discovery",
             "<h3>Etapas</h3>" + points([
                 ("Mapeamento do mercado", "Definição dos principais players e pesquisa qualitativa sobre a operação deles e a relação com os SMB."),
                 ("Entrevistas com SMB", "Identificar carências e oportunidades para esse perfil e entender como as transportadoras os atendem."),
                 ("Compilação dos aprendizados", "Agrupar as informações para apoiar as definições estratégicas, definir perfis e mapear as necessidades dos embarcadores."),
                 ("Proposta de solução", "Fluxos simples que unificam a experiência para todos os casos de uso, tornando a plataforma cada vez mais self-service."),
             ]) +
             "<h3>Amostra</h3><p>Analisamos 26 transportadoras que atuam dentro e fora do Brasil, como DHL, Correios e FedEx, e conversamos com 8 embarcadores:</p>"
             + '<dl class="metrics" style="grid-template-columns:repeat(3,minmax(0,1fr));margin-top:1.5rem">'
               '<div><dt>26</dt><dd>players do mercado de entregas analisados</dd></div>'
               '<div><dt>4 pequenos</dt><dd>negócios que fazem até 10 envios por dia</dd></div>'
               '<div><dt>4 médios</dt><dd>negócios que fazem de 10 a 50 envios por dia</dd></div></dl>'
             "<h3>Mapeamento do mercado: transportadoras</h3><p>Investigação de como os players atuam, analisando as plataformas e como o serviço é vendido.</p>"
             + ul(["Práticas de precificação", "Modelo operacional de coletas e volume", "Estrutura operacional para SMB"]) +
             "<h3>Entrevistas: embarcadores SMB</h3><p>Recrutamento, roteiro e aplicação das entrevistas para identificar carências e oportunidades para o novo produto.</p>"
             + ul(["Como os embarcadores enviam seus volumes", "Como acompanham esses envios", "Como pagam por eles"]) +
             "<h3>Aprendizados</h3>" + points([
                 ("A coleta é um diferencial", "Traz comodidade para os embarcadores, independente do perfil e do volume."),
                 ("Precificação", "Nem todas as transportadoras oferecem faturamento para SMB. Isso varia com o volume, assim como o valor de cada envio."),
                 ("Modelo operacional", "Poucas transportadoras fazem coleta, e boa parte das que fazem não automatiza o serviço, o que encarece a operação."),
                 ("Relacionamento com SMB", "O mercado SMB não é novidade para as transportadoras. A maioria exige nota fiscal ou declaração de conteúdo."),
             ])),
            ("solucao", "A solução",
             "<h3>Simples</h3><p>O embarcador informa onde coletar e com quem falar. A Loggi retira e entrega.</p>"
             "<h3>Flexível</h3><p>Diferentes formas de manifestar o volume na plataforma.</p>"
             + fig("cases/envios-1", "Telas do Loggi Envios para informar o endereço de coleta e manifestar os pacotes") +
             "<h3>Escolha quando</h3><p>O embarcador escolhe o dia e a janela de horário da coleta e pode criar coletas recorrentes, deixando tudo automatizado.</p>"
             "<h3>Acompanhe de ponta a ponta</h3><p>Visibilidade do volume desde que é manifestado, de forma unitária ou em massa, com acompanhamento da movimentação e possibilidade de alterar informações.</p>"
             + fig("cases/envios-2", "Telas de acompanhamento de coletas e pacotes do Loggi Envios")),
            ("resultados", "Métricas e resultados",
             "<p>A média é de 658 coletas por dia, e 91% delas são recorrentes e automatizadas. Quase metade dos embarcadores agenda de uma a duas coletas por semana.</p>"
             "<p>Das coletas criadas na plataforma, 83% são concluídas com sucesso. Cerca de 16% são canceladas automaticamente por falhas na alocação, um ponto de atenção que já estava em discussão na tribo.</p>"
             '<figure class="bar" aria-label="Situação das coletas criadas">'
             '<div class="bar-track" role="img" aria-label="83% realizadas com sucesso, 15,7% canceladas pela Loggi, 1,3% canceladas pelo embarcador">'
             '<span class="c-ok" style="width:83%"></span><span class="c-loggi" style="width:15.7%"></span><span class="c-emb" style="width:1.3%"></span></div>'
             '<ul class="bar-legend"><li><i class="c-ok"></i>83% realizadas com sucesso</li><li><i class="c-loggi"></i>15,7% canceladas pela Loggi</li><li><i class="c-emb"></i>1,3% canceladas pelo embarcador</li></ul></figure>'
             "<p style='margin-top:1.5rem'>São aproximadamente 2 milhões de pacotes coletados por semana pelo Loggi Envios, com SLA de entrega de 97,3%.</p>"
             "<h3>66,3% de retenção após a ativação</h3><p>Consideramos a retenção baixa após 6 semanas de uso. Para entender os motivos, conversamos com embarcadores que deixaram de enviar ou reduziram o volume. As respostas apontaram principalmente para preço, atrasos e cancelamentos de coletas.</p>"),
            ("contribuicoes", "Minhas contribuições", points([
                ("Criação de um envio", "Na segunda etapa do projeto, identifiquei melhorias na criação de envios e na manifestação dos pacotes, mapeei os casos de erro e as validações do fluxo de ponta a ponta."),
                ("Acompanhamento de coletas e pacotes", "Defini o fluxo de acompanhamento com base em pesquisas, entrevistas e testes de usabilidade e percepção, priorizando as informações mais relevantes para os embarcadores."),
                ("Coletas recorrentes", "Melhorei o fluxo de coletas individuais, defini o de coletas recorrentes sem declaração de conteúdo e desenhei a área de configurações."),
                ("Integrações", "Desenhei o fluxo de integração com ERPs como Bling e Nuvemshop e com marketplaces como a Shopee."),
            ])),
            ("resumo", "Resumo",
             "<p>O Loggi Envios reuniu diferentes soluções em uma plataforma única e self-service, trazendo simplicidade e escala para os embarcadores SMB.</p>"
             "<p>Apesar dos bons números de automação e SLA, o projeto revelou um novo desafio: reter pequenos e médios embarcadores exigiria não só eficiência operacional, mas também preço competitivo e confiança no serviço de coleta. Essa visão guiou as iterações seguintes do produto.</p>"),
        ],
    ),

    # ------------------------------------------------------------ DARWIN
    "darwin": dict(
        title="Darwin Seguros",
        company="Darwin Seguros",
        year="2022",
        role="Product Designer (freelance)",
        summary="App core de uma seguradora que precifica o seguro do carro pelo jeito que você dirige.",
        key=("App core", "e design system completo, com style guide e documentação"),
        description="Case Darwin Seguros: app core de uma seguradora que precifica o seguro pela forma de dirigir, com design system completo.",
        intro=[
            "A Darwin Seguros usa tecnologia para precificar o seguro pela forma como cada pessoa dirige.",
            "É simples: dirige bem, paga menos; dirige pouco, paga menos também. E você só precisa do celular.",
        ],
        thumb_alt="Três telas do app da Darwin Seguros com o score de direção",
        cover_alt="Telas do app da Darwin Seguros com boas-vindas, score geral e evolução mensal",
    ),

    # ------------------------------------------------------------ ENDEREÇOS
    "enderecos": dict(
        title="Loggi Endereços",
        company="Loggi",
        year="2021",
        role="Product Designer",
        summary="Fluxo para alterar o destinatário e o endereço de entrega de pacotes já em trânsito.",
        key=("46 mil", "pacotes com endereço editado em um único mês"),
        description="Case Loggi Endereços: fluxo para editar o endereço de entrega de pacotes, usado em cerca de 46 mil pacotes por mês.",
        intro=["Cerca de 1% dos pacotes da Loggi tem o endereço editado. Em apenas um mês, isso representou quase 46 mil pacotes."],
        thumb_alt="Telas do app da Loggi para alterar o destinatário e o endereço de entrega",
        cover_alt="Fluxo de alteração de destinatário e endereço de entrega da Loggi",
    ),
}
