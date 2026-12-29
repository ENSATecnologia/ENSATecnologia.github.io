"""Textos do site da ENSA Tecnologia. Só entra produto autorizado pelo Jânio.

Nunca publicar aqui: senha, dado de cliente, defeito de segurança ou código de repositório privado.
"""
import math
from collections import namedtuple
from urllib.parse import quote

ADDRESS = "https://ensatecnologia.github.io/"
GITHUB = "https://github.com/ENSATecnologia/"
# Loja virtual: este site explica, a loja vende. Quando ela mudar de endereço, só esta linha muda.
SHOP = "https://www.ensa.com.br/"
STORE = {
    "ensamed-200s": "ensamed-200s-monitoramento-ambiental-postos-combustiveis",
    "ensamed-200a": "ensamed-200a-projeto-monitoramento-ambiental-completo-postos-combustiveis",
    "ensasen-200a": "ensasen-200a-sensor-de-nivel-para-monitoramento-ambiental",
    "ensacoin-100a": "ensacoin-100a-moedeiro-eletronico-e-controlador-de-acesso-portas-e-calibrador",
    "ensabiofeedback-100a": "ensabiofeedback-100a-treinamento-emocional-reducao-de-estresse-e-ansiedade",
    "ensacontroller-100a": "ensacontroller-100a-modulo-de-gestao-automacao-e-controle-de-acesso-condominial",
    "ensamodio-100a": "ensamodio-100a-modulo-iot-portas-digitais-analogicas-raspberrypi-b1",
    "ensaprotect-100b": "ensaprotect-100b-barreira-de-isolamento-opto-acoplado-com-8-canais-arduino",
    "ensaino": "ensaiot-100a-placa-desenvolvimento-eletronico-codigos-exemplo-arduino",
}
Page = namedtuple("Page", "name title description main image", defaults=[""])


def brand(root):
    return f'<img src="{root}assets/logo.webp" width="500" height="178" alt="ENSA Tecnologia">'


def tabs(t):
    return (("index", "index.html", t("Produtos", "Products")),
            ("custom", "index.html#custom", t("Projeto sob medida", "Custom design")),
            ("ensamed", "ensamed.html", t("Comparar ENSAMed", "Compare ENSAMed")),
            ("ensaino", "ensaino.html", t("Placas abertas", "Open boards")),
            ("contact", "#contact", t("Contato", "Contact")))


# Grupos da página inicial, por uso: nome, explicação e as páginas, na ordem.
GROUPS = (
    (("Monitoramento em postos de combustível", "Fuel station monitoring"),
     ("ensamed-200s", "ensamed-200a", "ensasen-200a")),
    (("Autoatendimento e produção", "Self-service and production"),
     ("ensacoin-100a", "ensamilk-200a", "ensabrew-100a")),
    (("Automação e controle de acesso", "Automation and access control"),
     ("ensacontroller-100a", "ensamodio-100a", "ensaprotect-100b")),
    (("Medição à distância", "Remote metering"),
     ("ensaflux-100a", "ensapulse-100a")),
    (("Biofeedback e pesquisa", "Biofeedback and research"),
     ("ensabiofeedback-100a", "ensabrainzen-100a", "ensafield-100a")),
)
# Os três do destaque, no topo da página inicial.
HERO = ("ensamed-200s", "ensacoin-100a", "ensabrew-100a")

# Página, nome, área de uso e resumo: a lista da página inicial e a de "Outros produtos".
CATALOG = (
    ("ensabrew-100a", "ENSABrew-100A", ("cerveja artesanal", "craft brewing"),
     ("Controlador para cerveja artesanal. Segue a receita sozinho, da brassagem à fervura, e pede o lúpulo na hora certa.",
      "Controller for craft brewing. It follows the recipe by itself, from mash to boil, and asks for the hops at the right time.")),
    ("ensamed-200s", "ENSAMed-200S", ("postos de combustível", "fuel stations"),
     ("Monitora vazamentos em 16 setores pelo Wi-Fi. Você acompanha pelo celular, sem instalar aplicativo.",
      "Leak monitoring in 16 sectors over Wi-Fi. Follow it on your phone, with no app to install.")),
    ("ensamed-200a", "ENSAMed-200A", ("postos de combustível", "fuel stations"),
     ("Painel com visor, teclado e cabo de rede para 16 setores, com programa para o computador.",
      "Panel with display, keypad and network cable for 16 sectors, with a computer program.")),
    ("ensasen-200a", "ENSASen-200A", ("sensor", "sensor"),
     ("Sensor de nível com boia, para sump e interstício de tanque. Usado com o ENSAMed.",
      "Float level sensor for sumps and tank interstices. Used with ENSAMed.")),
    ("ensacoin-100a", "ENSACoin-100A", ("autoatendimento", "self-service"),
     ("Comando por moedas para ar de pneu, aspirador e venda de água por volume.",
      "Coin control for tyre air, vacuum cleaners and water sold by volume.")),
    ("ensamilk-200a", "ENSAMilk-200A", ("venda de leite", "milk dispensing"),
     ("Libera leite em duas saídas, por volume, e registra cada venda.",
      "Dispenses milk from two outlets, by volume, and records each sale.")),
    ("ensaflux-100a", "ENSAFlux-100A", ("medição", "metering"),
     ("Reúne pulsos, nível de água e temperatura e envia tudo a um servidor pelo Wi-Fi.",
      "Gathers pulses, water level and temperature and sends everything to a server over Wi-Fi.")),
    ("ensapulse-100a", "ENSAPulse-100A", ("medição", "metering"),
     ("Conta pulsos de medidores e sensores de vazão em sete entradas.",
      "Counts pulses from meters and flow sensors on seven inputs.")),
    ("ensabiofeedback-100a", "ENSABiofeedback-100A", ("biofeedback", "biofeedback"),
     ("Mede os batimentos no dedo e leva a variação deles para um jogo de respiração no computador.",
      "Measures the heartbeat at the finger and takes its variation to a breathing game on the computer.")),
    ("ensabrainzen-100a", "ENSABrainZen-100A", ("EEG", "EEG"),
     ("Leitor de sinais de EEG com aplicativo para ver o sinal, treinar e guardar as sessões.",
      "EEG signal reader with an app to see the signal, train and keep the sessions.")),
    ("ensafield-100a", "ENSAField-100A", ("eletroporação", "electroporation"),
     ("Eletroporador com tela sensível ao toque, protocolos salvos e histórico das execuções.",
      "Electroporator with a touch screen, saved protocols and a history of the runs.")),
    ("ensacontroller-100a", "ENSAController-100A", ("controle de acesso", "access control"),
     ("Controla portas, portões e cancelas por TAG ou leitor de proximidade, com cadastro pelo navegador.",
      "Controls doors, gates and barriers by tag or proximity reader, with registration in the browser.")),
    ("ensamodio-100a", "ENSAModIO-100A", ("automação", "automation"),
     ("Lê sensores e contatos e aciona cargas à distância: bombas, portões, caixas d’água.",
      "Reads sensors and contacts and switches loads remotely: pumps, gates, water tanks.")),
    ("ensaprotect-100b", "ENSAProtect-100B", ("proteção de sinais", "signal protection"),
     ("Oito canais isolados por luz, entre o sensor de campo e a entrada do controlador.",
      "Eight optically isolated channels between the field sensor and the controller input.")),
    ("ensaino", "ENSAino", ("hardware aberto", "open hardware"),
     ("Placas de desenvolvimento 100A e 200A, com o projeto completo no GitHub.",
      "The 100A and 200A development boards, with the full design on GitHub.")),
)


def footer(t, root):
    return f"""<div><p class="foot-brand">ENSA Tecnologia</p>
<p>Rua José Salvador Diniz, 85, Ponte do Imaruim<br>Palhoça, SC, {t('Brasil', 'Brazil')}<br>CNPJ 80.443.245/0001-22</p></div>
<div><h2>{t('Contato', 'Contact')}</h2><ul><li><a href="tel:+554830171000">{t('(48) 3017-1000', '+55 48 3017-1000')}</a></li>
<li><a href="mailto:contato@ensa.com.br">contato@ensa.com.br</a></li>
<li><a href="{SHOP}">{t('Loja', 'Shop')}</a></li><li><a href="https://github.com/ENSATecnologia">GitHub</a></li></ul></div>
<div><h2>{t('Este site', 'This site')}</h2>
<p>{t('Sem cookies, sem rastreadores e sem nada carregado de outros servidores.', 'No cookies, no trackers, nothing loaded from other servers.')}
{t('Fonte', 'Typeface')}: Red Hat, <a href="{root}assets/OFL.txt">SIL Open Font License</a>.</p></div>"""


def whatsapp(t, subject=""):
    """Conversa pronta no WhatsApp da ENSA; o cliente ainda confere e envia."""
    about = f" {subject}" if subject else ""
    return "https://wa.me/554830171000?text=" + quote(t(f"Olá! Gostaria de um orçamento{' do' + about if about else ''}.",
                                                       f"Hello! I would like a quote{' for' + about if about else ''}."))


def store_link(page):
    return f"{SHOP}produtos/{STORE[page]}/"


def buy(t, page, name):
    """Botões da abertura: comprar na loja quando ela tem o produto; senão, pedir orçamento."""
    if page not in STORE:
        return f'<a class="button" href="{whatsapp(t, name)}">{t("Pedir orçamento", "Ask for a quote")}</a>'
    # Do ENSAMed-200A a loja vende o projeto completo, não o painel avulso.
    label = t("Ver na loja", "See it in the shop") if page == "ensamed-200a" else t("Ver preço e comprar", "See price and buy")
    return (f'<a class="button" href="{store_link(page)}">{icon("cart")}{label}</a>'
            f'<a class="button quiet" href="{whatsapp(t, name)}">{t("Tirar uma dúvida", "Ask a question")}</a>')


def quote_buttons(t, subject=""):
    mail = "mailto:contato@ensa.com.br?subject=" + quote(t("Orçamento", "Quote") + (f": {subject}" if subject else ""))
    return f"""<a class="button" href="{whatsapp(t, subject)}">{t('Pedir orçamento no WhatsApp', 'Ask for a quote on WhatsApp')}</a><a class="button quiet" href="{mail}">{t('Por e-mail', 'By e-mail')}</a>"""


def contact(t, subject=""):
    return f"""<section class="talk" aria-labelledby="contact"><div><h2 id="contact">{t('Fale com a ENSA', 'Talk to ENSA')}</h2>
<p class="intro">{t('Conte o que você precisa. Se já existe um produto para isso, indicamos; se não existe, projetamos.', 'Tell us what you need. If a product already does it, we point you to it; if not, we design one.')}</p>
<p class="actions">{quote_buttons(t, subject)}</p></div>
<address><a href="tel:+554830171000">{t('(48) 3017-1000', '+55 48 3017-1000')}</a><br><a href="mailto:contato@ensa.com.br">contato@ensa.com.br</a><br>
Rua José Salvador Diniz, 85, Ponte do Imaruim<br>Palhoça, SC, {t('Brasil', 'Brazil')}</address></section>"""


