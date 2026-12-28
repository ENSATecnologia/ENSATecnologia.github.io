"""Textos do site da ENSA Tecnologia. Só entra produto autorizado pelo Jânio.

Nunca publicar aqui: senha, dado de cliente, defeito de segurança ou código de repositório privado.
"""
from collections import namedtuple

ADDRESS = "https://ensatecnologia.github.io/"
GITHUB = "https://github.com/ENSATecnologia/"
Page = namedtuple("Page", "name title description main image", defaults=[""])


def brand(root):
    return f'<img src="{root}assets/logo.webp" width="500" height="178" alt="ENSA Tecnologia">'


def tabs(t):
    return (("index", "index.html", t("Produtos", "Products")),
            ("ensaino", "ensaino.html", t("Placas abertas", "Open boards")),
            ("contact", "#contact", t("Contato", "Contact")))


# Página, nome, área de uso e resumo: a lista da página inicial e a de "Outros produtos".
CATALOG = (
    ("ensabrew-100a", "ENSABrew-100A", ("cerveja artesanal", "craft brewing"),
     ("Controlador para cerveja artesanal. Segue a receita sozinho, da brassagem à fervura, e pede o lúpulo na hora certa.",
      "Controller for craft brewing. It follows the recipe by itself, from mash to boil, and asks for the hops at the right time.")),
    ("ensamed", "ENSAMed", ("postos de combustível", "fuel stations"),
     ("Monitora vazamentos em 16 setores, com alarme no local e acompanhamento pelo computador ou pelo navegador.",
      "Leak monitoring in 16 sectors, with an alarm on site and follow-up from the computer or the browser.")),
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
    ("ensaino", "ENSAino", ("hardware aberto", "open hardware"),
     ("Placas de desenvolvimento 100A e 200A, com o projeto completo no GitHub.",
      "The 100A and 200A development boards, with the full design on GitHub.")),
)


def footer(t, root):
    return f"""<div><p class="foot-brand">ENSA Tecnologia</p>
<p>Rua José Salvador Diniz, 85, Ponte do Imaruim<br>Palhoça, SC, {t('Brasil', 'Brazil')}<br>CNPJ 80.443.245/0001-22</p></div>
<div><h2>{t('Contato', 'Contact')}</h2><ul><li><a href="tel:+554830171000">{t('(48) 3017-1000', '+55 48 3017-1000')}</a></li>
<li><a href="https://www.ensa.com.br">www.ensa.com.br</a></li><li><a href="https://github.com/ENSATecnologia">GitHub</a></li></ul></div>
<div><h2>{t('Este site', 'This site')}</h2>
<p>{t('Sem cookies, sem rastreadores e sem nada carregado de outros servidores.', 'No cookies, no trackers, nothing loaded from other servers.')}
{t('Fonte', 'Typeface')}: Red Hat, <a href="{root}assets/OFL.txt">SIL Open Font License</a>.</p></div>"""


def contact(t):
    return f"""<section aria-labelledby="contact"><h2 id="contact">{t('Fale com a ENSA', 'Talk to ENSA')}</h2>
<p class="phone"><a href="tel:+554830171000">{t('(48) 3017-1000', '+55 48 3017-1000')}</a></p>
<address>Rua José Salvador Diniz, 85, Ponte do Imaruim, Palhoça, SC, {t('Brasil', 'Brazil')}</address></section>"""


def listing(items):
    return "".join(f"<article><h3>{name}</h3><p>{text}</p></article>" for name, text in items)


