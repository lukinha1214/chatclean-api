# ChatClean API — projeto de janeiro

## O que é, em linguagem simples

É uma pecinha chata que pega conversa exportada do WhatsApp ou do Telegram, que vem bagunçada, e devolve tudo limpo e organizado: quem falou, quando falou, o que falou, quantas mensagens teve e quais palavras mais apareceram.

Ela também pode esconder nome, e-mail, telefone e documento antes de entregar. Isso importa porque conversa tem dado pessoal.

Quem usa não é pessoa comum clicando. É programa de automação e agente de inteligência artificial que precisa da conversa arrumada pra trabalhar. A pessoa compra, liga a pecinha no programa dela e usa sozinha. Lucas não precisa falar com comprador.

## Por que essa pecinha

Prova de mercado semelhante já mostrada a Lucas: um desenvolvedor sozinho fez uma ferramenta que transforma conteúdo de rede social em dado limpo para outros programas, chegou a cerca de US$ 3.500/mês com 110 assinantes e depois vendeu o produto. Não é o mesmo produto e não garante venda aqui. Só prova que programa paga por dado limpo e ligado, não por texto solto.

## O que já funciona nesta versão local

- Lê exportação de WhatsApp em texto, nos formatos brasileiro e americano mais comuns
- Lê exportação de Telegram em JSON
- Junta mensagem quebrada em várias linhas
- Conta mensagens, participantes, links e mídias
- Mostra primeira e última mensagem e palavras mais usadas
- Esconde nome, e-mail, telefone e CPF quando pedem anonimato
- Entrega em JSON, para programa, ou CSV, para planilha
- Funciona por comando ou como API local
- Não usa biblioteca paga nem serviço externo; só Python padrão
- Limite local de 5 MB por envio, para não travar a máquina

## Como testar

Nesta pasta:

```bash
python3 -m unittest -v
python3 app.py clean exemplo-whatsapp.txt --anonymize
python3 app.py clean exemplo-whatsapp.txt --format csv
python3 app.py serve --port 8765
```

Com a API ligada localmente:

```bash
curl http://127.0.0.1:8765/health
curl -X POST http://127.0.0.1:8765/clean \
  -H 'Content-Type: application/json' \
  -d '{"source":"whatsapp","anonymize":true,"content":"31/12/2026, 21:41 - Maria: hello"}'
```

## Arquivos

- `app.py` — a pecinha inteira
- `test_app.py` — testes automáticos
- `exemplo-whatsapp.txt` — conversa falsa de exemplo
- `index.html` — página pública simples com demo local no navegador, ainda não publicada
- `documentacao-uso.md` — como usar, endpoints, limites e privacidade
- `precos-planos.md` — preço/planos sugeridos e conta honesta
- `listagem-venda-ativo-en.md` — texto de listagem para vender o ativo inteiro
- `checklist-lucas.md` — exatamente quando Lucas precisa estar presente
- `plano-lancamento.md` — lançamento sem abordar empresas
- `pagina-venda-en.md` — página de venda em inglês, rascunho
- `plano-6-semanas.md` — plano até o fim de janeiro de 2027, riscos e o que falta
- `API.md` e `openapi.json` — documentação da API em inglês
- `logo.svg` e `social-card.svg` — identidade visual simples
- `pacote-venda-ativo.md` — o que seria vendido e o que ainda não existe
- `status-para-lucas.md` — resumo simples do estado atual
- `chatclean-pacote.zip` — pacote fechado para guardar/transferir

## O que ainda não é

Isto é versão local de teste. Ainda não está na internet, não tem conta de comprador, não cobra, não tem chave de acesso e não foi publicado. A página pública já está preparada localmente em `index.html`, com demo que roda só no navegador. Nada foi gasto e nenhuma conta foi aberta.

Antes de vender, precisa da aprovação de Lucas para hospedagem, conta de recebimento e publicação. Também precisa revisar privacidade e termos, porque conversa exportada pode conter dado pessoal de terceiros. A regra do produto deve ser: só processar conversa que o comprador tem direito de usar, guardar o mínimo possível e oferecer anonimato por padrão.
