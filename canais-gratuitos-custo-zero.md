# Canais gratuitos — Projeto Janeiro ChatClean

Atualizado em 19/12/2026. Regra: **custo zero absoluto agora**. Lucas não tem dinheiro para pagar; nenhuma etapa paga é obrigatória. Não cadastrar cartão, não comprar domínio/anúncio/hospedagem, não aceitar extra pago. Taxa só pode existir descontada de venda realizada, depois de conferir percentual, saque mínimo, prazo e país de recebimento. Nada foi publicado e nenhuma conta foi aberta.

## Rota recomendada, nesta ordem

1. **Página/demo gratuita** para a pessoa testar sem conversa real.
2. **RapidAPI** para prateleira de API, se a API estiver pública e estável o bastante.
3. **Product Hunt + Indie Hackers** para lançamento/prova social, sem pedir voto.
4. **SideProjectors + IndieExit** para tentar vender o ativo inteiro sem taxa inicial.
5. **Gumroad** só se virar pacote/assinatura simples; conferir saque mínimo antes.
6. **MCP Registry** só depois de criar uma versão MCP de verdade; hoje ChatClean é API comum, não MCP.

## Canais

### 1) Cloudflare Pages/Workers — página e demo

- Custo inicial: US$ 0 no plano gratuito pesquisado.
- Requisitos: conta gratuita; página estática; se usar código dinâmico, respeitar limites do Workers gratuito.
- Achado atual: arquivos estáticos têm pedidos gratuitos/ilimitados; funções contam no limite gratuito de 100 mil pedidos/dia e 10 ms de CPU por pedido, segundo fontes que leram a documentação em nov/dez de 2026.
- Risco: limite de CPU pode apertar parsing grande; começar com demo no navegador e limite pequeno de tamanho. Confirmar limites e termos comerciais no dia.
- Fontes: https://rsq.kr/tech/cloudflare-pages-static-site/ ; http://dotsy.ai/blog/is-cloudflare-pages-free

### 2) Render gratuito — API de teste

- Custo inicial: US$ 0 se o plano gratuito estiver disponível para a conta.
- Requisitos: conta gratuita e API pública; aceitar que pode dormir e acordar devagar.
- Risco: sono/lentidão prejudica teste e comprador sério; não prometer disponibilidade. Se pedir cartão para o caminho escolhido, parar e trocar de canal.
- Fonte do projeto: pesquisa anterior do pacote; reconfirmar no dia da publicação.

### 3) RapidAPI Hub — prateleira de API

- Custo inicial: listagem gratuita pesquisada.
- Taxa se vender: 25% sobre pagamentos pelo hub; saque só via PayPal e com atraso até o fim do mês seguinte, segundo fontes atuais.
- Requisitos: API pública, documentação, planos, plano gratuito pequeno para teste, conta de recebimento compatível.
- Riscos: taxa alta; PayPal pode ter taxa/limite; dinheiro demora; API precisa estar no ar. Não listar antes de testar estabilidade e privacidade.
- Fontes: https://www.agentlaun.ch/blogs/how-to-list-api-on-rapidapi ; https://docs.rapidapi.com/v2.0/docs/api-pricing

### 4) Product Hunt — lançamento

- Custo inicial: US$ 0 para lançar, segundo guias que leram o guia oficial em out/dez de 2026.
- Requisitos: conta pessoal com e-mail verificado; conta nova pode esperar 1 semana; nome, frase curta, descrição, logo, imagem da galeria e link real; produto utilizável.
- Riscos: não pedir voto, não pagar caçador/voto, não usar conta de empresa. Alcance não é garantido; página precisa funcionar no dia.
- Fontes: https://launchdistro.com/blog/how-to-launch-on-product-hunt ; https://www.theorbitalway.com/guides/product-and-launch/product-hunt-launch-checklist/

### 5) Indie Hackers — produto e história honesta

- Custo inicial: página de produto e post gratuitos nas fontes pesquisadas; IH+ é opcional e fica fora.
- Requisitos: conta; nome, frase curta, site e logo; post com história/números honestos, não só propaganda. Conta nova pode ter espera para postar no fórum.
- Riscos: comunidade pune propaganda vazia; mostrar zero como zero. Não comprar voto.
- Fontes: https://www.gappsy.com/directories/indie-hackers/ ; https://another.directory/where-to-launch/indie-hackers

### 6) Show HN — só se demo estiver fácil de testar

