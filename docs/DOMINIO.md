# Domínio planejado: marcenariaferarte.com.br

O domínio ainda será registrado. O site permanece em https://degeferreira.github.io/siteFerarte/ até que o DNS e o HTTPS estejam prontos. As artes e os cartões já usam o endereço futuro: não distribuir impressos com a expectativa de acesso funcional antes de ativá-lo.

1. Registrar o domínio.
2. Verificar a propriedade do domínio na conta GitHub com o TXT indicado pelo próprio GitHub. Essa verificação usa um valor individual, não deve ser inventado.
3. Em Settings → Pages do repositório, definir o Custom domain como `marcenariaferarte.com.br`. Depois configurar os registros do domínio raiz no DNS segundo a documentação atual do GitHub Pages. Se desejar `www`, criar CNAME `www` para `degeferreira.github.io` (sem `/siteFerarte`). Aguardar validação de DNS e certificado; ativar Enforce HTTPS quando disponível.
4. Atualizar `baseURL` em `hugo.toml` para `https://marcenariaferarte.com.br/` (há um arquivo de referência `config/domain.toml`). O workflow já obtém a URL pelo Configure Pages; o endereço local deve acompanhar a configuração para canonicals e testes coerentes.
5. Publicar novamente e testar `/`, `/en/`, `/fr/`, imagens, CSS, fontes, WhatsApps, canonical, hreflang, JSON-LD e sitemap no domínio. Preparar robots.txt na raiz, agora controlada por este projeto.
6. Cadastrar o domínio no Search Console e Bing Webmaster Tools e enviar o novo sitemap. Atualizar o link do Instagram para o domínio quando estiver funcionando.

Não foi ativado Custom domain nem adicionado CNAME antecipadamente, para preservar o acesso atual.

Documentação: https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site