def home(t, root):
    rows = "".join(f'<article><h3><a href="{page}.html">{name}</a></h3><p>{t(*text)}</p><span class="tag">{t(*area)}</span></article>'
                   for page, name, area, text in CATALOG[1:])
    return f"""<section class="head"><img class="big-logo" src="{root}assets/logo.webp" width="500" height="178" alt=""><h1>{t('Eletrônica feita em Palhoça', 'Electronics made in southern Brazil')}</h1>
<p class="lead">{t('A ENSA Tecnologia projeta equipamentos eletrônicos por inteiro: a placa, o programa, o gabinete e o protocolo.',
  'ENSA Tecnologia designs electronic equipment as a whole: the board, the firmware, the enclosure and the protocol.')}</p></section>
<section aria-labelledby="products"><h2 id="products">{t('Produtos', 'Products')}</h2>
<div class="product"><a href="ensabrew-100a.html"><img src="{root}assets/ensabrew-front.webp" width="1113" height="841" alt="{t('Controlador ENSABrew-100A: caixa cinza com painel verde, visor e teclas.', 'ENSABrew-100A controller: grey box with a green panel, display and keys.')}"></a>
<div><h3><a href="ensabrew-100a.html">ENSABrew-100A</a></h3>
<p>{t(*CATALOG[0][3])}</p></div></div>
<div class="rows">{rows}</div></section>
{contact(t)}"""


def sheet(t, page, lead, sections, note="", actions=""):
    """Página de produto: abertura, seções (título, conteúdo) e o fim comum a todas."""
    name = next(item[1] for item in CATALOG if item[0] == page)
    size = ' class="long"' if len(name) > 14 else ""
    note = f'\n<p class="note">{note}</p>' if note else ""
    body = "".join(f'<section aria-labelledby="part{n}"><h2 id="part{n}">{title}</h2>\n{text}</section>\n'
                   for n, (title, text) in enumerate(sections, 1))
    return f"""<section class="head"><h1{size}>{name}</h1>
<p class="lead">{lead}</p>{note}
<p class="actions"><a class="button" href="tel:+554830171000">{t('Ligar para a ENSA', 'Call ENSA')}</a>{actions}</p></section>
{body}{others(t, page)}
{contact(t)}"""


def others(t, page):
    links = " · ".join(f'<a href="{item[0]}.html">{item[1]}</a>' for item in CATALOG if item[0] != page)
    return f"""<section aria-labelledby="others"><h2 id="others">{t('Outros produtos', 'Other products')}</h2>
<p class="intro names">{links}</p></section>"""


def rows(items):
    return f'<div class="rows">{listing(items)}</div>'


def intro(text):
    return f'<p class="intro">{text}</p>'


def warning(text):
    return f'\n<p class="warning">{text}</p>'


def figure(root, file, width, height, alt, caption):
    return (f'<figure class="shot"><img src="{root}assets/{file}" width="{width}" height="{height}" alt="{alt}">'
            f'<figcaption>{caption}</figcaption></figure>')


