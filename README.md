# Ferarte

Site institucional bilíngue em Hugo, sem tema externo ou dependências JavaScript.

## Executar

Requer Hugo **0.123.7** (mesma versão do workflow).

```sh
hugo server --disableFastRender
```

Abra a URL exibida pelo Hugo. Português na raiz; inglês em `/en/`.

```sh
hugo --gc --minify
```

O resultado fica em `public/`, ignorado pelo Git.

## Atualizar o conteúdo

- `data/pt.json` e `data/en.json`: textos de cada idioma.
- `content/pt/_index.md` e `content/en/_index.md`: descrição para mecanismos de busca.
- `data/projects.json`: trabalhos, fotografias, legendas, textos alternativos traduzidos e créditos.
- `data/founders.json`: foto e biografia de Luiz Cláudio "Dedeco" Ferreira e Carlos Augusto Ferreira, em `pt` e `en`.
- `hugo.toml`: contatos, idiomas, endereço e modo de prévia.

Fotografias devem ser próprias ou autorizadas. Coloque os arquivos em `static/images/`, preferindo WebP otimizado. Preencha o campo `image` com `images/nome-do-arquivo.webp`, sem `/` inicial. O caminho funciona também no subdiretório do Pages. Não inclua imagens conceituais como trabalhos reais.

Cada trabalho aceita `category`, `alt` e `caption` com valores em `pt` e `en`, além de `image` e `credit`. Adicione/remova objetos da lista conforme necessário. A galeria passa a permitir ampliação quando uma imagem real é cadastrada. Os espaços vazios são identificados, sem imagens externas ou inventadas.

Cada fundador aceita `name`, `image` e `bio` em ambos os idiomas. Enquanto foto e biografia estiverem vazias, o site mostra os espaços reservados.

### Contatos

Em `[params]` de `hugo.toml`:

- `instagram`: URL completa do perfil.
- `whatsapp`: número internacional, apenas dígitos (DDI + DDD + número).
- `email`: endereço de email.

Campos vazios mostram “Em breve” e não geram links.

### Encerrar a prévia

Após preencher e revisar fotografias, biografias, traduções e contatos, altere `preview = true` para `preview = false`. Isso remove o aviso e o `noindex, nofollow`. `noindex` não torna a página privada: a prévia é pública.

## GitHub Pages

Repositório: https://github.com/degeferreira/siteFerarte

Domínio: https://marcenariaferarte.com.br/ (DNS configurado; propagação e certificado pendentes na ativação; ver `docs/DOMINIO.md`).

Em **Settings → Pages → Build and deployment → Source**, escolha **GitHub Actions**. O workflow `.github/workflows/hugo.yaml` publica a cada push em `main` e permite execução manual. Nenhum segredo adicional é necessário. Preserve `baseURL` e use os helpers de URL do Hugo para manter os caminhos de recursos corretos.

## Identidade

Paleta e assinatura extraídas do Manual de Marca Ferarte, versão 01 de dezembro de 2026. O SVG preserva os caminhos e letras em curvas da assinatura do PDF, sem redesenho. A assinatura permanece em português nos dois idiomas.

Fontes locais: Lato Regular/Semibold e DejaVu Sans Mono. Licenças em `static/fonts/`. Não há formulário, cookies de rastreamento, analytics nem feed externo incorporado.

## Conferência

Verifique os dois idiomas em celular e desktop, navegação por teclado, menu móvel, ausência de rolagem horizontal e galeria (após cadastrar fotos). Confira links e imagens com a base `/siteFerarte/`, além do aviso e do `noindex` no modo de prévia.

## Versão escura

O botão “Modo escuro” / “Dark mode” alterna as versões clara e escura. Sem preferência salva, o site acompanha o sistema operacional. A escolha manual é mantida localmente e vale para os dois idiomas; o site continua funcionando se o armazenamento local estiver indisponível. Na aplicação escura, usa fundo Mata e texto marfim, preservando cores das fotografias.

## Kit de mídia

O kit está em `static/media-kit/`, com ZIP, SVGs, PNGs e guia de uso. As assinaturas preservam os caminhos e proporções do manual. Para regenerar os arquivos, execute `python3 scripts/build-media-kit.py` (requer as bibliotecas do sistema librsvg e Cairo, FontTools e as fontes Lato instaladas). O guia especifica tamanhos, aplicação sobre fundos e área de proteção.

## Cartões de visita

`output/pdf/Ferarte_Cartoes_A4.pdf` contém duas folhas A4 de frente única: Carlos Augusto Ferreira e Luiz Cláudio "Dedeco" Ferreira, com oito cartões de 90 × 50 mm em cada folha. O modelo contém apenas nome, site, campo para o Instagram e QR de WhatsApp, com sangria de 3 mm e marcas de corte. Os QR codes de Dedeco e Carlos Augusto e o Instagram estão configurados. Os dados dos cartões ficam em `data/business-cards.json`: WhatsApp no formato DDI + DDD + celular, somente dígitos, e Instagram sem `@`. Imprimir em 100% / tamanho real, sem ajustar à página.

O gerador `scripts/build-business-cards.py` usa ReportLab, pypdf e as bibliotecas do sistema librsvg/Cairo, além das fontes Lato. Os arquivos intermediários são gravados em `tmp/pdfs/`, ignorado pelo Git.
