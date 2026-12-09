# Busca e descoberta da Ferarte

O site prioriza Itaipava e Petrópolis, mantendo o atendimento na cidade do Rio de Janeiro. As três versões têm textos locais, títulos e descrições próprios, canonical, hreflang recíproco, x-default, Open Graph e cartões de compartilhamento. O HTML estático entrega o conteúdo sem depender de JavaScript.

`params.searchIndexable = true` libera a indexação independentemente de `params.preview`, que controla apenas o aviso visual. Para uma prévia privada de busca, use `searchIndexable = false`. A configuração antiga vinculava o noindex ao aviso; agora são independentes.

O JSON-LD descreve Organization, WebSite, WebPage e os serviços com área de atendimento. A empresa tem um identificador comum nos três idiomas. Não foram incluídos endereço, horário, telefone, avaliações ou um perfil comercial não confirmados. A marcação LocalBusiness voltada aos resultados locais do Google deve ser avaliada quando houver endereço comercial publicável e demais dados reais. Instagram e email entram na marcação quando preenchidos na configuração.

## Sitemap e GitHub Pages

Enviar `https://degeferreira.github.io/siteFerarte/sitemap.xml` ao Google Search Console e ao Bing Webmaster Tools, após verificar a propriedade por URL prefixada. O sitemap lista diretamente as três páginas canônicas. Não há datas artificiais de atualização.

O arquivo gerado em `/siteFerarte/robots.txt` permite rastreamento e referencia o sitemap, mas robôs consultam **a raiz do host**, `https://degeferreira.github.io/robots.txt`. Uma política nesse endereço exige o repositório do site raiz `degeferreira.github.io`, fora deste projeto. O robots.txt do subdiretório não controla o host. Nenhum bloqueio adicional foi colocado no HTML.

## Próximos dados que mais ajudam a captar projetos

- Preencher contatos comerciais confirmados e o Instagram na configuração; hoje ainda aparecem como em breve.
- Publicar fotografias reais com descrição do serviço, localidade autorizada e crédito. Preencher alt e legenda em pt/en/fr em `data/projects.json`; não expor endereços de clientes.
- Preencher retratos e biografias dos irmãos.
- Criar ou revisar o Perfil da Empresa no Google com dados reais e consistentes, respeitando as regras para empresas que atendem na região e eventual endereço não aberto ao público.
- Verificar Search Console e Bing Webmaster Tools, enviar o sitemap e acompanhar consultas, páginas indexadas e contatos recebidos. Isso requer acesso às contas dos responsáveis e não foi configurado automaticamente.

Não há garantia de posição nem de citação em respostas de IA. A preparação se baseia em conteúdo verificável, rastreamento, indexação e dados estruturados coerentes com o conteúdo visível. Não há instruções ocultas para assistentes nem necessidade de arquivo especial para aparecer nas experiências de IA do Google.

Referências: [Google: otimização para IA](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [Google: dados de negócios locais](https://developers.google.com/search/docs/appearance/structured-data/local-business), [Google: robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro), [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a).