# Imagem real de cada produto (arquivo, largura, altura, descrição). Sem imagem própria, vale o desenho de art().
PHOTOS = {
    "ensabrew-100a": ("ensabrew-front.webp", 1113, 841, ("Controlador ENSABrew-100A: caixa cinza com painel verde, visor e teclas.", "ENSABrew-100A controller: grey box with a green panel, display and keys.")),
    "ensamed-200s": ("ensamed-200s-set.webp", 1200, 838, ("ENSAMed-200S com a tampa dos conectores levantada e, ao lado, a tela de monitoramento no celular.", "ENSAMed-200S with the connector cover lifted and, beside it, the monitoring screen on a phone.")),
    "ensasen-200a": ("ensasen-200a.webp", 934, 807, ("Sensor ENSASen-200A: corpo de alumínio, tampa branca e cabo preto enrolado.", "ENSASen-200A sensor: aluminium body, white cap and coiled black cable.")),
    "ensacontroller-100a": ("ensacontroller-100a.webp", 500, 323, ("ENSAController-100A: caixa preta com oito conectores de porta na frente.", "ENSAController-100A: black box with eight door connectors at the front.")),
    "ensamodio-100a": ("ensamodio-100a.webp", 500, 497, ("ENSAModIO-100A: caixa preta com antena e bornes verdes em dois lados.", "ENSAModIO-100A: black box with an antenna and green terminals on two sides.")),
    "ensaprotect-100b": ("ensaprotect-100b.webp", 607, 436, ("ENSAProtect-100B: caixa preta compacta, de 138 por 92 por 40 milímetros.", "ENSAProtect-100B: compact black box, 138 by 92 by 40 millimetres.")),
    "ensamed-200a": ("card-ensamed-200a.webp", 800, 600, ("Painel ENSAMed-200A: caixa preta com visor, teclado numérico e conectores dos sensores à mostra.", "ENSAMed-200A panel: black box with display, numeric keypad and the sensor connectors in view.")),
    "ensacoin-100a": ("ensacoin.webp", 344, 497, ("Máquina ENSACoin-100A: visor, dois botões verdes iluminados e moedeiro metálico.", "ENSACoin-100A machine: display, two lit green buttons and a metal coin acceptor.")),
    "ensaflux-100a": ("ensaflux.webp", 1025, 886, ("Placa do ENSAFlux-100A ligada, com o visor e o sonar conectados por cabo.", "ENSAFlux-100A board switched on, with the display and the sonar on cables.")),
    "ensabiofeedback-100a": ("card-ensabiofeedback-100a.webp", 800, 600, ("Aparelho ENSABiofeedback-100A: caixa branca com painel verde, visor e entradas dos sensores.", "ENSABiofeedback-100A unit: white box with a green panel, display and sensor inputs.")),
    "ensafield-100a": ("ensafield.webp", 1200, 704, ("ENSAField-100A: gabinete preto com alças, tela, conectores, bornes de potência e botão de ajuste.", "ENSAField-100A: black enclosure with handles, screen, connectors, power terminals and adjustment knob.")),
    "ensamilk-200a": ("ensamilk.webp", 1000, 1259, ("Ilustração do ENSAMilk-200A com visor, teclado, moedeiro e duas saídas de leite sobre garrafas.", "Illustration of ENSAMilk-200A with display, keypad, coin slot and two milk outlets over bottles.")),
    "ensapulse-100a": ("ensapulse.webp", 630, 306, ("Placa do contador de pulsos: bornes de entrada, sete isoladores e o microcontrolador.", "Pulse counter board: input terminals, seven isolators and the microcontroller.")),
    "ensabrainzen-100a": ("ensabrainzen-board.webp", 688, 234, ("Placa BrainZen montada, vista de cima.", "Assembled BrainZen board, seen from above.")),
    "ensaino": ("card-ensaino.webp", 800, 600, ("Placa ENSAino-200A montada, com cinco relés na borda de baixo.", "Assembled ENSAino-200A board, with five relays along the lower edge.")),
}
CAPTIONS = {
    "ensabrew-100a": ("Imagem do projeto mecânico, versão 2.0.", "Image from the mechanical design, version 2.0."),
    "ensamed-200s": ("Aparelho em ilustração; tela real, com nomes e estados inventados.", "Unit as an illustration; real screen, with made-up names and states."),
    "ensasen-200a": ("O sensor com os seus 5 metros de cabo.", "The sensor with its 5 metres of cable."),
    "ensacontroller-100a": ("ENSAController-100A.", "ENSAController-100A."),
    "ensamodio-100a": ("ENSAModIO-100A.", "ENSAModIO-100A."),
    "ensaprotect-100b": ("Medidas da caixa.", "Size of the box."),
    "ensamed-200a": ("ENSAMed-200A, com a tampa dos conectores aberta.", "ENSAMed-200A, with the connector cover open."),
    "ensacoin-100a": ("ENSACoin-100A.", "ENSACoin-100A."),
    "ensaflux-100a": ("Placa ligada, com visor e sonar.", "Board switched on, with display and sonar."),
    "ensabiofeedback-100a": ("O aparelho, com as entradas dos sensores na lateral.", "The unit, with the sensor inputs on the side."),
    "ensafield-100a": ("Imagem 3D, a partir do projeto mecânico e do painel.", "3D image, from the mechanical design and the panel."),
    "ensamilk-200a": ("Ilustração 3D. O gabinete final pode mudar.", "3D illustration. The final enclosure may change."),
    "ensapulse-100a": ("As entradas e o contador, na placa do ENSAFlux-100A.", "The inputs and the counter, on the ENSAFlux-100A board."),
    "ensabrainzen-100a": ("A placa do leitor.", "The reader board."),
    "ensaino": ("ENSAino-200A montada.", "Assembled ENSAino-200A."),
}

# Três ou quatro números que resumem cada produto, logo abaixo da abertura
FACTS = {
    "ensamed-200s": (("16", "setores", "sectors"), ("Wi-Fi", "sem aplicativo", "with no app"), ("9 a 12 V", "alimentação", "power supply"), ("80 m", "até cada sensor", "to each sensor")),
    "ensamed-200a": (("16", "setores", "sectors"), ("Ethernet", "cabo de rede", "network cable"), ("20 teclas", "no painel", "on the panel"), ("80 m", "até cada sensor", "to each sensor")),
    "ensasen-200a": (("5 m", "de cabo", "of cable"), ("82 mm", "de altura", "high"), ("42 mm", "de diâmetro", "in diameter"), ("IP66", "proteção", "protection")),
    "ensacoin-100a": (("2", "serviços", "services"), ("122 mm", "de largura", "wide"), ("252 mm", "de altura", "high"), ("Sem rede", "continua vendendo", "it keeps selling")),
    "ensamilk-200a": (("2", "saídas de leite", "milk outlets"), ("Litros", "medidos por sensor", "measured by a sensor"), ("Sem rede", "continua vendendo", "it keeps selling")),
    "ensabrew-100a": (("10", "patamares", "steps"), ("6 teclas", "e visor", "and a display"), ("GPL 3", "projeto aberto", "open design")),
    "ensacontroller-100a": (("8", "saídas de relé", "relay outputs"), ("4", "leitores Wiegand", "Wiegand readers"), ("12 V", "alimentação", "power supply"), ("Ethernet", "rede", "network")),
    "ensamodio-100a": (("14", "entradas digitais", "digital inputs"), ("2", "entradas analógicas", "analogue inputs"), ("5", "saídas", "outputs"), ("API", "para outros sistemas", "for other systems")),
    "ensaprotect-100b": (("8", "canais isolados", "isolated channels"), ("3,6 a 24 V", "alimentação", "power supply"), ("138 mm", "de comprimento", "long")),
    "ensaflux-100a": (("7", "entradas de pulso", "pulse inputs"), ("Wi-Fi", "rede", "network"), ("Cartão", "guarda sem rede", "stores with no network")),
    "ensapulse-100a": (("7", "entradas", "inputs"), ("2", "modos por entrada", "modes per input"), ("Memória", "não perde o total", "keeps the total")),
    "ensabiofeedback-100a": (("USB", "ligação", "connection"), ("Visor", "funciona sem PC", "works without a PC"), ("Sem internet", "no jogo", "in the game")),
    "ensaino": (("2 placas", "100A e 200A", "100A and 200A"), ("16 MHz", "ATmega2561", "ATmega2561"), ("GPL 3", "projeto aberto", "open design")),
}
FACTS_EN = {"9 a 12 V": "9 to 12 V", "20 teclas": "20 keys", "Sem rede": "Offline", "Litros": "Litres", "6 teclas": "6 keys", "3,6 a 24 V": "3.6 to 24 V",
            "Cartão": "Card", "Memória": "Memory", "Visor": "Display", "Sem internet": "No internet", "2 placas": "2 boards"}

# Ícones de linha, em uma grade de 24 por 24.
ICONS = {
    "bell": "M6 17V11a6 6 0 0 1 12 0v6l1.5 2h-15zM10 21h4", "cable": "M3 12h6M15 12h6M9 8v8M15 8v8M11 5l2 3M13 16l-2 3",
    "clock": "M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18M12 7v5l3.5 2", "map": "M4 6l5-2l6 2l5-2v14l-5 2l-6-2l-5 2zM9 4v14M15 6v14",
    "coin": "M12 3a9 9 0 1 0 0 18a9 9 0 0 0 0-18M14.8 9c-.6-1.2-5.6-1.6-5.6.8c0 2.6 5.8 1.4 5.8 4.2c0 2.4-5.4 2.2-6 .6M12 6.2v11.6",
    "drop": "M12 3c4 5 6 7.6 6 11a6 6 0 0 1-12 0c0-3.4 2-6 6-11z", "heat": "M10 14V5a2 2 0 0 1 4 0v9a4 4 0 1 1-4 0M12 9v8",
    "battery": "M3 8h15v8H3zM21 11v2M6 11v2M9 11v2M12 11v2", "wifi": "M3 9.5a13 13 0 0 1 18 0M6 13a8.500 8.500 0 0 1 12 0M9 16.300a4.300 4.300 0 0 1 6 0M12 19.500v.1",
    "chip": "M7 7h10v10H7zM10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4",
    "heart": "M12 20C5 15 3 12 3 8.800A4.500 4.500 0 0 1 12 7a4.500 4.500 0 0 1 9 1.800C21 12 19 15 12 20zM6 12h3l1.500-3l2.500 5l1.500-2H18",
    "wave": "M3 12h4l2-7l4 14l3-9l1.500 2H21", "chart": "M4 4v16h16M8 16v-4M12 16V8M16 16v-6", "save": "M5 4h11l3 3v13H5zM8 4v5h7V4M8 20v-6h8v6",
    "screen": "M3 5h18v11H3zM9 20h6M12 16v4", "two": "M4 4h7v16H4zM13 4h7v16h-7zM7.500 8v3M16.500 8v3", "gear": "M4 7h9M17 7h3M4 17h3M11 17h9M15 5v4M9 15v4M4 12h4M12 12h8M10 10v4",
    "pedal": "M4 19h16M5 16l13-6l1.500 3L7 19", "pulse": "M3 17h4V7h4v10h4V7h4v10h2", "count": "M4 6h16v12H4zM9.300 6v12M14.700 6v12M6.600 10v4M12 10v4M17.400 10v4",
    "breath": "M12 5v14M12 5l-4 4M12 5l4 4M4 19c2-2 3-2 5 0M15 19c2-2 3-2 5 0", "offline": "M12 3l8 3v6c0 5-3.500 7.500-8 9c-4.500-1.500-8-4-8-9V6zM8.500 12l2.500 2.500l4.500-5",
    "relay": "M3 12h5l7-5M16 12h5M8 12v.1M12 16v4M9 20h6", "box": "M12 3l8 4.500v9L12 21l-8-4.500v-9zM4 7.500l8 4.500l8-4.500M12 12v9", "cart": "M3 4h3l2.500 11h9.500l2.500-8H7M10 19.500v.1M17 19.500v.1", "shield": "M12 3l8 3v6c0 5-3.500 7.500-8 9c-4.500-1.500-8-4-8-9V6z", "phone": "M8 3h8v18H8zM11 18h2", "door": "M6 21V3h12v18M3 21h18M14.500 12v.1", "pump": "M5 21V4h9v17M3 21h13M7.500 7h4v4h-4M14 10h3v7h2V8l-2-2",
    "power": "M12 3v9M7 6.500a8 8 0 1 0 10 0", "list": "M9 6h11M9 12h11M9 18h11M4.500 6h.1M4.500 12h.1M4.500 18h.1",
}