def ensabrew(t, root):
    steps = (
        (t("Enchimento", "Filling"), t("Conta os litros pelo sensor de fluxo e fecha a água no volume pedido.", "Counts litres with the flow sensor and closes the water at the volume you asked for.")),
        (t("Brassagem", "Mash"), t("Até dez patamares, cada um com a sua temperatura e o seu tempo.", "Up to ten steps, each with its own temperature and time.")),
        (t("Fervura", "Boil"), t("Conta o tempo e avisa a cada adição de lúpulo.", "Keeps the time and calls for each hop addition.")),
        (t("Descanso", "Rest"), t("Marca o whirlpool e o descanso antes de resfriar.", "Times the whirlpool and the rest before chilling.")))
    guards = (
        (t("Sensor solto ou em curto", "Loose or shorted sensor"), t("O aquecimento desliga e o tempo da etapa para.", "Heating turns off and the step timer pauses.")),
        (t("Panela sem líquido", "Empty kettle"), t("Com o sensor de nível ligado, a resistência não fica acesa a seco.", "With the level sensor connected, the heater does not run dry.")),
        (t("Água que não chega", "Water that does not come"), t("Sem fluxo por 15 segundos, a válvula fecha e a tela avisa.", "After 15 seconds with no flow, the valve closes and the screen says so.")),
        (t("Queda de energia", "Power failure"), t("Na volta, a brassagem pode ser continuada pela receita.", "When power returns, the mash can be resumed from the recipe.")))
    return f"""<section class="head"><h1>ENSABrew-100A</h1>
<p class="lead">{t('O controlador que segue a receita da sua cerveja: enche, aquece, conta o tempo e chama você só quando precisa.',
  'The controller that follows your beer recipe: it fills, heats, keeps the time and calls you only when needed.')}</p>
<p class="actions"><a class="button" href="tel:+554830171000">{t('Ligar para a ENSA', 'Call ENSA')}</a>
<a class="button quiet" href="{GITHUB}ENSABrew-100A">{t('Projeto no GitHub', 'Project on GitHub')}</a></p></section>
<section aria-labelledby="unit"><h2 id="unit">{t('O equipamento', 'The unit')}</h2>
<div class="views"><img src="{root}assets/ensabrew-front.webp" width="1113" height="841" alt="{t('Frente: visor, seis teclas e quatro luzes.', 'Front: display, six keys and four lights.')}">
<img src="{root}assets/ensabrew-back.webp" width="1113" height="841" alt="{t('Traseira: conectores identificados para sensores e acionamentos.', 'Back: labelled connectors for sensors and outputs.')}"></div>
<p class="intro">{t('Imagens do projeto mecânico, versão 2.0. Funciona pelas teclas e pelo visor, sem internet.', 'Images from the mechanical design, version 2.0. It works from its keys and display, with no internet.')}</p></section>
<section aria-labelledby="steps"><h2 id="steps">{t('Do malte ao descanso', 'From malt to rest')}</h2><div class="rows">{listing(steps)}</div></section>
<section aria-labelledby="guards"><h2 id="guards">{t('Quando algo sai do previsto', 'When something goes wrong')}</h2><div class="rows">{listing(guards)}</div>
<p class="warning">{t('Estas proteções não substituem um termostato físico de segurança na instalação.', 'These protections do not replace a physical safety thermostat in the installation.')}</p></section>
<section aria-labelledby="open"><h2 id="open">{t('Projeto aberto', 'Open design')}</h2>
<p class="intro">{t('O programa, a placa, o gabinete e o protocolo estão no GitHub, sob a licença GPL 3.', 'The firmware, the board, the enclosure and the protocol are on GitHub, under the GPL 3 licence.')}</p></section>
{others(t, 'ensabrew-100a')}
{contact(t)}"""


def ensamed(t, root):
    models = (
        ("ENSAMed-200A", t("Painel com visor e teclado, ligado à rede. Vigia os setores sozinho, guarda os eventos e os envia ao programa do computador.",
                           "Panel with a display and keypad, connected to the network. It watches the sectors by itself, stores the events and sends them to the computer program.")),
        (t("Programa do 200A", "Program for the 200A"), t("Para Windows e Linux. Mostra os 16 setores, avisa o alarme em todas as telas, guarda o histórico e gera relatórios em PDF.",
                           "For Windows and Linux. It shows the 16 sectors, announces the alarm on every screen, keeps the history and produces PDF reports.")),
        ("ENSAMed-200S", t("Aparelho com display e Wi-Fi. O acompanhamento, o histórico e a configuração ficam em páginas do próprio aparelho, abertas no navegador.",
                           "Unit with a display and Wi-Fi. Monitoring, history and settings are pages of the unit itself, opened in the browser.")))
    functions = (
        (t("Alarme no local", "Alarm on site"), t("O equipamento toca quando um setor entra em alarme. O operador silencia o som na hora.", "The unit sounds when a sector goes into alarm. The operator can silence it right away.")),
        (t("Cabo rompido", "Broken cable"), t("A falta do sensor aparece como cabo rompido, separada do alarme de vazamento. No 200S, isso pede sensor analógico.", "A missing sensor is shown as a broken cable, apart from the leak alarm. On the 200S this requires an analogue sensor.")),
        (t("Histórico", "History"), t("Cada evento fica guardado com setor, data e hora.", "Each event is stored with its sector, date and time.")),
        (t("Croqui do posto", "Station sketch"), t("Um desenho do posto mostra onde está cada sensor, na cor do estado atual.", "A drawing of the station shows where each sensor is, in the colour of its present state.")))
    return sheet(t, "ensamed", t("Monitoramento de vazamentos para postos de combustível. São 16 setores vigiados, com alarme no local e histórico do que aconteceu.",
                                 "Leak monitoring for fuel stations. It watches 16 sectors, with an alarm on site and a history of what happened."), (
        (t("Dois modelos", "Two models"), rows(models)),
        (t("O que o ENSAMed faz", "What ENSAMed does"), rows(functions)
         + warning(t("O monitoramento não substitui as inspeções e a manutenção do posto.", "Monitoring does not replace the inspections and maintenance of the station.")))))


