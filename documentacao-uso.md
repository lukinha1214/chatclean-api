# ChatClean API — documentação de uso

Versão local 0.1.0. Nada está publicado. Esta documentação descreve o MVP que já roda na máquina e o formato que a versão hospedada deve manter.

## O que a pecinha faz

Recebe uma conversa exportada do WhatsApp em texto ou do Telegram em JSON e devolve:

- mensagens separadas, com data/hora, remetente, texto e tipo (`text`, `link` ou `media`);
- resumo com quantidade de mensagens e participantes;
- contagem por remetente e por tipo;
- primeira e última mensagem;
- palavras mais usadas;
- anonimização opcional de nomes, e-mails, telefones e CPF;
- saída JSON para programa/agente ou CSV para planilha.

Ela **não entra** na conta de WhatsApp ou Telegram de ninguém. Só processa o arquivo/texto que o comprador enviar. O comprador precisa ter direito de usar aquela conversa.

## Rodar localmente

Na pasta do projeto:

```bash
python3 -m unittest -v
python3 app.py clean exemplo-whatsapp.txt --anonymize
python3 app.py clean exemplo-whatsapp.txt --format csv
python3 app.py serve --port 8765
```

Abrir a página de demonstração local: abrir `index.html` no navegador. A demo da página roda só no navegador, com exemplo falso, e não envia texto para servidor.

## Endpoints locais

### `GET /health`

Resposta:

```json
{"ok": true, "service": "chatclean", "version": "0.1.0"}
```

### `POST /clean`

Corpo JSON:

```json
{
  "source": "whatsapp",
  "anonymize": true,
  "content": "31/12/2026, 21:41 - Maria: hello"
}
```

Campos:

| Campo | Valores | Obrigatório | Significado |
|---|---|---:|---|
| `content` | texto | sim | Exportação bruta da conversa |
| `source` | `auto`, `whatsapp`, `telegram` | não | Padrão: `auto` |
| `anonymize` | `true` ou `false` | não | Esconder identificadores comuns |

Exemplo com `curl`:

```bash
curl -X POST http://127.0.0.1:8765/clean \
  -H 'Content-Type: application/json' \
  -d '{"source":"whatsapp","anonymize":true,"content":"31/12/2026, 21:41 - Maria: hello"}'
```

### `POST /clean?format=csv`

Mesmo corpo, mas a resposta vem em CSV com colunas `timestamp,sender,kind,text`.

## Limites e erros conhecidos

- Limite local: 5 MB por envio.
- Conteúdo vazio retorna erro.
- Se nenhuma mensagem for reconhecida, retorna erro pedindo conferir o formato.
- Telegram precisa ser JSON com lista `messages`.
- A anonimização cobre padrões comuns, mas não é garantia absoluta de remover todo dado pessoal escrito livremente na conversa. Antes de compartilhar, revisar.
- Ainda não há conta, chave de acesso, cobrança, limite por plano, painel ou hospedagem pública.

## Regras de privacidade para a versão vendável

1. Anonimização ligada por padrão nas demonstrações e exemplos.
2. Não guardar conversa bruta por padrão na versão hospedada.
3. Guardar só contagem de uso necessária para cobrança e suporte.
4. Termos claros: só enviar conversa que o comprador tem direito de processar.
5. Página pública deve avisar para não colar conversa privada em demo.
6. Antes de publicar, Lucas aprova hospedagem, conta de recebimento, preço e texto de privacidade/termos.
