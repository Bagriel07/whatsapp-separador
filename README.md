# whatsapp-separador

Página para dividir um texto longo em mensagens curtas, separar essas mensagens em grupos e gerar, para cada grupo, um script que as envia uma por uma no WhatsApp Web.

**Usar online:** https://bagriel07.github.io/whatsapp-separador/

## Como usar

1. Abra o link acima, ou o `index.html` no navegador (é só dar dois cliques, não precisa instalar nada). A pasta `css` precisa estar junto, porque ela tem o visual (design system MUSGO).
2. Cole o texto. As mensagens e os grupos aparecem na hora.
3. No WhatsApp Web, abra a conversa e clique na caixa de mensagem.
4. Na página, clique em **Copiar grupo**.
5. No WhatsApp Web, aperte **F12**, vá na aba **Console**, cole (Ctrl+V) e dê Enter.
6. Espere terminar e repita com o próximo grupo.

## Regras da separação

- Cada mensagem tem no máximo **154 caracteres** (dá para mudar), e nenhuma palavra é cortada.
- As mensagens são divididas em **6 grupos** (dá para mudar), o mais igual possível. As sobras vão para os últimos grupos, por exemplo 25 mensagens viram 4, 4, 4, 4, 4 e 5.
- Quando dá, a mensagem termina no fim de uma frase em vez de no meio. Isso pode ser desligado.
- `###` no texto força uma mensagem nova e `%%%` força um grupo novo.
- O texto e o progresso ficam salvos no navegador.

## `gerar_mensagens.py`

É a versão antiga, de terminal. Ela recebe um texto que já vem separado com `###` (entre mensagens) e `%%%` (entre grupos) e copia o script de cada grupo para a área de transferência. Precisa do `pyperclip` (`pip install pyperclip`). O botão **Copiar com ### / %%%** da página gera esse formato.