def icon(name):
    return f'<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="{ICONS[name]}"/></svg>'


def art(page):
    """Desenho do que o equipamento faz, para os produtos sem imagem própria."""
    if page == "ensamed":            # posto: bomba, tanques no chão e o painel com os setores
        dots = "".join(f'<circle class="{"f" if k != 6 else "a"}" cx="{352 + 22 * (k % 4)}" cy="{74 + 20 * (k // 4)}" r="6"/>' for k in range(16))
        body = ('<path class="l" d="M20,150H460"/><path class="w" d="M40,60h150v14H40zM56,74v76M174,74v76"/><path class="w" d="M96,100h36v50H96z"/><path class="s" d="M102,108h24v12h-24M132,112h10v26"/>'
                '<rect class="g" x="40" y="176" width="96" height="42" rx="21"/><rect class="g" x="160" y="176" width="96" height="42" rx="21"/><rect class="l" x="40" y="176" width="96" height="42" rx="21"/><rect class="l" x="160" y="176" width="96" height="42" rx="21"/>'
                '<path class="s" d="M88,176v-26M208,176v-26M136,197h24M256,197h44V110h30"/><circle class="f" cx="88" cy="197" r="5"/><circle class="f" cx="208" cy="197" r="5"/>'
                f'<rect class="w" x="330" y="34" width="110" height="112" rx="8"/><path class="s" d="M342,50h86"/>{dots}')
    elif page == "ensacoin-100a":    # moeda, máquina e os dois serviços
        body = ('<circle class="w" cx="66" cy="70" r="24"/><path class="l" d="M66,58v24M58,62h12M58,78h12M98,82l36,18M126,90l8,10l-13,3"/>'
                '<rect class="w" x="150" y="34" width="130" height="176" rx="10"/><rect class="g" x="168" y="52" width="94" height="38" rx="4"/><path class="s" d="M178,66h56M178,76h34"/><path class="l" d="M206,112h20"/><circle class="w" cx="192" cy="150" r="11"/><circle class="f" cx="238" cy="150" r="11"/><path class="s" d="M168,184h94"/>'
                '<path class="l" d="M280,86h40M280,164h40"/><circle class="w" cx="372" cy="80" r="36"/><circle class="g" cx="372" cy="80" r="36"/><circle class="w" cx="372" cy="80" r="16"/><path class="l" d="M320,86l18,-4"/>'
                '<path class="w" d="M340,146h52a18,18 0 0 1 18,18v32h-70z"/><path class="l" d="M410,176c30,0 14,28 40,28M320,164h20"/><circle class="f" cx="356" cy="200" r="7"/><circle class="f" cx="396" cy="200" r="7"/>')
    elif page == "ensamilk-200a":    # tanque, duas saídas e garrafas
        bottle = lambda x, level: (f'<path class="g" d="M{x - 17},{level}h34V214h-34z"/><path class="l" d="M{x - 8},148h16v12l9,12v42h-34v-42l9,-12z"/>')
        body = ('<path class="g" d="M60,62h190v44H60z"/><rect class="l" x="60" y="26" width="190" height="80" rx="16"/><path class="s" d="M76,62c12,-6 22,6 34,0s22,6 34,0s22,6 34,0s22,6 34,0"/>'
                '<path class="l" d="M104,106v26M206,106v26"/><path class="w" d="M92,112h24v12H92zM194,112h24v12h-24z"/>' + bottle(104, 186) + bottle(206, 176) +
                '<rect class="w" x="310" y="44" width="124" height="150" rx="10"/><rect class="g" x="326" y="60" width="92" height="36" rx="4"/><path class="s" d="M336,74h50M336,84h30M250,66h30v50h30"/>'
                + "".join(f'<circle class="w" cx="{346 + 26 * (k % 3)}" cy="{118 + 24 * (k // 3)}" r="8"/>' for k in range(9)) + '<path class="l" d="M40,214H270"/>')
    elif page == "ensaflux-100a":    # tanque com sonar, termômetro, pulsos e o Wi-Fi
        body = ('<path class="g" d="M36,130h104v80H36z"/><path class="l" d="M36,60v150h104V60"/><path class="s" d="M36,130h104M76,66l-10,56M100,66l10,56"/><rect class="f" x="72" y="46" width="32" height="16" rx="3"/>'
                '<path class="l" d="M180,40a8,8 0 0 1 16,0v52a15,15 0 1 1 -16,0z"/><circle class="f" cx="188" cy="104" r="8"/><path class="l" d="M168,196h12v-28h14v28h14v-28h14v28h12"/>'
                '<path class="s" d="M104,54h52v76h106M204,90h34v40M234,182h14v-32h14"/><rect class="w" x="262" y="92" width="92" height="82" rx="10"/><path class="s" d="M276,110h64v24h-64z"/><circle class="f" cx="284" cy="154" r="5"/><circle class="w" cx="308" cy="154" r="5"/><circle class="w" cx="332" cy="154" r="5"/>'
                '<path class="l" d="M288,72a30,30 0 0 1 40,0M278,60a46,46 0 0 1 60,0M354,132h30"/><path class="w" d="M384,84h66v30h-66zM384,118h66v30h-66zM384,152h66v30h-66z"/><path class="s" d="M396,99h26M396,133h26M396,167h26"/><circle class="f" cx="438" cy="99" r="4"/><circle class="f" cx="438" cy="133" r="4"/><circle class="f" cx="438" cy="167" r="4"/>')
    elif page == "ensapulse-100a":   # sete trens de pulsos somados
        trains = "".join('<path class="l" d="M24,%d' % (42 + 28 * k) + "".join(f"h{w}v-14h{w}v14" for _ in range(n)) + f'H212"/><path class="s" d="M212,{42 + 28 * k}H262"/>' for k, (w, n) in enumerate(((10, 8), (16, 5), (7, 11), (22, 3), (12, 6), (9, 9), (28, 2))))
        body = trains + '<rect class="w" x="262" y="22" width="86" height="200" rx="10"/><path class="l" d="M348,122h26"/><rect class="w" x="374" y="96" width="86" height="52" rx="6"/><path class="s" d="M395.500,96v52M417,96v52M438.500,96v52"/>' + "".join(f'<circle class="f" cx="280" cy="{42 + 28 * k}" r="5"/>' for k in range(7))
    else:                            # EEG: cabeça com eletrodos e o sinal
        points = " ".join(f"{x},{120 - 22 * math.sin(x / 7) * math.sin(x / 41) - 9 * math.sin(x / 2.7):.1f}" for x in range(250, 451))
        body = ('<path class="g" d="M60,120a66,66 0 1 1 132,0c0,30 -14,42 -18,62v34h-66v-24h-22c-10,0 -8,-20 -10,-28l-20,-8z"/><path class="l" d="M60,120a66,66 0 1 1 132,0c0,30 -14,42 -18,62v34h-66v-24h-22c-10,0 -8,-20 -10,-28l-20,-8z"/>'
                '<path class="s" d="M84,78C120,20 170,40 236,60M126,54C160,20 200,40 236,60M172,78C190,50 210,50 236,60"/><circle class="f" cx="84" cy="78" r="7"/><circle class="f" cx="126" cy="54" r="7"/><circle class="f" cx="172" cy="78" r="7"/>'
                f'<rect class="w" x="236" y="40" width="222" height="160" rx="10"/><path class="s" d="M250,120h200M250,80h200M250,160h200"/><path class="l" d="M{points}"/>')
    return f'<svg viewBox="0 0 480 240" aria-hidden="true">{body}</svg>'


def picture(t, root, page):
    if page not in PHOTOS:
        return art(page)
    file, width, height, alt = PHOTOS[page]
    return f'<img src="{root}assets/{file}" width="{width}" height="{height}" alt="{t(*alt)}">'


def card_image(t, root, page, lazy=" loading=\"lazy\""):
    """Foto do cartão: todas em fundo branco, com o mesmo tamanho e a mesma margem."""
    return f'<img src="{root}assets/card-{page}.webp" width="800" height="600" alt="{t(*PHOTOS[page][3])}"{lazy}>'


def tiles(t, root, items):
    """Cartões dos produtos, com imagem, área de uso e resumo."""
    return '<div class="cards">' + "".join(
        f'<article class="card"><div class="art">{card_image(t, root, page)}</div><div class="in"><span class="tag">{t(*area)}{f'<b class="sold">{t("na loja", "in the shop")}</b>' if page in STORE else ""}</span><h3><a href="{page}.html">{name}</a></h3><p>{t(*text)}</p></div></article>'
        for page, name, area, text in items) + "</div>"


def custom(t):
    """Projeto sob medida: as etapas, da ideia ao equipamento testado."""
    stages = (
        ("list", t("Ideia", "Idea"), t("Você conta o problema. Definimos o que o equipamento mede, comanda e mostra.", "You tell us the problem. We define what the equipment measures, controls and shows.")),
        ("chip", t("Placa", "Board"), t("Esquema, escolha dos componentes e desenho da placa.", "Schematic, choice of components and board layout.")),
        ("screen", t("Programa", "Software"), t("O programa do equipamento e, se precisar, o do computador ou do celular.", "The program of the equipment and, if needed, the one for the computer or phone.")),
        ("box", t("Gabinete", "Enclosure"), t("Caixa, painel e conectores, no lugar certo para o uso.", "Box, panel and connectors, in the right place for the use.")),
        ("offline", t("Teste", "Test"), t("O conjunto é conferido em bancada antes da entrega.", "The whole set is checked on the bench before delivery.")))
    return f"""<section aria-labelledby="custom"><h2 id="custom">{t('Projetamos o seu equipamento', 'We design your equipment')}</h2>
<p class="intro">{t('Precisa de algo que não está na lista? Fazemos o projeto inteiro, com uma só equipe.', 'Need something that is not on the list? We do the whole design, with a single team.')}</p>
<ol class="stages">{"".join(f"<li>{icon(i)}<h3>{name}</h3><p>{text}</p></li>" for i, name, text in stages)}</ol>
<p class="actions">{quote_buttons(t, t("projeto sob medida", "a custom design"))}</p></section>"""


def home(t, root):
    items = {item[0]: item for item in CATALOG}
    shots = "".join(f'<a href="{page}.html">{card_image(t, root, page, "")}<span>{items[page][1]}</span></a>' for page in HERO)
    groups = "".join(f"""<section aria-labelledby="group{n}"><h2 id="group{n}">{t(*name)}</h2>{tiles(t, root, [items[page] for page in pages])}</section>
""" for n, (name, pages) in enumerate(GROUPS, 1))
    return f"""<section class="head hero"><div><h1>{t('Equipamentos eletrônicos, do projeto ao produto', 'Electronic equipment, from design to product')}</h1>
<p class="lead">{t('A ENSA Tecnologia projeta em Palhoça a placa, o programa e o gabinete. Escolha um produto pronto ou peça um sob medida.',
  'ENSA Tecnologia designs the board, the software and the enclosure in southern Brazil. Choose a ready product or ask for a custom one.')}</p>
<p class="actions"><a class="button" href="#group1">{t('Ver os produtos', 'See the products')}</a><a class="button quiet" href="#custom">{t('Projeto sob medida', 'Custom design')}</a></p></div>
<div class="shots">{shots}</div></section>
{groups}<section class="shop-band" aria-labelledby="shop"><div><h2 id="shop">{t('Aqui a parte técnica; na loja, a compra', 'The technical side here, the purchase in the shop')}</h2>
<p class="intro">{t('Neste site você vê como cada equipamento funciona, as medidas e as ligações. Preço, frete e pagamento ficam na loja da ENSA.', 'This site shows how each unit works, its size and its connections. Price, shipping and payment are in the ENSA shop (in Portuguese).')}</p></div>
<p class="actions"><a class="button" href="{SHOP}">{icon("cart")}{t('Ir para a loja', 'Go to the shop')}</a></p></section>
<section class="open-boards" aria-labelledby="open"><div><p class="tag">{t('hardware aberto', 'open hardware')}</p><h2 id="open">ENSAino</h2>
<p class="intro">{t(*items["ensaino"][3])}</p><p class="actions"><a class="button quiet" href="ensaino.html">{t('Conhecer as placas', 'See the boards')}</a></p></div>
{card_image(t, root, "ensaino")}</section>
{custom(t)}
{contact(t)}"""