def ensacoin(t, root):
    functions = (
        (t("Dois serviços", "Two services"), t("Uma só máquina comanda dois equipamentos, como a bomba de ar e o aspirador.", "One machine controls two pieces of equipment, such as the air pump and the vacuum cleaner.")),
        (t("Por tempo ou por litros", "By time or by litres"), t("Cada serviço é liberado por tempo ou por volume, medido por um sensor de fluxo.", "Each service is released by time or by volume, measured by a flow sensor.")),
        (t("Preço ajustável", "Adjustable price"), t("O dono define quantas moedas a máquina cobra.", "The owner sets how many coins the machine charges.")),
        (t("Registro das moedas", "Coin record"), t("Cada moeda é registrada com data e hora na memória da máquina e pode ser enviada a um servidor.", "Each coin is recorded with date and time in the machine's memory and can be sent to a server.")),
        (t("Sem internet", "No internet"), t("A venda continua no local quando o servidor está fora do ar.", "Sales go on at the machine when the server is down.")))
    return sheet(t, "ensacoin-100a", t("Comando por moedas para serviços de autoatendimento, como ar para pneus e aspirador. O cliente põe a moeda e a máquina libera o serviço.",
                                       "Coin control for self-service equipment such as tyre air and vacuum cleaners. The customer inserts a coin and the machine releases the service."), (
        (t("O que a máquina faz", "What the machine does"), rows(functions)),
        (t("Versão para água", "Version for water"), intro(t("Versão para fontanários. A máquina converte o valor das moedas em litros, abre a válvula e mede a água entregue.",
                                    "Version for public water points. The machine converts the value of the coins into litres, opens the valve and measures the water delivered."))),
        (t("Configuração no local", "Set up on site"), intro(t("O ENSACoinConfiguration, para Windows e Android, conecta-se ao Wi-Fi da máquina para ajustar preço, data e hora e acompanhar o que ela responde.",
                                    "ENSACoinConfiguration, for Windows and Android, connects to the machine's Wi-Fi to set the price, date and time and to follow what it answers.")))))


def ensamilk(t, root):
    functions = (
        (t("Duas saídas", "Two outlets"), t("As duas saídas de leite são configuradas em separado.", "The two milk outlets are set up separately.")),
        (t("Medida em litros", "Measured in litres"), t("Um sensor de fluxo conta o volume e a válvula fecha na quantidade liberada.", "A flow sensor counts the volume and the valve closes at the amount released.")),
        (t("Ajuste da medida", "Measurement setting"), t("A calibração compara o volume contado com o de um recipiente medido.", "Calibration compares the volume counted with that of a measured container.")),
        (t("Registro das vendas", "Sales record"), t("Cada venda fica na memória do equipamento, com data e hora, e pode ser enviada a um servidor pelo Wi-Fi.", "Each sale stays in the unit's memory, with date and time, and can be sent to a server over Wi-Fi.")))
    return sheet(t, "ensamilk-200a", t("Controlador para a venda de leite por volume. Recebe as moedas, abre a válvula e conta os litros.",
                                       "Controller for selling milk by volume. It takes the coins, opens the valve and counts the litres."), (
        (t("O que o equipamento faz", "What the unit does"), rows(functions)),
        (t("Operação no local", "Working on site"), intro(t("O equipamento tem visor e teclado para a configuração e continua vendendo sem o servidor. Ele também aceita o ENSACoinConfiguration, o mesmo configurador do ENSACoin.",
                                    "The unit has a display and keypad for its settings and keeps selling without the server. It also works with ENSACoinConfiguration, the same tool used for ENSACoin.")))))


