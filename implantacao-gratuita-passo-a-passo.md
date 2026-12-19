# ChatClean — implantação gratuita pronta para subir

Regra desta fase: **custo zero**. Não cadastrar cartão. Se qualquer tela exigir cartão, pagamento, domínio ou extra pago, parar e trocar de caminho. Nada foi publicado e nenhuma conta foi aberta na preparação deste pacote.

## O que já está pronto nesta pasta

- `app.py` — API e página; lê a porta que a hospedagem entregar.
- `index.html` — página pública com demo no navegador.
- `terms.html` e `privacy.html` — termos e privacidade simples.
- `render.yaml` — configuração da hospedagem gratuita escolhida (Render, plano `free`).
- `Procfile`, `requirements.txt`, `.python-version`, `.gitignore` — arquivos de apoio.
- `test_app.py` — testes automáticos.
- Textos de lançamento/venda já preparados nos outros arquivos `.md`.

## Único próximo passo que exige Lucas

**Lucas cria, ele mesmo, uma conta gratuita no GitHub no nome dele e confirma o e-mail.** Não mandar senha nem código no chat. Depois disso, Muse guia o envio desta pasta e a ligação com o Render, clique por clique.

## Cliques exatos — conta gratuita do Lucas

1. Abrir `https://github.com/signup` no navegador.
2. Digitar um e-mail que Lucas acessa.
3. Criar uma senha forte **direto na tela do GitHub**; não enviar a senha para Muse.
4. Escolher um nome de usuário simples, sem documento e sem dado sensível.
5. Resolver a verificação que a tela pedir.
6. Abrir o e-mail recebido e confirmar a conta.
7. Escolher o plano gratuito (`Free`) se a tela perguntar.
8. Se pedir cartão: **parar**, não cadastrar, e avisar Muse.
9. Avisar Muse apenas: “conta criada”. Não mandar senha, código SMS ou código de autenticador.

## Depois da conta — envio do pacote (Muse guia)

1. No GitHub, clicar em **New repository**.
2. Nome sugerido: `chatclean-api`.
3. Marcar **Private** nesta primeira etapa.
4. Não marcar opções pagas; criar o repositório.
5. Enviar os arquivos desta pasta, sem `__pycache__` e sem qualquer arquivo com senha/dado pessoal.
6. Conferir se `render.yaml`, `app.py`, `index.html`, `terms.html` e `privacy.html` aparecem no repositório.

## Cliques exatos — hospedagem gratuita no Render

1. Abrir `https://render.com/` e clicar em **Get Started** ou **Sign Up**.
2. Entrar com a conta GitHub do Lucas (**Continue with GitHub**), autorizando só o acesso necessário.
3. Se pedir cartão para o caminho gratuito escolhido: **parar** e avisar Muse; não cadastrar.
4. No painel, clicar em **New +** → **Blueprint** (se aparecer) e escolher o repositório `chatclean-api`; o `render.yaml` já pede plano `free`.
5. Se Blueprint não aparecer: **New +** → **Web Service** → conectar o repositório `chatclean-api`.
6. Conferir os campos:
   - Name: `chatclean-api`
   - Runtime/Language: `Python`
   - Build Command: `python -m py_compile app.py`
   - Start Command: `python app.py serve --host 0.0.0.0`
   - Instance Type/Plan: **Free**
7. Clicar em **Deploy Web Service** somente depois de Lucas aprovar publicar.
8. Esperar o status ficar verde/live e copiar o endereço público terminado em `.onrender.com`.
9. Testar no navegador: abrir o endereço, depois o mesmo endereço com `/health`, `/terms` e `/privacy`.
10. Avisar Muse do endereço público. Não mandar senha nem código.

## Avisos honestos do plano gratuito

- Pode “dormir” sem uso e demorar para acordar no primeiro acesso.
- Limites e regras podem mudar; conferir no dia.
- Não prometer disponibilidade, cliente, receita ou venda.
- Antes de cobrar qualquer valor, conferir recebimento no Brasil, taxa, saque mínimo, prazo e imposto.

## Textos finais curtos

**Nome:** ChatClean API

**Frase curta:** Clean WhatsApp & Telegram exports into JSON/CSV

**Descrição:** ChatClean turns exported WhatsApp text and Telegram JSON into structured data for automation and AI agents. It joins multi-line messages, labels text/link/media, counts participants and messages, and can anonymize names, emails, phone numbers and Brazilian CPF numbers before the data enters your workflow.

**Aviso honesto:** Early preview, pre-revenue, no paying customers claimed. Demo uses fake data and runs in the browser. Only process exports you have the right to use.