def sheet(t, root, page, lead, sections, specs, note="", actions=""):
    """Padrão das páginas de produto: abertura com imagem, seções, ficha técnica, outros produtos e contato."""
    _, name, area, _ = next(item for item in CATALOG if item[0] == page)
    note = f'\n<p class="note">{note}</p>' if note else ""
    caption = t(*CAPTIONS.get(page, ("Desenho ilustrativo.", "Illustrative drawing.")))
    data = '<dl class="specs">' + "".join(f"<div><dt>{key}</dt><dd>{value}</dd></div>" for key, value in specs) + "</dl>"
    parts = (*sections, (t("Ficha técnica", "Data sheet"), data + f'<p class="actions"><button class="button quiet" type="button" data-print hidden>{t("Imprimir ou salvar em PDF", "Print or save as PDF")}</button></p>'))
    body = "".join(f'<section aria-labelledby="part{n}"><h2 id="part{n}">{title}</h2>\n{text}</section>\n'
                   for n, (title, text) in enumerate(parts, 1))
    jump = "".join(f'<a href="#part{n}">{title}</a>' for n, (title, _) in enumerate(parts, 1))
    english = t("pt", "en") == "en"
    facts = "".join(f"<li><strong>{FACTS_EN.get(number, number) if english else number}</strong><span>{t(pt, en)}</span></li>" for number, pt, en in FACTS.get(page, ()))
    facts = f'<ul class="facts">{facts}</ul>\n' if facts else ""
    return f"""<section class="head product-head"><div><p class="tag">{t(*area)}</p><h1>{name}</h1>
<p class="lead">{lead}</p>{note}
<p class="actions">{buy(t, page, name)}{actions}</p></div>
<figure class="frame art">{picture(t, root, page)}<figcaption>{caption}</figcaption></figure></section>
{facts}<nav class="jump" aria-label="{t('Nesta página', 'On this page')}">{jump}</nav>
{body}{others(t, root, page)}
{contact(t, name)}"""


def others(t, root, page):
    """Três produtos: primeiro os do mesmo grupo, depois os seguintes da lista."""
    here = next(k for k, item in enumerate(CATALOG) if item[0] == page)
    group = next((pages for _, pages in GROUPS if page in pages), ())
    around = [CATALOG[(here + k) % len(CATALOG)] for k in range(1, len(CATALOG))]
    following = sorted(around, key=lambda item: item[0] not in group)[:3]
    return f"""<section aria-labelledby="others"><h2 id="others">{t('Outros produtos', 'Other products')}</h2>{tiles(t, root, following)}
<p class="all"><a href="index.html">{t('Ver todos os produtos', 'See all products')}</a></p></section>"""


def cards(items, icons):
    """Funções: ícone, nome e explicação."""
    icons = icons.split()
    assert len(icons) == len(items), icons
    return '<div class="functions">' + "".join(f'<article>{icon(i)}<h3>{name}</h3><p>{text}</p></article>' for i, (name, text) in zip(icons, items)) + "</div>"


def gallery(root, items):
    """Fotos lado a lado, cada uma com a sua legenda."""
    return '<div class="gallery">' + "".join(
        f'<figure><img src="{root}assets/{file}" width="{width}" height="{height}" alt="{text}"><figcaption>{text}</figcaption></figure>'
        for file, width, height, text in items) + "</div>"


def steps(items):
    return '<ol class="steps">' + "".join(f"<li><h3>{name}</h3><p>{text}</p></li>" for name, text in items) + "</ol>"


def intro(text):
    return f'<p class="intro">{text}</p>'


def warning(text):
    return f'\n<p class="warning">{text}</p>'


def ensabrew(t, root):
    stages = (
        (t("Enchimento", "Filling"), t("Conta os litros pelo sensor de fluxo e fecha a água no volume pedido.", "Counts litres with the flow sensor and closes the water at the volume you asked for.")),
        (t("Brassagem", "Mash"), t("Até dez patamares, cada um com a sua temperatura e o seu tempo.", "Up to ten steps, each with its own temperature and time.")),
        (t("Fervura", "Boil"), t("Conta o tempo e avisa a cada adição de lúpulo.", "Keeps the time and calls for each hop addition.")),
        (t("Descanso", "Rest"), t("Marca o whirlpool e o descanso antes de resfriar.", "Times the whirlpool and the rest before chilling.")))
    guards = (
        (t("Sensor solto ou em curto", "Loose or shorted sensor"), t("O aquecimento desliga e o tempo da etapa para.", "Heating turns off and the step timer pauses.")),
        (t("Panela sem líquido", "Empty kettle"), t("Com o sensor de nível ligado, a resistência não fica acesa a seco.", "With the level sensor connected, the heater does not run dry.")),
        (t("Água que não chega", "Water that does not come"), t("Sem fluxo por 15 segundos, a válvula fecha e a tela avisa.", "After 15 seconds with no flow, the valve closes and the screen says so.")),
        (t("Queda de energia", "Power failure"), t("Na volta, a brassagem pode ser continuada pela receita.", "When power returns, the mash can be resumed from the recipe.")))
    views = f"""<div class="views"><img src="{root}assets/ensabrew-front.webp" width="1113" height="841" alt="{t('Frente: visor, seis teclas e quatro luzes.', 'Front: display, six keys and four lights.')}">
<img src="{root}assets/ensabrew-back.webp" width="1113" height="841" alt="{t('Traseira: conectores identificados para sensores e acionamentos.', 'Back: labelled connectors for sensors and outputs.')}"></div>"""
    return sheet(t, root, "ensabrew-100a", t("O controlador que segue a receita da sua cerveja: enche, aquece, conta o tempo e chama você só quando precisa.",
                                             "The controller that follows your beer recipe: it fills, heats, keeps the time and calls you only when needed."), (
        (t("Do malte ao descanso", "From malt to rest"), steps(stages)),
        (t("Quando algo sai do previsto", "When something goes wrong"), cards(guards, "cable drop clock power")
         + warning(t("Estas proteções não substituem um termostato físico de segurança na instalação.", "These protections do not replace a physical safety thermostat in the installation."))),
        (t("Frente e traseira", "Front and back"), views)), (
        (t("Operação", "Operation"), t("Visor, seis teclas e quatro luzes. Funciona sem internet.", "Display, six keys and four lights. It works with no internet.")),
        (t("Receita", "Recipe"), t("Até dez patamares de temperatura e tempo", "Up to ten temperature and time steps")),
        (t("Entradas", "Inputs"), t("Temperatura, nível e fluxo de água", "Temperature, water level and water flow")),
        (t("Saídas", "Outputs"), t("Aquecimento e válvula de água", "Heating and water valve")),
        (t("Processador", "Processor"), "ATmega2561"),
        (t("Projeto aberto", "Open design"), t("Programa, placa, gabinete e protocolo no GitHub, sob a licença GPL 3", "Firmware, board, enclosure and protocol on GitHub, under the GPL 3 licence"))),
        actions=f'<a class="button quiet" href="{GITHUB}ENSABrew-100A">{t("Projeto no GitHub", "Project on GitHub")}</a>')


def ensamed(t, root):
    """Página de comparação: os dois modelos lado a lado."""
    items = {item[0]: item for item in CATALOG}
    pair = ("ensamed-200s", "ensamed-200a")
    rows = (
        (t("Setores", "Sectors"), "16", "16"),
        (t("Rede", "Network"), "Wi-Fi", t("Cabo de rede (Ethernet)", "Network cable (Ethernet)")),
        (t("Onde se acompanha", "Where to follow it"), t("Celular ou computador, no navegador", "Phone or computer, in the browser"), t("Visor do painel e programa no computador", "Panel display and computer program")),
        (t("Configuração", "Settings"), t("Páginas do próprio aparelho", "Pages served by the unit itself"), t("Teclado do painel ou programa", "Panel keypad or program")),
        (t("Croqui do posto", "Station sketch"), t("No próprio aparelho", "In the unit itself"), t("No programa", "In the program")),
        (t("Cabo rompido", "Broken cable"), t("Avisa, com o sensor no modo analógico", "Reported, with the sensor in analogue mode"), t("Avisa", "Reported")),
        (t("Programa no computador", "Computer program"), t("Opcional", "Optional"), "Windows, Linux"),
        (t("Alimentação", "Power supply"), t("9 a 12 V", "9 to 12 V"), t("110 ou 220 V", "110 or 220 V")),
        (t("Sensor", "Sensor"), "ENSASen-200A", "ENSASen-200A"))
    table = "".join(f'<tr><th scope="row">{name}</th><td>{s}</td><td>{a}</td></tr>' for name, s, a in rows)
    heads = "".join(f'<th scope="col"><a href="{page}.html">{card_image(t, root, page, "")}{items[page][1]}</a></th>' for page in pair)
    links = "".join(f'<td><a class="button" href="{page}.html">{t("Ver detalhes", "See details")}</a><a class="more" href="{store_link(page)}">{t("Na loja", "In the shop")}</a></td>' for page in pair)
    choose = (
        (t("Escolha o 200S", "Choose the 200S"), t("Se o posto tem Wi-Fi e a equipe quer ver tudo no celular, sem instalar nada.", "If the station has Wi-Fi and the team wants to see everything on the phone, with nothing to install.")),
        (t("Escolha o 200A", "Choose the 200A"), t("Se o posto prefere um painel na parede, com teclado, cabo de rede e um computador na sala.", "If the station prefers a panel on the wall, with a keypad, a network cable and a computer in the office.")),
        (t("Nos dois", "Both"), t("O alarme toca no local mesmo sem rede, sem computador e sem internet.", "The alarm sounds on site even with no network, no computer and no internet.")))
    return f"""<section class="head"><p class="tag">{t('postos de combustível', 'fuel stations')}</p><h1>{t('ENSAMed: 200S ou 200A?', 'ENSAMed: 200S or 200A?')}</h1>
<p class="lead">{t('Os dois vigiam 16 setores e tocam o alarme no local. Muda a forma de acompanhar: pelo celular ou por um painel com teclado.', 'Both watch 16 sectors and sound the alarm on site. What changes is how you follow it: on the phone, or on a panel with a keypad.')}</p></section>
<section aria-labelledby="compare"><h2 id="compare">{t('Lado a lado', 'Side by side')}</h2>
<div class="scroll" tabindex="0" role="region" aria-labelledby="compare"><table class="compare"><thead><tr><td></td>{heads}</tr></thead><tbody>{table}<tr class="links"><td></td>{links}</tr></tbody></table></div></section>
<section aria-labelledby="choose"><h2 id="choose">{t('Como escolher', 'How to choose')}</h2>{cards(choose, "phone screen bell")}</section>
<section aria-labelledby="sensor"><h2 id="sensor">{t('O sensor', 'The sensor')}</h2>{tiles(t, root, [items["ensasen-200a"]])}</section>
{contact(t, "ENSAMed")}"""