- Custo inicial: US$ 0.
- Requisitos: conta; título começando com “Show HN:”; algo que a pessoa consiga testar, de preferência sem cadastro; autor presente para discutir.
- Riscos importantes: não é lugar para página de venda/lista de espera; não pedir voto/comentário; fontes atuais dizem que o texto deve ser escrito pela própria pessoa, sem texto gerado por IA. Por isso o texto pronto deste pacote **não** deve ser colado lá; usar só como roteiro de fatos e Lucas/Muse reescreverem de forma pessoal e honesta no dia, respeitando a regra vigente.
- Fontes: https://mentio.dev/blog/show-hn/ ; https://toolfound.com/launch-platforms/hacker-news

### 7) SideProjectors — vender o ativo inteiro

- Custo inicial: listagem gratuita e sem comissão, segundo a ajuda oficial encontrada na busca.
- Requisitos: conta, descrição clara do que entra na venda, preço ou convite a ofertas, revisão manual. Receita/usuários não são exigidos pela página pesquisada.
- Riscos: a plataforma não segura pagamento nem faz escrow; comprador e vendedor combinam pagamento. Não transferir código antes de pagamento protegido/contrato. Recusar extras pagos de aprovação rápida/destaque.
- Fontes: https://www.sideprojectors.com/help/what-you-can-list ; https://www.sideprojectors.com/help/home

### 8) IndieExit — vender o ativo inteiro

- Custo inicial: site anuncia listagem e venda gratuitas, 0% de comissão e comprador pagando taxas do Escrow.com.
- Requisitos: submeter projeto para revisão; faixa anunciada de US$ 200 a US$ 800 mil; negociar e usar escrow recomendado.
- Riscos: mercado menor que Acquire; confirmar se aceita pré-receita, país do vendedor, forma de saque e quem paga cada taxa antes de aceitar oferta. Não pagar premium.
- Fontes: https://indieexit.com/sell/ ; https://zeroraised.com/blog/where-to-sell-a-saas-business

### 9) Sell Micro SaaS — alternativa sem taxa inicial

- Custo inicial: comparação pesquisada indica listagem/venda gratuitas e 0% para vendedor.
- Requisitos: confirmar cadastro, revisão, país e regras no dia.
- Riscos: números autorrelatados/sem verificação e plataforma não segura fundos, segundo a comparação; exige cuidado redobrado com golpe e escrow.
- Fonte: https://zeroraised.com/blog/where-to-sell-a-saas-business

### 10) Gumroad — pacote/assinatura simples, se fizer sentido

- Custo inicial: sem mensalidade na página oficial pesquisada.
- Taxa se vender: 10% + US$ 0,50 em venda direta, mais processamento; 30% se vier pelo Discover.
- Requisitos: conta, produto digital/assinatura, dados de recebimento; conferir saque mínimo e países suportados antes.
- Riscos: saque mínimo pode prender valor pequeno; taxa total maior que o título; não é prateleira forte para API. Só usar se o formato virar pacote simples.
- Fonte oficial: https://gumroad.com/pricing

### 11) MCP Registry — futuro, só com versão MCP real

- Custo inicial: publicação gratuita pesquisada.
- Requisitos: servidor MCP público ou pacote público, `server.json`, namespace provado via GitHub/domínio e descrição curta.
- Riscos: hoje ChatClean não é MCP; não anunciar como MCP sem construir e testar essa camada. Registro é catálogo de metadados, não hospedagem nem garantia de cliente.
- Fontes: http://launchmcp.co/blog/publish-an-mcp-server-to-the-mcp-registry ; https://lefthook.com/blog/where-to-list-your-mcp-server-2026

## Fora da rota agora

- **Acquire:** só opção futura se entrar dinheiro e Lucas aprovar. Custo pesquisado: US$ 25/mês + 8% em venda abaixo de US$ 250 mil.
- **Microns:** não serve agora; exige pelo menos 5 meses e clientes pagantes nas fontes do projeto.
- **BetaList:** fora; fontes de dez/2026 dizem que não há submissão gratuita. Fontes: https://saascity.io/directories/betalist ; https://www.gappsy.com/directories/betalist/
- Qualquer canal que peça cartão, taxa de listagem, anúncio, domínio ou “extra para aprovar rápido”.

## Antes de publicar em qualquer canal

- [ ] Lucas aprovou publicar.
- [ ] Conta está no nome de Lucas, criada por ele, sem compartilhar senha/código.
- [ ] Nenhum cartão foi cadastrado para gasto.
- [ ] Demo usa conversa falsa; nenhum dado real de terceiro.
- [ ] Página diz honestamente: pré-receita, sem cliente pagante, se ainda for verdade.
- [ ] Taxa, saque mínimo, prazo, país e imposto foram conferidos no dia.
- [ ] Preço pedido e preço mínimo do ativo foram aprovados por Lucas.