def ensaflux(t, root):
    inputs = (
        (t("Pulsos", "Pulses"), t("Sete setores para medidores e contatos, lidos pelo ENSAPulse-100A.", "Seven sectors for meters and contacts, read by the ENSAPulse-100A.")),
        (t("Nível de água", "Water level"), t("Um sonar mede a distância até a água do tanque e avisa quando o nível passa do limite.", "A sonar measures the distance to the water in the tank and warns when the level goes past the limit.")),
        (t("Temperatura", "Temperature"), t("Dois termistores e um termopar, com limite de alarme.", "Two thermistors and one thermocouple, with an alarm limit.")),
        (t("Bateria", "Battery"), t("A carga da bateria é acompanhada junto com as medidas.", "The battery charge is followed along with the measurements.")))
    return sheet(t, "ensaflux-100a", t("Coletor de medidas com Wi-Fi. Reúne consumo, nível de água e temperatura e envia tudo a um servidor.",
                                       "Measurement collector with Wi-Fi. It gathers consumption, water level and temperature and sends everything to a server."), (
        (t("O que ele mede", "What it measures"), rows(inputs)),
        (t("Quando a rede cai", "When the network fails"), intro(t("As medidas vão para um cartão de memória, com data e hora, e são enviadas quando a conexão volta.",
                                    "The measurements go to a memory card, with date and time, and are sent when the connection returns."))),
        (t("Configuração no local", "Set up on site"), intro(t("O aparelho abre a sua própria rede Wi-Fi e uma página de configuração. Não precisa de internet nem de aplicativo.",
                                    "The unit opens its own Wi-Fi network and a settings page. It needs no internet and no app.")))))


def ensapulse(t, root):
    functions = (
        (t("Contagem", "Counting"), t("Soma os pulsos de cada entrada e guarda o total na memória, que não se apaga sem energia.", "Adds up the pulses of each input and keeps the total in memory that is not lost without power.")),
        (t("Abertura e fechamento", "Opening and closing"), t("Uma entrada também pode vigiar um contato e avisar quando ele abre ou fecha.", "An input can also watch a contact and report when it opens or closes.")),
        (t("Ajuste por entrada", "Setting per input"), t("Cada entrada tem o seu modo e os seus tempos.", "Each input has its own mode and times.")),
        (t("Envio confirmado", "Confirmed delivery"), t("Os pulsos só são dados como enviados depois da confirmação de quem recebe.", "Pulses only count as sent after the receiver confirms them.")))
    return sheet(t, "ensapulse-100a", t("Contador de pulsos digitais para medidores e sensores de vazão, com sete entradas independentes.",
                                        "Digital pulse counter for meters and flow sensors, with seven independent inputs."), (
        (t("O que ele faz", "What it does"), rows(functions)),
        (t("Junto com o ENSAFlux", "Together with ENSAFlux"), intro(t('O ENSAPulse conta e o <a href="ensaflux-100a.html">ENSAFlux-100A</a> recebe os pulsos e os leva para a rede. A comunicação serial também permite ligá-lo a outros sistemas.',
                                    'ENSAPulse counts, and the <a href="ensaflux-100a.html">ENSAFlux-100A</a> receives the pulses and takes them to the network. Its serial link also allows connection to other systems.')))))


