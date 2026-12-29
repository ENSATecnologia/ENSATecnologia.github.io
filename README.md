# ENSATecnologia.github.io

## PT-BR

Site da ENSA Tecnologia, no visual das páginas do Omphys. **No ar desde 28/12/2026:** <https://ensatecnologia.github.io/>

- Páginas: a lista de produtos e uma página para cada um, em português e inglês: ENSABrew-100A, ENSAMed (200A e 200S), ENSACoin-100A (com a versão para água), ENSAMilk-200A, ENSAFlux-100A, ENSAPulse-100A, ENSABiofeedback-100A, ENSABrainZen-100A, ENSAField-100A e ENSAino (100A e 200A).
- Ver: abrir `docs/index.html` no navegador.
- Mudar um texto ou incluir um projeto: editar `source/content.py` (português e inglês lado a lado) e rodar `python source/build.py`.
- Página inicial: destaque com três produtos (`HERO`), produtos por uso (`GROUPS`), projeto sob medida e orçamento por WhatsApp ou e-mail. Foto de cartão: `card-<página>.webp`, 800 x 600, fundo branco e a mesma margem.
- Padrão de toda página de produto (`sheet`): abertura com imagem, funções em cartões, ficha técnica, outros produtos e contato. Letras pequenas, fundo branco com verde leve. Sem imagem real, usar um desenho (`art`) com a legenda "Desenho ilustrativo".
- Imagem de placa aberta: `python source/board.py PASTA_DOS_GERBERS SAIDA.webp`.
- Nunca publicar código, esquema, marca de cliente ou dado de projeto privado.
- Produto novo: uma linha em `CATALOG` (lista da página inicial e "Outros produtos"), a função da página e uma linha em `PAGES`.
- Imagens: `ensafield-panel.webp` é a arte do painel frontal 1.1 (repositório ENSAField-100A, `sticker/`); `ensabiofeedback-game.webp` é o cenário do jogo (ENSABiofeedback-100A-game, `frontend/public/`).
- `docs/` é gerado, menos `docs/assets/`. O GitHub Pages publica a pasta `docs/` do ramo `main`.
- Nada de senha, dado de cliente, defeito de segurança ou código de repositório privado.

## English

Site of ENSA Tecnologia, in the style of the Omphys pages. **Online since 28 December 2026:** <https://ensatecnologia.github.io/>

- Pages: the product list and one page for each product, in Portuguese and English: ENSABrew-100A, ENSAMed (200A and 200S), ENSACoin-100A (with the version for water), ENSAMilk-200A, ENSAFlux-100A, ENSAPulse-100A, ENSABiofeedback-100A, ENSABrainZen-100A, ENSAField-100A and ENSAino (100A and 200A).
- View: open `docs/index.html` in the browser.
- Change a text or add a project: edit `source/content.py` (Portuguese and English side by side) and run `python source/build.py`.
- Home page: three featured products (`HERO`), products by use (`GROUPS`), custom design, and quotes by WhatsApp or e-mail. Card picture: `card-<page>.webp`, 800 x 600, white background and the same margin.
- Standard for every product page (`sheet`): opening with a picture, functions in cards, data sheet, other products and contact. Small type, white background with light green. With no real picture, use a drawing (`art`) captioned "Illustrative drawing".
- Picture of an open board: `python source/board.py GERBER_FOLDER OUTPUT.webp`.
- Never publish code, schematics, client brands or data from a private project.
- New product: one line in `CATALOG` (home page list and "Other products"), the page function and one line in `PAGES`.
- Images: `ensafield-panel.webp` is the front panel artwork 1.1 (ENSAField-100A repository, `sticker/`); `ensabiofeedback-game.webp` is the game scenery (ENSABiofeedback-100A-game, `frontend/public/`).
- `docs/` is generated, except `docs/assets/`. GitHub Pages serves the `docs/` folder of `main`.
- No passwords, customer data, security defects or code from private repositories.