def ensamed_200s(t, root):
    functions = (
        (t("Alarme no local", "Alarm on site"), t("Som, luz e o nome do setor no display. Funciona sem rede e sem internet.", "Sound, light and the name of the sector on the display. It works with no network and no internet.")),
        (t("Acompanhamento no celular", "Follow it on the phone"), t("O aparelho serve as próprias páginas. Basta abrir o navegador, sem instalar aplicativo.", "The unit serves its own pages. Just open the browser, with no app to install.")),
        (t("Cabo rompido", "Broken cable"), t("Com o sensor no modo analógico, a falta do cabo é avisada à parte do vazamento.", "With the sensor in analogue mode, a missing cable is reported apart from a leak.")),
        (t("Registros por sensor", "Records per sensor"), t("As três últimas ocorrências de cada sensor, com início, reconhecimento e fim.", "The last three occurrences of each sensor, with start, acknowledgement and end.")),
        (t("Histórico e relatório", "History and report"), t("Cada evento fica no aparelho com data e hora. O relatório sai pelo navegador.", "Each event stays in the unit with date and time. The report comes out through the browser.")),
        (t("Servidores", "Servers"), t("Envia os eventos por MQTT e guarda os que não saíram para quando a rede voltar.", "Sends the events over MQTT and keeps the unsent ones until the network returns.")))
    screens = '<div class="phones">' + "".join(f'<figure><img src="{root}assets/{file}" width="540" height="1052" alt="{text}" loading="lazy"><figcaption>{text}</figcaption></figure>' for file, text in (
        ("ensamed-200s-menu.webp", t("Menu do aparelho", "Menu of the unit")),
        ("ensamed-200s-monitor.webp", t("Os 16 setores, um em alarme", "The 16 sectors, one in alarm")))) + "</div>"
    return sheet(t, root, "ensamed-200s", t("Monitor de vazamentos para postos de combustível, com Wi-Fi. Vigia 16 setores, toca o alarme no local e mostra tudo no celular.",
                                            "Leak monitor for fuel stations, with Wi-Fi. It watches 16 sectors, sounds the alarm on site and shows everything on the phone."), (
        (t("Croqui do posto", "Station sketch"), intro(t("O desenho do posto mostra cada sensor na cor do estado atual. Em alarme, a página diz qual sensor é e onde ele fica.",
                                                         "The drawing of the station shows each sensor in the colour of its present state. In an alarm, the page tells which sensor it is and where it is.")) + gallery(root, (
            ("ensamed-200s-sketch.webp", 1400, 1023, t("Página do próprio aparelho, com um posto inventado e um alarme na bomba 2", "Page of the unit itself, with a made-up station and an alarm at pump 2 (in Portuguese)")),))),
        (t("Telas no celular", "Phone screens"), screens + intro(t("Telas reais do aparelho, com nomes e estados inventados.", "Real screens of the unit, with made-up names and states. They are in Portuguese."))),
        (t("O que ele faz", "What it does"), cards(functions, "bell phone cable list save wifi")
         + warning(t("O monitoramento não substitui as inspeções e a manutenção do posto.", "Monitoring does not replace the inspections and maintenance of the station."))),
        (t("Instalação", "Installation"), steps((
            (t("Ligar os sensores", "Connect the sensors"), t("Dois fios por sensor, sem polaridade. São quatro bornes, com quatro sensores em cada um.", "Two wires per sensor, with no polarity. There are four connectors, with four sensors each.")),
            (t("Entrar no Wi-Fi do aparelho", "Join the unit's Wi-Fi"), t("O ENSAMed-200S abre a própria rede. O nome dela aparece no display.", "ENSAMed-200S opens its own network. Its name is shown on the display.")),
            (t("Dar nome aos setores", "Name the sectors"), t("Tanque, interstício, bomba, filtro ou sump, no navegador.", "Tank, interstice, pump, filter or sump, in the browser.")),
            (t("Montar o croqui", "Build the sketch"), t("O aparelho desenha o posto a partir dos setores; você só ajusta.", "The unit draws the station from the sectors; you only adjust it.")))))),
        ((t("Setores", "Sectors"), t("16, em quatro bornes de encaixe", "16, on four plug-in connectors")),
        (t("Processador", "Processor"), "ESP32"),
        (t("Leitura dos sensores", "Sensor reading"), t("12 bits, no modo digital ou analógico", "12 bits, in digital or analogue mode")),
        (t("Alarme", "Alarm"), t("Som, luz e nome do setor no display", "Sound, light and name of the sector on the display")),
        (t("Rede", "Network"), t("Wi-Fi, com páginas próprias e MQTT", "Wi-Fi, with its own pages and MQTT")),
        (t("Alimentação", "Power supply"), t("9 a 12 V em corrente contínua, sem polaridade; 3 W", "9 to 12 V DC, with no polarity; 3 W")),
        (t("Distância do sensor", "Distance to the sensor"), t("Até 80 m, com cabo blindado 2 x 22 AWG", "Up to 80 m, with 2 x 22 AWG shielded cable")),
        (t("Temperatura de operação", "Operating temperature"), t("0 a 40 °C", "0 to 40 °C")),
        (t("Sensor", "Sensor"), '<a href="ensasen-200a.html">ENSASen-200A</a>')),
        actions=f'<a class="button quiet" href="ensamed.html">{t("Comparar com o 200A", "Compare with the 200A")}</a>')


def ensamed_200a(t, root):
    functions = (
        (t("Alarme no local", "Alarm on site"), t("O painel toca e mostra o setor. A tecla ESC silencia na hora; um novo setor em alarme volta a tocar.", "The panel sounds and shows the sector. The ESC key silences it right away; a new sector in alarm sounds again.")),
        (t("Cabo rompido", "Broken cable"), t("A falta do sensor aparece à parte do alarme de vazamento.", "A missing sensor is shown apart from the leak alarm.")),
        (t("Até 9.300 eventos", "Up to 9,300 events"), t("Ficam no painel com setor, data e hora. Sem conexão, esperam e são enviados depois.", "Kept in the panel with sector, date and time. With no connection they wait and are sent later.")),
        (t("Tudo pelo teclado", "Everything on the keypad"), t("Setores, tempos, rede e senhas se ajustam no próprio painel.", "Sectors, times, network and passwords are set on the panel itself.")))
    program = (
        (t("Os 16 setores na tela", "The 16 sectors on screen"), t("O alarme aparece em todas as telas do programa, com som.", "The alarm appears on every screen of the program, with sound.")),
        (t("Croqui do posto", "Station sketch"), t("Mostra onde está o sensor em alarme. Também sai em PDF.", "It shows where the sensor in alarm is. It can also be saved as PDF.")),
        (t("Relatórios", "Reports"), t("Histórico por período, setor e tipo de evento, em PDF.", "History by period, sector and event type, in PDF.")))
    return sheet(t, root, "ensamed-200a", t("Painel de monitoramento de vazamentos para postos de combustível, com visor, teclado e cabo de rede. Vigia 16 setores sozinho, dia e noite.",
                                            "Leak monitoring panel for fuel stations, with display, keypad and network cable. It watches 16 sectors by itself, day and night."), (
        (t("O painel", "The panel"), cards(functions, "bell cable save list") + gallery(root, (
            ("ensamed-200a-display.webp", 1200, 750, t("Visor e luzes de estado", "Display and status lights")),
            ("ensamed-200a.webp", 1040, 585, t("Painel com os conectores à mostra", "Panel with the connectors in view"))))
         + warning(t("O monitoramento não substitui as inspeções e a manutenção do posto.", "Monitoring does not replace the inspections and maintenance of the station."))),
        (t("O programa no computador", "The computer program"), cards(program, "screen map chart") + gallery(root, (
            ("ensamed-200a-monitor.webp", 990, 661, t("Setor 3 em alarme", "Sector 3 in alarm (in Portuguese)")),
            ("ensamed-200a-history.webp", 990, 661, t("Histórico de eventos", "Event history (in Portuguese)"))))
         + intro(t("Telas reais, com um painel simulado.", "Real screens, with a simulated panel.")))),
        ((t("Setores", "Sectors"), t("16 entradas analógicas", "16 analogue inputs")),
        (t("Operação", "Operation"), t("Visor e teclado de 20 teclas", "Display and 20-key keypad")),
        (t("Registro", "Record"), t("Até 9.300 eventos, com setor, data e hora", "Up to 9,300 events, with sector, date and time")),
        (t("Rede", "Network"), "Ethernet, TCP/IP"),
        (t("Programa", "Program"), t("Windows e Linux", "Windows and Linux")),
        (t("Alimentação", "Power supply"), t("110 ou 220 V; 3,25 W", "110 or 220 V; 3.25 W")),
        (t("Distância do sensor", "Distance to the sensor"), t("Até 80 m, com cabo blindado 2 x 22 AWG", "Up to 80 m, with 2 x 22 AWG shielded cable")),
        (t("Temperatura de operação", "Operating temperature"), t("10 a 55 °C", "10 to 55 °C")),
        (t("Medidas", "Size"), "300 x 255 x 100 mm"),
        (t("Sensor", "Sensor"), '<a href="ensasen-200a.html">ENSASen-200A</a>')),
        actions=f'<a class="button quiet" href="ensamed.html">{t("Comparar com o 200S", "Compare with the 200S")}</a>')


def ensasen(t, root):
    functions = (
        (t("Boia", "Float"), t("O líquido entra pela base, levanta a boia e muda o contato.", "Liquid enters at the base, lifts the float and changes the contact.")),
        (t("Feito para combustível", "Made for fuel"), t("Boia e haste em polipropileno, que resiste a gasolina, etanol e diesel.", "Float and stem in polypropylene, which withstands petrol, ethanol and diesel.")),
        (t("Fica no lugar", "It stays in place"), t("O corpo de alumínio dá peso e estabilidade ao sensor.", "The aluminium body gives the sensor weight and stability.")))
    return sheet(t, root, "ensasen-200a", t("Sensor que avisa quando há líquido onde não deveria: no sump da bomba ou no interstício do tanque.",
                                            "A sensor that tells when there is liquid where there should be none: in the pump sump or in the tank interstice."), (
        (t("Como funciona", "How it works"), cards(functions, "drop pump shield")
         + warning(t("Os dois furos do corpo, na base e no topo, precisam ficar livres para o sensor funcionar.", "The two holes in the body, at the base and at the top, must stay clear for the sensor to work."))),
        (t("Medidas", "Size"), gallery(root, (("ensasen-size.webp", 579, 333, t("Corpo e boia, em milímetros", "Body and float, in millimetres")),))),
        (t("Com qual equipamento", "Which unit it works with"), tiles(t, root, [item for item in CATALOG if item[0] in ("ensamed-200s", "ensamed-200a")]))),
        ((t("Contato", "Contact"), t("Normalmente aberto, reversível para fechado", "Normally open, reversible to closed")),
        (t("Corpo", "Body"), t("Alumínio, 82 mm de altura e 42 mm de diâmetro", "Aluminium, 82 mm high and 42 mm in diameter")),
        (t("Boia", "Float"), t("Polipropileno, 28 mm de diâmetro e 23 mm de altura", "Polypropylene, 28 mm in diameter and 23 mm high")),
        (t("Densidade mínima do líquido", "Minimum liquid density"), t("0,70", "0.70")),
        (t("Pressão máxima", "Maximum pressure"), "2 bar"),
        (t("Temperatura máxima", "Maximum temperature"), "80 °C"),
        (t("Cabo", "Cable"), t("5 m, 2 x 0,5 mm²", "5 m, 2 x 0.5 mm²")),
        (t("Vedação", "Seal"), "NBR"),
        (t("Proteção", "Protection"), "IP66")))