def ensabiofeedback(t, root):
    unit = (
        (t("Batimentos na tela", "Heartbeat on the display"), t("Um sensor óptico no dedo lê o pulso. O aparelho mostra a medida sozinho, sem computador.", "An optical sensor at the finger reads the pulse. The unit shows the measurement by itself, without a computer.")),
        (t("Variação dos batimentos", "Heart rate variability"), t("Calcula a frequência cardíaca e as medidas de variação HRV, RMSSD e pNN50.", "It calculates the heart rate and the variability measures HRV, RMSSD and pNN50.")),
        (t("Ligação por USB", "USB connection"), t("Envia as medidas ou o sinal bruto ao computador.", "It sends the measurements or the raw signal to the computer.")))
    game = (
        (t("Ritmo da respiração", "Breathing pace"), t("Um guia sobe ao inspirar e desce ao expirar, no tempo escolhido.", "A guide goes up to inhale and down to exhale, at the chosen pace.")),
        (t("Gráficos ao vivo", "Live charts"), t("As medidas e a coerência cardíaca aparecem durante a sessão.", "The measurements and the cardiac coherence are shown during the session.")),
        (t("Sessões guardadas", "Stored sessions"), t("O histórico fica no computador e pode ser exportado para planilha.", "The history stays on the computer and can be exported to a spreadsheet.")))
    return sheet(t, "ensabiofeedback-100a", t("Aparelho de biofeedback que mede os batimentos no dedo. No computador, um jogo responde aos batimentos e um guia marca a respiração.",
                                              "Biofeedback unit that measures the heartbeat at the finger. On the computer, a game responds to the heartbeat and a guide sets the breathing pace."), (
        (t("O aparelho", "The unit"), rows(unit)),
        (t("O jogo", "The game"), figure(root, "ensabiofeedback-game.webp", 1440, 810,
            t("Cenário do jogo: plataforma clara em uma cidade futurista azul e verde.", "Game scenery: a light platform in a blue and green futuristic city."),
            t("Cenário do jogo, que roda no Windows e funciona sem internet.", "Scenery of the game, which runs on Windows and works without internet."))
         + rows(game) + warning(t("O ENSABiofeedback não faz diagnóstico e não substitui o acompanhamento de um profissional de saúde.", "ENSABiofeedback makes no diagnosis and does not replace the care of a health professional.")))))


def ensabrainzen(t, root):
    app = (
        (t("Ver o sinal", "See the signal"), t("Mostra o sinal, a qualidade do contato e as faixas alfa e beta.", "It shows the signal, the contact quality and the alpha and beta bands.")),
        (t("Avaliar e treinar", "Assess and train"), t("As sessões acompanham índices de atenção e relaxamento, com aviso visual, som e guia de respiração.", "The sessions follow attention and relaxation indexes, with a visual cue, sound and a breathing guide.")),
        (t("Guardar", "Keep"), t("O histórico e os relatórios ficam no aparelho de quem usa, sem servidor.", "The history and reports stay on the user's own device, with no server.")))
    return sheet(t, "ensabrainzen-100a", t("Leitor de sinais de EEG com eletrodos, ligado ao computador por USB ou Bluetooth, com aplicativo próprio.",
                                           "EEG signal reader with electrodes, connected to the computer over USB or Bluetooth, with its own app."), (
        (t("O aplicativo", "The app"), rows(app)
         + warning(t("Não é dispositivo médico e não faz diagnóstico. Atenção e relaxamento são índices próprios do BrainZen, sem validação clínica.",
                     "It is not a medical device and makes no diagnosis. Attention and relaxation are BrainZen's own indexes, with no clinical validation."))),),
        note=t("Projeto em desenvolvimento. O aplicativo está na primeira versão.", "Project under development. The app is in its first version."))


