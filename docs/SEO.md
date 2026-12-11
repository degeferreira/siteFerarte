# Busca e descoberta da Ferarte

O site prioriza Itaipava e Petrópolis, mantendo o atendimento na cidade do Rio de Janeiro. As três versões têm textos locais, títulos e descrições próprios, canonical, hreflang recíproco, x-default, Open Graph e cartões de compartilhamento. O HTML estático entrega o conteúdo sem depender de JavaScript.

`params.searchIndexable = true` libera a indexação independentemente de `params.preview`, que controla apenas o aviso visual. Para uma prévia privada de busca, use `searchIndexable = false`. A configuração antiga vinculava o noindex ao aviso; agora são independentes.

O JSON-LD descreve Organization, WebSite, WebPage e os serviços com área de atendimento. A empresa tem um identificador comum nos três idiomas. Endereço, Instagram e dois WhatsApps foram informados pelo responsável e publicados. A marcação agora identifica HomeAndConstructionBusiness (subtipo de LocalBusiness), PostalAddress e contatos por responsável. Horários e avaliações continuam ausentes, pois não foram informados.

## Sitemap e GitHub Pages

Enviar `https://marcenariaferarte.com.br/sitemap.xml` ao Google Search Console e ao Bing Webmaster Tools, após verificar a propriedade por URL prefixada. O sitemap lista diretamente as três páginas canônicas. Não há datas artificiais de atualização.

O arquivo `/robots.txt` agora é servido na raiz do domínio próprio e referencia o sitemap. Antes, no domínio compartilhado do GitHub Pages, o arquivo em `/siteFerarte/robots.txt` não controlava os robôs do host.

## Próximos dados que mais ajudam a captar projetos

- Manter endereço, WhatsApps e Instagram atualizados na configuração. Email só será exibido quando informado.
- Publicar fotografias reais com descrição do serviço, localidade autorizada e crédito. Preencher alt e legenda em pt/en/fr em `data/projects.json`; não expor endereços de clientes.
- Preencher retratos e biografias dos irmãos.
- Criar ou revisar o Perfil da Empresa no Google com dados reais e consistentes, respeitando as regras para empresas que atendem na região e eventual endereço não aberto ao público.
- Verificar Search Console e Bing Webmaster Tools, enviar o sitemap e acompanhar consultas, páginas indexadas e contatos recebidos. Isso requer acesso às contas dos responsáveis e não foi configurado automaticamente.

Não há garantia de posição nem de citação em respostas de IA. A preparação se baseia em conteúdo verificável, rastreamento, indexação e dados estruturados coerentes com o conteúdo visível. Não há instruções ocultas para assistentes nem necessidade de arquivo especial para aparecer nas experiências de IA do Google.

Referências: [Google: otimização para IA](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [Google: dados de negócios locais](https://developers.google.com/search/docs/appearance/structured-data/local-business), [Google: robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro), [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a).

## Melhorias de dezembro de 2026

- Informações locais na abertura, serviços descritos com exemplos reais e perguntas frequentes traduzidas sobre atendimento, trabalhos e orçamento. O título principal da marca foi preservado.
- Telefone fixo centralizado em `hugo.toml`, endereço e link de mapa consistentes no HTML e no JSON-LD. Dados estruturados incluem o catálogo de serviços e as seis fotografias reais do portfólio, com legendas traduzidas, dimensões e URLs próprias.
- Sitemap com as três URLs canônicas e as seis imagens de cada versão, usando apenas campos atuais do protocolo de imagens. Canonical e hreflang recíprocos permanecem no HTML.
- CSS minificado e carregamento antecipado de Lato Semibold, usada nos títulos. Fotografias mantêm dimensões declaradas e carregamento adiado. Favicons quadrados em SVG e PNG de 96 px, além do ícone de 180 px para dispositivos Apple.
- `python3 scripts/check-seo.py public` valida as três versões, metadados, contatos, links e arquivos locais, dados estruturados e sitemap. O workflow executa essa conferência antes da publicação.

### Verificação nas ferramentas de busca

Ainda é necessário acessar a conta responsável pelo Google Search Console e pelo Perfil da Empresa. O site, por si só, não cria nem verifica essas propriedades.

1. No Search Console, adicionar a propriedade por prefixo `https://marcenariaferarte.com.br/`. Escolher a verificação por tag HTML e copiar apenas o código para `params.googleSiteVerification` em `hugo.toml`; publicar e concluir a verificação. Alternativamente, a propriedade de domínio pode ser verificada por registro TXT no DNS.
2. Após verificar, enviar `https://marcenariaferarte.com.br/sitemap.xml` e inspecionar a página inicial. Acompanhar páginas indexadas e pesquisas por serviço e localidade.
3. Para o Bing, o campo opcional equivalente é `params.bingSiteVerification`.
4. Criar ou revisar o Perfil da Empresa no Google com o mesmo nome, endereço, site, fixo e WhatsApps. Informar horários reais quando confirmados e manter fotografias de trabalhos recentes. A categoria e as regiões devem refletir a atividade efetiva.

Não adicionamos avaliações, preços, coordenadas ou horários não confirmados. As perguntas frequentes são conteúdo para o visitante; não prometem resultados especiais de FAQ no Google. Os próximos ganhos de conteúdo devem vir de projetos reais, com descrição do trabalho e localização autorizada, e das biografias dos irmãos.