def ensacontroller(t, root):
    functions = (
        (t("Quatro leitores", "Four readers"), t("Leitores de proximidade ou antenas de veículo, no padrão Wiegand de 26 bits.", "Proximity readers or vehicle antennas, with the 26-bit Wiegand standard.")),
        (t("Oito saídas", "Eight outputs"), t("Relés de 250 V e 5 A para portas, portões e cancelas.", "250 V, 5 A relays for doors, gates and barriers.")),
        (t("Cadastro no navegador", "Registration in the browser"), t("Moradores, TAGs, controles e horários de acesso.", "Residents, tags, remotes and access times.")),
        (t("Regras de passagem", "Passage rules"), t("Uma porta só abre depois que a outra fecha, com permissão por pessoa e horário.", "One door only opens after the other closes, with permission by person and time.")),
        (t("Alarme de incêndio", "Fire alarm"), t("Uma entrada própria recebe o sinal da central de incêndio.", "A dedicated input takes the signal from the fire alarm panel.")),
        (t("Outros sistemas", "Other systems"), t("Uma API leva os dados a sistemas de gestão.", "An API takes the data to management systems.")))
    return sheet(t, root, "ensacontroller-100a", t("Controle de acesso para condomínios, estacionamentos e empresas. Lê a TAG, confere a permissão e abre a porta, o portão ou a cancela.",
                                                   "Access control for condominiums, car parks and companies. It reads the tag, checks the permission and opens the door, gate or barrier."), (
        (t("O que ele faz", "What it does"), cards(functions, "wifi relay list door bell gear")),
        (t("Por dentro", "Inside"), gallery(root, (("ensacontroller-board.webp", 497, 336, t("Placa com os relés e os bornes de encaixe", "Board with the relays and the plug-in terminals")),)))),
        ((t("Leitores", "Readers"), t("Quatro, Wiegand de 26 bits", "Four, 26-bit Wiegand")),
        (t("Botoeiras", "Push buttons"), t("Quatro entradas", "Four inputs")),
        (t("Contatos e fotocélulas", "Contacts and photocells"), t("Quatro entradas de contato seco", "Four dry contact inputs")),
        (t("Incêndio", "Fire"), t("Uma entrada", "One input")),
        (t("Saídas", "Outputs"), t("Oito relés, 250 V e 5 A", "Eight relays, 250 V and 5 A")),
        (t("Isolamento", "Isolation"), t("Em todas as entradas e saídas", "On every input and output")),
        (t("Rede", "Network"), "Ethernet, TCP/IP"),
        (t("Alimentação", "Power supply"), t("12 V em corrente contínua; 4,2 W", "12 V DC; 4.2 W")),
        (t("Temperatura de operação", "Operating temperature"), t("10 a 55 °C", "10 to 55 °C"))))


def ensamodio(t, root):
    uses = (
        (t("Bombas", "Pumps"), t("Liga e desliga à distância e avisa quando a bomba falha.", "Switches on and off remotely and warns when the pump fails.")),
        (t("Caixas d’água", "Water tanks"), t("Acompanha o nível e avisa antes de faltar ou transbordar.", "Follows the level and warns before it runs out or overflows.")),
        (t("Portas e portões", "Doors and gates"), t("Mostra o que está aberto e aciona de longe.", "Shows what is open and operates it from afar.")),
        (t("Energia", "Power"), t("Vigia a rede elétrica e a bateria.", "Watches the mains and the battery.")))
    return sheet(t, root, "ensamodio-100a", t("Módulo que lê sensores e contatos e aciona cargas à distância. Serve para bombas, reservatórios, portões e painéis.",
                                              "Module that reads sensors and contacts and switches loads remotely. For pumps, tanks, gates and panels."), (
        (t("Onde se usa", "Where to use it"), cards(uses, "pump drop door power")),
        (t("Ligações", "Connections"), gallery(root, (
            ("ensamodio-side-a.webp", 500, 259, t("Entradas digitais e saídas", "Digital inputs and outputs")),
            ("ensamodio-back.webp", 500, 380, t("Rede, antena e bornes de apoio", "Network, antenna and auxiliary terminals")))))),
        ((t("Entradas digitais", "Digital inputs"), "14"),
        (t("Entradas analógicas", "Analogue inputs"), t("Duas, para nível, temperatura ou tensão", "Two, for level, temperature or voltage")),
        (t("Saídas digitais", "Digital outputs"), t("Cinco", "Five")),
        (t("Energia", "Power"), t("Uma entrada para a rede elétrica e uma para a bateria", "One input for the mains and one for the battery")),
        (t("Integração", "Integration"), t("Sistema web da ENSA ou API", "ENSA web system or API"))))


def ensaprotect(t, root):
    functions = (
        (t("Isolamento", "Isolation"), t("O sinal passa por luz: não há ligação elétrica entre o campo e o controlador.", "The signal passes as light: there is no electrical connection between the field and the controller.")),
        (t("Surtos", "Surges"), t("Cada canal tem um protetor contra picos de tensão.", "Each channel has a protector against voltage spikes.")),
        (t("Excesso de corrente", "Overcurrent"), t("Um fusível que se rearma sozinho protege cada entrada.", "A self-resetting fuse protects each input.")),
        (t("Níveis diferentes", "Different levels"), t("Liga um sensor de 24 V a um microcontrolador de 5 V.", "Connects a 24 V sensor to a 5 V microcontroller.")))
    return sheet(t, root, "ensaprotect-100b", t("Barreira com oito canais entre os sensores de campo e o controlador. Separa a fiação externa da entrada do controlador.",
                                                "Barrier with eight channels between the field sensors and the controller. It separates the outside wiring from the controller input."), (
        (t("Como protege", "How it protects"), cards(functions, "offline pulse shield relay")),
        (t("Ligação", "Wiring"), gallery(root, (
            ("ensaprotect-wiring.webp", 599, 401, t("Sensores de um lado, controlador do outro", "Sensors on one side, controller on the other (labels in Portuguese)")),
            ("ensaprotect-open.webp", 668, 378, t("Por dentro: um circuito igual para cada canal", "Inside: the same circuit for each channel")))))),
        ((t("Canais", "Channels"), t("Oito, isolados um a um", "Eight, individually isolated")),
        (t("Lado do sensor", "Sensor side"), t("3,6 a 24 V em corrente contínua", "3.6 to 24 V DC")),
        (t("Lado do controlador", "Controller side"), t("5 V em corrente contínua", "5 V DC")),
        (t("Proteção", "Protection"), t("Contra surto (TVS) e corrente (PTC rearmável), por canal", "Against surge (TVS) and overcurrent (resettable PTC), per channel")),
        (t("Sinais", "Signals"), t("Converte PNP ou NPN em NPN", "Converts PNP or NPN to NPN")),
        (t("Indicação", "Indication"), t("Uma luz para a alimentação de cada lado", "One light for the power supply of each side")),
        (t("Medidas", "Size"), "138 x 92 x 40 mm")))


def ensacoin(t, root):
    functions = (
        (t("Dois serviços", "Two services"), t("Uma só máquina comanda dois equipamentos, como a bomba de ar e o aspirador.", "One machine controls two pieces of equipment, such as the air pump and the vacuum cleaner.")),
        (t("Por tempo ou por litros", "By time or by litres"), t("Cada serviço é liberado por tempo ou por volume, medido por um sensor de fluxo.", "Each service is released by time or by volume, measured by a flow sensor.")),
        (t("Preço ajustável", "Adjustable price"), t("O dono define quantas moedas a máquina cobra.", "The owner sets how many coins the machine charges.")),
        (t("Registro das moedas", "Coin record"), t("Cada moeda é registrada com data e hora na memória da máquina e pode ser enviada a um servidor.", "Each coin is recorded with date and time in the machine's memory and can be sent to a server.")),
        (t("Sem internet", "No internet"), t("A venda continua no local quando o servidor está fora do ar.", "Sales go on at the machine when the server is down.")))
    return sheet(t, root, "ensacoin-100a", t("Comando por moedas para serviços de autoatendimento, como ar para pneus e aspirador. O cliente põe a moeda e a máquina libera o serviço.",
                                       "Coin control for self-service equipment such as tyre air and vacuum cleaners. The customer inserts a coin and the machine releases the service."), (
        (t("Como se usa", "How to use it"), steps((
            (t("Pôr a moeda", "Insert the coin"), t("O visor mostra o valor pedido.", "The display shows the amount.")),
            (t("Escolher", "Choose"), t("O botão Opção alterna entre pneu e aspirador.", "The Opção button switches between tyre air and vacuum cleaner.")),
            (t("Confirmar", "Confirm"), t("O botão Confirma libera o serviço.", "The Confirma button releases the service."))))),
        (t("O que a máquina faz", "What the machine does"), cards(functions, "two drop coin save offline")),
        (t("Frente e medidas", "Front and size"), gallery(root, (
            ("ensacoin-front.webp", 275, 490, t("Frente, com visor, botões e moedeiro", "Front, with display, buttons and coin acceptor")),
            ("ensacoin-size.webp", 453, 520, t("122 mm de largura, 252 mm de altura e 262 mm de profundidade", "122 mm wide, 252 mm high and 262 mm deep"))))),
        (t("Versão para água", "Version for water"), intro(t("Versão para fontanários. A máquina converte o valor das moedas em litros, abre a válvula e mede a água entregue.",
                                    "Version for public water points. The machine converts the value of the coins into litres, opens the valve and measures the water delivered."))),
        (t("Configuração no local", "Set up on site"), intro(t("O ENSACoinConfiguration, para Windows e Android, conecta-se ao Wi-Fi da máquina para ajustar preço, data e hora e acompanhar o que ela responde.",
                                    "ENSACoinConfiguration, for Windows and Android, connects to the machine's Wi-Fi to set the price, date and time and to follow what it answers.")))),
        ((t("Serviços", "Services"), t("Dois por máquina", "Two per machine")),
        (t("Medidas", "Size"), "122 x 252 x 262 mm"),
        (t("Cobrança", "Charging"), t("Por tempo ou por volume, com preço ajustável", "By time or by volume, with adjustable price")),
        (t("Registro", "Record"), t("Na memória da máquina, com data e hora", "In the machine's memory, with date and time")),
        (t("Rede", "Network"), t("Opcional: a venda não depende do servidor", "Optional: sales do not depend on the server")),
        (t("Configurador", "Set-up program"), t("Windows e Android", "Windows and Android"))))


def ensamilk(t, root):
    functions = (
        (t("Duas saídas", "Two outlets"), t("As duas saídas de leite são configuradas em separado.", "The two milk outlets are set up separately.")),
        (t("Medida em litros", "Measured in litres"), t("Um sensor de fluxo conta o volume e a válvula fecha na quantidade liberada.", "A flow sensor counts the volume and the valve closes at the amount released.")),
        (t("Ajuste da medida", "Measurement setting"), t("A calibração compara o volume contado com o de um recipiente medido.", "Calibration compares the volume counted with that of a measured container.")),
        (t("Registro das vendas", "Sales record"), t("Cada venda fica na memória do equipamento, com data e hora, e pode ser enviada a um servidor pelo Wi-Fi.", "Each sale stays in the unit's memory, with date and time, and can be sent to a server over Wi-Fi.")))
    return sheet(t, root, "ensamilk-200a", t("Controlador para a venda de leite por volume. Recebe as moedas, abre a válvula e conta os litros.",
                                       "Controller for selling milk by volume. It takes the coins, opens the valve and counts the litres."), (
        (t("O que o equipamento faz", "What the unit does"), cards(functions, "two drop gear save")),
        (t("A placa", "The board"), gallery(root, (
            ("ensaino-200a-photo.webp", 643, 576, t("Placa PCU-IOT-200A, usada no ENSAMilk-200A", "PCU-IOT-200A board, used in ENSAMilk-200A")),))),
        (t("Operação no local", "Working on site"), intro(t("O equipamento tem visor e teclado para a configuração e continua vendendo sem o servidor. Ele também aceita o ENSACoinConfiguration, o mesmo configurador do ENSACoin.",
                                    "The unit has a display and keypad for its settings and keeps selling without the server. It also works with ENSACoinConfiguration, the same tool used for ENSACoin.")))),
        ((t("Saídas", "Outlets"), t("Duas, configuradas em separado", "Two, set up separately")),
        (t("Medição", "Measurement"), t("Sensor de fluxo, com calibração", "Flow sensor, with calibration")),
        (t("Pagamento", "Payment"), t("Moedas", "Coins")),
        (t("Operação", "Operation"), t("Visor e teclado", "Display and keypad")),
        (t("Registro", "Record"), t("Na memória do equipamento; envio opcional pelo Wi-Fi", "In the unit's memory; optional sending over Wi-Fi"))))