def ensafield(t, root):
    functions = (
        (t("Protocolos", "Protocols"), t("Os parâmetros dos pulsos são montados na tela e salvos para uso posterior.", "Pulse parameters are set on the screen and saved for later use.")),
        (t("Um ou dois sentidos", "One or two directions"), t("Gera trens de pulsos monopolares ou bipolares.", "It generates monopolar or bipolar pulse trains.")),
        (t("Disparo pelo pedal", "Pedal trigger"), t("O operador dispara os pulsos com um pedal.", "The operator triggers the pulses with a pedal.")),
        (t("Resultados", "Results"), t("Cada execução fica registrada no histórico do equipamento.", "Each run is recorded in the history of the unit.")))
    return sheet(t, "ensafield-100a", t("Eletroporador: gera pulsos elétricos curtos, de alta tensão, com os parâmetros escolhidos em uma tela sensível ao toque.",
                                        "Electroporator: it generates short, high-voltage electric pulses, with the parameters chosen on a touch screen."), (
        (t("O painel", "The panel"), figure(root, "ensafield-panel.webp", 1600, 592,
            t("Arte do painel frontal: chave liga e desliga, área da tela, três conectores, cinco luzes, ajuste e bornes de potência.", "Front panel artwork: power switch, screen area, three connectors, five lights, adjustment knob and power terminals."),
            t("Arte do painel frontal, versão 1.1.", "Front panel artwork, version 1.1."))),
        (t("O que ele faz", "What it does"), rows(functions)
         + warning(t("O equipamento trabalha com alta tensão e se destina a pessoas treinadas.", "The unit works with high voltage and is intended for trained people.")))),
        note=t("Projeto em desenvolvimento.", "Project under development."))


def ensaino(t, root):
    boards = "".join(f'<article><h3><a href="{GITHUB}{name}">{name}</a></h3><p>{text}</p><span class="tag">{t("projeto no GitHub", "design on GitHub")}</span></article>' for name, text in (
        ("ENSAino-200A", t("Evolução da 100A, na versão 1.1. Traz esquema, placa, lista de peças, arquivos de fabricação e a pinagem do microcontrolador.",
                           "Successor of the 100A, at version 1.1. It includes schematic, layout, bill of materials, fabrication files and the microcontroller pinout.")),
        ("ENSAino-100A", t("A primeira placa da família, na versão 1.0. Traz esquema, placa, lista de peças e arquivos de fabricação.",
                           "The first board of the family, at version 1.0. It includes schematic, layout, bill of materials and fabrication files."))))
    parts = (
        (t("Processador", "Processor"), t("Microcontrolador ATmega2561 a 16 MHz.", "ATmega2561 microcontroller at 16 MHz.")),
        (t("Comunicação", "Communication"), t("Ethernet, RS-485, Bluetooth e rádio de 433 MHz.", "Ethernet, RS-485, Bluetooth and 433 MHz radio.")),
        (t("Entradas e saídas", "Inputs and outputs"), t("Entradas isoladas por optoacoplador e relés.", "Inputs isolated by optocouplers, and relays.")),
        (t("Na própria placa", "On the board itself"), t("Relógio com bateria, memória para dados, visor de duas linhas e teclas.", "Clock with battery, data memory, two-line display and keys.")))
    return sheet(t, "ensaino", t("Placas de desenvolvimento para automação, com rede, relés e visor. O projeto é aberto: dá para estudar, fabricar e modificar.",
                                 "Development boards for automation, with network, relays and display. The design is open: you can study it, build it and change it."), (
        (t("Duas placas", "Two boards"), f'<div class="rows">{boards}</div>'),
        (t("O que há na placa", "What is on the board"), rows(parts)),
        (t("Projeto aberto", "Open design"), intro(t("Os arquivos estão no GitHub, sob a licença GPL 3. Os repositórios trazem só o hardware, sem programa.",
                                    "The files are on GitHub, under the GPL 3 licence. The repositories hold the hardware only, with no firmware.")))))


