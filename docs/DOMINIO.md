# marcenariaferarte.com.br

Domínio registrado pelo responsável. Associação no GitHub Pages configurada para `marcenariaferarte.com.br`; Hugo preparado para HTTPS na raiz, incluindo `/en/`, `/fr/`, canonical, hreflang, dados estruturados, sitemap e robots.txt.

## DNS configurado no Registro.br

Os registros abaixo foram salvos e reabertos para conferência em 10/12/2026. A zona estava vazia. O modo avançado foi ativado e a transição inicial concluída; os servidores DNS continuam sendo os do Registro.br. Para a raiz, o campo Nome ficou vazio na interface.

| Tipo | Nome | Destino |
| --- | --- | --- |
| A | raiz | 185.199.108.153 |
| A | raiz | 185.199.109.153 |
| A | raiz | 185.199.110.153 |
| A | raiz | 185.199.111.153 |
| CNAME | www | degeferreira.github.io |

Não usar `/siteFerarte/` no destino CNAME. Não é necessário trocar os servidores DNS para usar o GitHub Pages. Caso a zona já tenha registros A/AAAA para outro site, substituir apenas os conflitos deste domínio. Não criar wildcard.

## Finalizar

1. Aguardar a propagação da zona já salva. O GitHub informa que alterações de DNS podem levar até 24 horas. Na primeira consulta após o salvamento, os resolvedores públicos ainda não retornavam os registros e o GitHub ainda não havia emitido o certificado.
2. Conferir a validação em Settings → Pages. Quando o certificado estiver emitido, ativar Enforce HTTPS.
3. Testar https://marcenariaferarte.com.br/, /en/, /fr/, o redirecionamento de www, fontes, imagens, WhatsApps e https://marcenariaferarte.com.br/sitemap.xml.
4. Enviar o sitemap nas propriedades do domínio no Google Search Console e no Bing Webmaster Tools. Atualizar o link do Instagram.
5. Para proteger a associação, verificar o domínio nas configurações da conta GitHub com o TXT individual gerado pelo próprio GitHub.

O workflow usa Configure Pages para obter a URL de publicação. Em publicação por GitHub Actions, o arquivo CNAME não é necessário. O HTTPS só pode ser confirmado depois que DNS e certificado estiverem prontos.

Documentação: https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site