def ensaflux(t, root):
    inputs = (
        (t("Pulsos", "Pulses"), t("Sete setores para medidores e contatos, lidos pelo ENSAPulse-100A.", "Seven sectors for meters and contacts, read by the ENSAPulse-100A.")),
        (t("Nível de água", "Water level"), t("Um sonar mede a distância até a água do tanque e avisa quando o nível passa do limite.", "A sonar measures the distance to the water in the tank and warns when the level goes past the limit.")),
        (t("Temperatura", "Temperature"), t("Dois termistores e um termopar, com limite de alarme.", "Two thermistors and one thermocouple, with an alarm limit.")),
        (t("Bateria", "Battery"), t("A carga da bateria é acompanhada junto com as medidas.", "The battery charge is followed along with the measurements.")))
    return sheet(t, root, "ensaflux-100a", t("Coletor de medidas com Wi-Fi. Reúne consumo, nível de água e temperatura e envia tudo a um servidor.",
                                       "Measurement collector with Wi-Fi. It gathers consumption, water level and temperature and sends everything to a server."), (
        (t("O que ele mede", "What it measures"), cards(inputs, "pulse drop heat battery")),
        (t("Conexões", "Connections"), gallery(root, (
            ("ensaflux-parts.webp", 891, 737, t("Onde se liga cada sensor, a bateria e a alimentação", "Where each sensor, the battery and the power supply connect (labels in Portuguese)")),))),
        (t("Quando a rede cai", "When the network fails"), intro(t("As medidas vão para um cartão de memória, com data e hora, e são enviadas quando a conexão volta.",
                                    "The measurements go to a memory card, with date and time, and are sent when the connection returns."))),
        (t("Configuração no local", "Set up on site"), intro(t("O aparelho abre a sua própria rede Wi-Fi e uma página de configuração. Não precisa de internet nem de aplicativo.",
                                    "The unit opens its own Wi-Fi network and a settings page. It needs no internet and no app.")))),
        ((t("Pulsos", "Pulses"), t("Sete setores, com o ENSAPulse-100A", "Seven sectors, with the ENSAPulse-100A")),
        (t("Nível", "Level"), t("Sonar", "Sonar")),
        (t("Temperatura", "Temperature"), t("Dois termistores NTC e um termopar tipo K", "Two NTC thermistors and one type K thermocouple")),
        (t("Energia", "Power"), t("5 V, com entradas para bateria de lítio de 3,7 V e painel solar de 5 V", "5 V, with inputs for a 3.7 V lithium battery and a 5 V solar panel")),
        (t("Rede", "Network"), t("Wi-Fi", "Wi-Fi")),
        (t("Sem rede", "With no network"), t("Cartão de memória, com data e hora", "Memory card, with date and time")),
        (t("Configuração", "Settings"), t("Página do próprio aparelho", "Page served by the unit itself"))))


def ensapulse(t, root):
    functions = (
        (t("Contagem", "Counting"), t("Soma os pulsos de cada entrada e guarda o total na memória, que não se apaga sem energia.", "Adds up the pulses of each input and keeps the total in memory that is not lost without power.")),
        (t("Abertura e fechamento", "Opening and closing"), t("Uma entrada também pode vigiar um contato e avisar quando ele abre ou fecha.", "An input can also watch a contact and report when it opens or closes.")),
        (t("Ajuste por entrada", "Setting per input"), t("Cada entrada tem o seu modo e os seus tempos.", "Each input has its own mode and times.")),
        (t("Envio confirmado", "Confirmed delivery"), t("Os pulsos só são dados como enviados depois da confirmação de quem recebe.", "Pulses only count as sent after the receiver confirms them.")))
    return sheet(t, root, "ensapulse-100a", t("Contador de pulsos digitais para medidores e sensores de vazão, com sete entradas independentes.",
                                        "Digital pulse counter for meters and flow sensors, with seven independent inputs."), (
        (t("O que ele faz", "What it does"), cards(functions, "count relay gear offline")),
        (t("Junto com o ENSAFlux", "Together with ENSAFlux"), intro(t('O ENSAPulse conta e o <a href="ensaflux-100a.html">ENSAFlux-100A</a> recebe os pulsos e os leva para a rede. A comunicação serial também permite ligá-lo a outros sistemas.',
                                    'ENSAPulse counts, and the <a href="ensaflux-100a.html">ENSAFlux-100A</a> receives the pulses and takes them to the network. Its serial link also allows connection to other systems.')))),
        ((t("Entradas", "Inputs"), t("Sete, independentes", "Seven, independent")),
        (t("Modos", "Modes"), t("Contagem de pulsos ou aviso de abertura e fechamento", "Pulse counting, or opening and closing reports")),
        (t("Memória", "Memory"), t("O total não se perde sem energia", "The total is kept without power")),
        (t("Comunicação", "Communication"), t("Serial, com confirmação", "Serial, with confirmation"))))


def ensabiofeedback(t, root):
    unit = (
        (t("Batimentos na tela", "Heartbeat on the display"), t("Um sensor óptico no dedo lê o pulso. O aparelho mostra a medida sozinho, sem computador.", "An optical sensor at the finger reads the pulse. The unit shows the measurement by itself, without a computer.")),
        (t("Variação dos batimentos", "Heart rate variability"), t("Calcula a frequência cardíaca e as medidas de variação HRV, RMSSD e pNN50.", "It calculates the heart rate and the variability measures HRV, RMSSD and pNN50.")),
        (t("Ligação por USB", "USB connection"), t("Envia as medidas ou o sinal bruto ao computador.", "It sends the measurements or the raw signal to the computer.")))
    game = (
        (t("Ritmo da respiração", "Breathing pace"), t("Um guia sobe ao inspirar e desce ao expirar, no tempo escolhido.", "A guide goes up to inhale and down to exhale, at the chosen pace.")),
        (t("Gráficos ao vivo", "Live charts"), t("As medidas e a coerência cardíaca aparecem durante a sessão.", "The measurements and the cardiac coherence are shown during the session.")),
        (t("Sessões guardadas", "Stored sessions"), t("O histórico fica no computador e pode ser exportado para planilha.", "The history stays on the computer and can be exported to a spreadsheet.")))
    return sheet(t, root, "ensabiofeedback-100a", t("Aparelho de biofeedback que mede os batimentos no dedo. No computador, um jogo responde aos batimentos e um guia marca a respiração.",
                                              "Biofeedback unit that measures the heartbeat at the finger. On the computer, a game responds to the heartbeat and a guide sets the breathing pace."), (
        (t("O aparelho", "The unit"), cards(unit, "heart wave cable") + gallery(root, (
            ("ensabiofeedback-unit.webp", 1200, 710, t("Com o sensor de pulso e o cabo USB", "With the pulse sensor and the USB cable")),))),
        (t("O jogo", "The game"), cards(game, "breath chart save") + gallery(root, (
            ("ensabiofeedback-session.webp", 1400, 712, t("Tela do jogo, com sinal simulado", "Game screen, with a simulated signal (in Portuguese)")),)) + warning(t("O ENSABiofeedback não faz diagnóstico e não substitui o acompanhamento de um profissional de saúde.", "ENSABiofeedback makes no diagnosis and does not replace the care of a health professional.")))),
        ((t("Sensor", "Sensor"), t("Óptico, no dedo", "Optical, at the finger")),
        (t("Medidas", "Measurements"), t("Frequência cardíaca, HRV, RMSSD e pNN50", "Heart rate, HRV, RMSSD and pNN50")),
        (t("Operação", "Operation"), t("Display próprio; funciona sem computador", "Own display; works without a computer")),
        (t("Ligação", "Connection"), t("USB", "USB")),
        (t("Jogo", "Game"), t("Windows, sem internet", "Windows, with no internet"))))


def ensabrainzen(t, root):
    app = (
        (t("Ver o sinal", "See the signal"), t("Mostra o sinal, a qualidade do contato e as faixas alfa e beta.", "It shows the signal, the contact quality and the alpha and beta bands.")),
        (t("Avaliar e treinar", "Assess and train"), t("As sessões acompanham índices de atenção e relaxamento, com aviso visual, som e guia de respiração.", "The sessions follow attention and relaxation indexes, with a visual cue, sound and a breathing guide.")),
        (t("Guardar", "Keep"), t("O histórico e os relatórios ficam no aparelho de quem usa, sem servidor.", "The history and reports stay on the user's own device, with no server.")))
    screens = '<div class="phones">' + "".join(f'<figure><img src="{root}assets/ensabrainzen-{file}.webp" width="540" height="{height}" alt="{text}"><figcaption>{text}</figcaption></figure>' for file, height, text in (
        ("start", 945, t("Início: uso pessoal ou profissional", "Start: personal or professional use")),
        ("sensor", 945, t("Sinal, contato e faixas", "Signal, contact and bands")),
        ("train", 945, t("Treino com guia de respiração", "Training with a breathing guide")))) + "</div>"
    return sheet(t, root, "ensabrainzen-100a", t("Leitor de sinais de EEG com eletrodos, ligado ao computador por USB ou Bluetooth, com aplicativo próprio.",
                                           "EEG signal reader with electrodes, connected to the computer over USB or Bluetooth, with its own app."), (
        (t("O aplicativo", "The app"), cards(app, "wave breath save")
         + warning(t("Não é dispositivo médico e não faz diagnóstico. Atenção e relaxamento são índices próprios do BrainZen, sem validação clínica.",
                     "It is not a medical device and makes no diagnosis. Attention and relaxation are BrainZen's own indexes, with no clinical validation."))),
        (t("Faixa de cabeça", "Headband"), gallery(root, (
            ("ensabrainzen-headband.webp", 603, 367, t("Estudo em 3D da faixa que leva o leitor", "3D study of the headband that carries the reader")),))),
        (t("Telas do aplicativo", "App screens"), screens + intro(t("Os sinais destas telas são da simulação do próprio aplicativo. Não são de uma pessoa.", "The signals on these screens come from the app's own simulation. They are not from a person.")))),
        ((t("Sinal", "Signal"), t("EEG, com eletrodos", "EEG, with electrodes")),
        (t("Ligação", "Connection"), t("USB ou Bluetooth", "USB or Bluetooth")),
        (t("Aplicativo", "App"), t("Celular e computador", "Phone and computer")),
        (t("Dados", "Data"), t("Guardados só no aparelho de quem usa", "Kept only on the user's own device")),
        (t("Situação", "Status"), t("Em desenvolvimento", "Under development"))),
        note=t("Projeto em desenvolvimento. O aplicativo está na primeira versão.", "Project under development. The app is in its first version."))