PAGES = (
    Page("index", lambda t: t("ENSA Tecnologia: equipamentos eletrônicos", "ENSA Tecnologia: electronic equipment"),
         lambda t: t("Equipamentos eletrônicos projetados e feitos em Palhoça, SC.", "Electronic equipment designed and made in Palhoça, Brazil."), home, "ensabrew-front.webp"),
    Page("ensabrew-100a", lambda t: t("ENSABrew-100A: controlador para cerveja artesanal", "ENSABrew-100A: craft brewing controller"),
         lambda t: t("Controlador de brassagem e fervura que segue a receita, com até dez patamares.", "Mash and boil controller that follows the recipe, with up to ten steps."), ensabrew, "ensabrew-front.webp"),
    Page("ensamed", lambda t: t("ENSAMed: monitoramento de vazamentos em postos", "ENSAMed: leak monitoring for fuel stations"),
         lambda t: t("Monitoramento de vazamentos em 16 setores para postos de combustível, com alarme e histórico.", "Leak monitoring in 16 sectors for fuel stations, with alarm and history."), ensamed),
    Page("ensacoin-100a", lambda t: t("ENSACoin-100A: comando por moedas", "ENSACoin-100A: coin control"),
         lambda t: t("Comando por moedas para ar de pneu, aspirador e venda de água por volume.", "Coin control for tyre air, vacuum cleaners and water sold by volume."), ensacoin),
    Page("ensamilk-200a", lambda t: t("ENSAMilk-200A: venda de leite por volume", "ENSAMilk-200A: milk sold by volume"),
         lambda t: t("Controlador com duas saídas para a venda de leite por volume.", "Two-outlet controller for selling milk by volume."), ensamilk),
    Page("ensaflux-100a", lambda t: t("ENSAFlux-100A: coletor de medidas com Wi-Fi", "ENSAFlux-100A: measurement collector with Wi-Fi"),
         lambda t: t("Reúne pulsos, nível de água e temperatura e envia a um servidor pelo Wi-Fi.", "Gathers pulses, water level and temperature and sends them to a server over Wi-Fi."), ensaflux),
    Page("ensapulse-100a", lambda t: t("ENSAPulse-100A: contador de pulsos", "ENSAPulse-100A: pulse counter"),
         lambda t: t("Contador de pulsos digitais com sete entradas para medidores e sensores de vazão.", "Digital pulse counter with seven inputs for meters and flow sensors."), ensapulse),
    Page("ensabiofeedback-100a", lambda t: t("ENSABiofeedback-100A: batimentos e respiração", "ENSABiofeedback-100A: heartbeat and breathing"),
         lambda t: t("Aparelho de biofeedback que mede os batimentos no dedo, com jogo de respiração para Windows.", "Biofeedback unit that measures the heartbeat at the finger, with a breathing game for Windows."), ensabiofeedback, "ensabiofeedback-game.webp"),
    Page("ensabrainzen-100a", lambda t: t("ENSABrainZen-100A: leitor de EEG", "ENSABrainZen-100A: EEG reader"),
         lambda t: t("Leitor de sinais de EEG com aplicativo próprio. Projeto em desenvolvimento.", "EEG signal reader with its own app. Project under development."), ensabrainzen),
    Page("ensafield-100a", lambda t: t("ENSAField-100A: eletroporador", "ENSAField-100A: electroporator"),
         lambda t: t("Eletroporador com tela sensível ao toque e protocolos salvos. Projeto em desenvolvimento.", "Electroporator with a touch screen and saved protocols. Project under development."), ensafield, "ensafield-panel.webp"),
    Page("ensaino", lambda t: t("ENSAino: placas de desenvolvimento abertas", "ENSAino: open development boards"),
         lambda t: t("Placas ENSAino-100A e ENSAino-200A, com ATmega2561, rede e relés. Projeto aberto no GitHub.", "ENSAino-100A and ENSAino-200A boards, with ATmega2561, network and relays. Open design on GitHub."), ensaino),
)