def ensafield(t, root):
    functions = (
        (t("Protocolos", "Protocols"), t("Os parâmetros dos pulsos são montados na tela e salvos para uso posterior.", "Pulse parameters are set on the screen and saved for later use.")),
        (t("Um ou dois sentidos", "One or two directions"), t("Gera trens de pulsos monopolares ou bipolares.", "It generates monopolar or bipolar pulse trains.")),
        (t("Disparo pelo pedal", "Pedal trigger"), t("O operador dispara os pulsos com um pedal.", "The operator triggers the pulses with a pedal.")),
        (t("Resultados", "Results"), t("Cada execução fica registrada no histórico do equipamento.", "Each run is recorded in the history of the unit.")))
    return sheet(t, root, "ensafield-100a", t("Eletroporador: gera pulsos elétricos curtos, de alta tensão, com os parâmetros escolhidos em uma tela sensível ao toque.",
                                        "Electroporator: it generates short, high-voltage electric pulses, with the parameters chosen on a touch screen."), (
        (t("O que ele faz", "What it does"), cards(functions, "list pulse pedal chart")
         + warning(t("O equipamento trabalha com alta tensão e se destina a pessoas treinadas.", "The unit works with high voltage and is intended for trained people."))),
        (t("Painel frontal", "Front panel"), gallery(root, (
            ("ensafield-panel.webp", 1600, 592, t("Arte do painel, com o lugar da tela e dos conectores", "Panel artwork, with the screen and connector cut-outs")),)))),
        ((t("Pulsos", "Pulses"), t("Monopolares ou bipolares", "Monopolar or bipolar")),
        (t("Operação", "Operation"), t("Tela sensível ao toque", "Touch screen")),
        (t("Disparo", "Trigger"), t("Pedal", "Pedal")),
        (t("Registro", "Record"), t("Histórico no próprio equipamento", "History in the unit itself")),
        (t("Situação", "Status"), t("Em desenvolvimento", "Under development"))),
        note=t("Projeto em desenvolvimento.", "Project under development."))


def ensaino(t, root):
    boards = '<div class="boards">' + "".join(f"""<article><img src="{root}assets/{file}" width="{width}" height="{height}" alt="{t('Face de cima da placa', 'Top side of the board')} {name}">
<h3><a href="{GITHUB}{name}">{name}</a></h3><p>{text}</p></article>""" for name, file, width, height, text in (
        ("ENSAino-200A", "ensaino-200a.webp", 1600, 1488, t("Evolução da 100A, na versão 1.1, com cinco relés. Traz esquema, placa, lista de peças, arquivos de fabricação e a pinagem do microcontrolador.",
                           "Successor of the 100A, at version 1.1, with five relays. It includes schematic, layout, bill of materials, fabrication files and the microcontroller pinout.")),
        ("ENSAino-100A", "ensaino-100a.webp", 1600, 1498, t("A primeira placa da família, na versão 1.0, com dois relés. Traz esquema, placa, lista de peças e arquivos de fabricação.",
                           "The first board of the family, at version 1.0, with two relays. It includes schematic, layout, bill of materials and fabrication files.")))) + "</div>"
    parts = (
        (t("Processador", "Processor"), t("Microcontrolador ATmega2561 a 16 MHz.", "ATmega2561 microcontroller at 16 MHz.")),
        (t("Comunicação", "Communication"), t("Ethernet, RS-485, Bluetooth e rádio de 433 MHz.", "Ethernet, RS-485, Bluetooth and 433 MHz radio.")),
        (t("Entradas e saídas", "Inputs and outputs"), t("Entradas isoladas por optoacoplador e relés.", "Inputs isolated by optocouplers, and relays.")),
        (t("Na própria placa", "On the board itself"), t("Relógio com bateria, memória para dados, visor de duas linhas e teclas.", "Clock with battery, data memory, two-line display and keys.")))
    return sheet(t, root, "ensaino", t("Placas de desenvolvimento para automação, com rede, relés e visor. O projeto é aberto: dá para estudar, fabricar e modificar.",
                                 "Development boards for automation, with network, relays and display. The design is open: you can study it, build it and change it."), (
        (t("Duas placas", "Two boards"), boards + intro(t("Imagens desenhadas a partir dos arquivos de fabricação publicados.", "Images drawn from the published fabrication files."))),
        (t("Placa montada", "Assembled board"), intro(t("A ENSAino-100A é vendida montada na loja, com o nome ENSAIoT-100A. PCU-IOT-100A, escrito na placa, é o nome de projeto dela.",
                                        "The ENSAino-100A is sold assembled in the shop, under the name ENSAIoT-100A. PCU-IOT-100A, printed on the board, is its design name.")) + gallery(root, (
            ("ensaiot-100a.webp", 398, 464, t("ENSAIoT-100A ligada, com o cabo de rede", "ENSAIoT-100A switched on, with the network cable")),))),
        (t("O que há na placa", "What is on the board"), cards(parts, "chip wifi relay clock")),
        (t("Projeto aberto", "Open design"), intro(t("Os arquivos estão no GitHub, sob a licença GPL 3. Os repositórios trazem só o hardware, sem programa.",
                                    "The files are on GitHub, under the GPL 3 licence. The repositories hold the hardware only, with no firmware.")))),
        ((t("Processador", "Processor"), t("ATmega2561 a 16 MHz", "ATmega2561 at 16 MHz")),
        (t("Comunicação", "Communication"), t("Ethernet, RS-485, Bluetooth e rádio de 433 MHz", "Ethernet, RS-485, Bluetooth and 433 MHz radio")),
        (t("Relés", "Relays"), t("Dois na 100A e cinco na 200A", "Two on the 100A and five on the 200A")),
        (t("Entradas", "Inputs"), t("Isoladas por optoacoplador", "Isolated by optocouplers")),
        (t("Licença", "Licence"), t("GPL 3", "GPL 3"))))


PAGES = (
    Page("index", lambda t: t("ENSA Tecnologia: equipamentos eletrônicos", "ENSA Tecnologia: electronic equipment"),
         lambda t: t("Equipamentos eletrônicos projetados e feitos em Palhoça, SC.", "Electronic equipment designed and made in Palhoça, Brazil."), home, "ensamed-200s-set.webp"),
    Page("ensabrew-100a", lambda t: t("ENSABrew-100A: controlador para cerveja artesanal", "ENSABrew-100A: craft brewing controller"),
         lambda t: t("Controlador de brassagem e fervura que segue a receita, com até dez patamares.", "Mash and boil controller that follows the recipe, with up to ten steps."), ensabrew, "ensabrew-front.webp"),
    Page("ensamed", lambda t: t("ENSAMed-200S ou ENSAMed-200A: qual escolher", "ENSAMed-200S or ENSAMed-200A: which one to choose"),
         lambda t: t("Comparação dos dois modelos de monitoramento de vazamentos da ENSA para postos.", "Comparison of ENSA's two leak monitoring models for fuel stations."), ensamed, "ensamed-200s-set.webp"),
    Page("ensamed-200s", lambda t: t("ENSAMed-200S: vazamentos em postos, pelo Wi-Fi", "ENSAMed-200S: fuel station leak monitoring over Wi-Fi"),
         lambda t: t("Monitor de vazamentos com 16 setores, Wi-Fi e páginas próprias para o celular.", "Leak monitor with 16 sectors, Wi-Fi and its own pages for the phone."), ensamed_200s, "ensamed-200s-set.webp"),
    Page("ensamed-200a", lambda t: t("ENSAMed-200A: painel de vazamentos em postos", "ENSAMed-200A: fuel station leak panel"),
         lambda t: t("Painel de monitoramento de vazamentos com 16 setores, visor, teclado e cabo de rede.", "Leak monitoring panel with 16 sectors, display, keypad and network cable."), ensamed_200a, "ensamed-200a.webp"),
    Page("ensasen-200a", lambda t: t("ENSASen-200A: sensor de nível com boia", "ENSASen-200A: float level sensor"),
         lambda t: t("Sensor de nível de líquido para sump e interstício de tanque de combustível.", "Liquid level sensor for sumps and fuel tank interstices."), ensasen, "ensasen-200a.webp"),
    Page("ensacontroller-100a", lambda t: t("ENSAController-100A: controle de acesso", "ENSAController-100A: access control"),
         lambda t: t("Controle de acesso para condomínios, com quatro leitores e oito saídas de relé.", "Access control for condominiums, with four readers and eight relay outputs."), ensacontroller, "ensacontroller-100a.webp"),
    Page("ensamodio-100a", lambda t: t("ENSAModIO-100A: entradas e saídas à distância", "ENSAModIO-100A: remote inputs and outputs"),
         lambda t: t("Módulo que lê sensores e aciona cargas à distância.", "Module that reads sensors and switches loads remotely."), ensamodio, "ensamodio-100a.webp"),
    Page("ensaprotect-100b", lambda t: t("ENSAProtect-100B: oito canais isolados", "ENSAProtect-100B: eight isolated channels"),
         lambda t: t("Barreira com oito canais isolados por luz para proteger entradas de controladores.", "Barrier with eight optically isolated channels to protect controller inputs."), ensaprotect, "ensaprotect-100b.webp"),
    Page("ensacoin-100a", lambda t: t("ENSACoin-100A: comando por moedas", "ENSACoin-100A: coin control"),
         lambda t: t("Comando por moedas para ar de pneu, aspirador e venda de água por volume.", "Coin control for tyre air, vacuum cleaners and water sold by volume."), ensacoin, "ensacoin.webp"),
    Page("ensamilk-200a", lambda t: t("ENSAMilk-200A: venda de leite por volume", "ENSAMilk-200A: milk sold by volume"),
         lambda t: t("Controlador com duas saídas para a venda de leite por volume.", "Two-outlet controller for selling milk by volume."), ensamilk, "ensamilk.webp"),
    Page("ensaflux-100a", lambda t: t("ENSAFlux-100A: coletor de medidas com Wi-Fi", "ENSAFlux-100A: measurement collector with Wi-Fi"),
         lambda t: t("Reúne pulsos, nível de água e temperatura e envia a um servidor pelo Wi-Fi.", "Gathers pulses, water level and temperature and sends them to a server over Wi-Fi."), ensaflux, "ensaflux.webp"),
    Page("ensapulse-100a", lambda t: t("ENSAPulse-100A: contador de pulsos", "ENSAPulse-100A: pulse counter"),
         lambda t: t("Contador de pulsos digitais com sete entradas para medidores e sensores de vazão.", "Digital pulse counter with seven inputs for meters and flow sensors."), ensapulse, "ensapulse.webp"),
    Page("ensabiofeedback-100a", lambda t: t("ENSABiofeedback-100A: batimentos e respiração", "ENSABiofeedback-100A: heartbeat and breathing"),
         lambda t: t("Aparelho de biofeedback que mede os batimentos no dedo, com jogo de respiração para Windows.", "Biofeedback unit that measures the heartbeat at the finger, with a breathing game for Windows."), ensabiofeedback, "ensabiofeedback-unit.webp"),
    Page("ensabrainzen-100a", lambda t: t("ENSABrainZen-100A: leitor de EEG", "ENSABrainZen-100A: EEG reader"),
         lambda t: t("Leitor de sinais de EEG com aplicativo próprio. Projeto em desenvolvimento.", "EEG signal reader with its own app. Project under development."), ensabrainzen, "ensabrainzen-board.webp"),
    Page("ensafield-100a", lambda t: t("ENSAField-100A: eletroporador", "ENSAField-100A: electroporator"),
         lambda t: t("Eletroporador com tela sensível ao toque e protocolos salvos. Projeto em desenvolvimento.", "Electroporator with a touch screen and saved protocols. Project under development."), ensafield, "ensafield.webp"),
    Page("ensaino", lambda t: t("ENSAino: placas de desenvolvimento abertas", "ENSAino: open development boards"),
         lambda t: t("Placas ENSAino-100A e ENSAino-200A, com ATmega2561, rede e relés. Projeto aberto no GitHub.", "ENSAino-100A and ENSAino-200A boards, with ATmega2561, network and relays. Open design on GitHub."), ensaino, "ensaino-200a-photo.webp"),
)
