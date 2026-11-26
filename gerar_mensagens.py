import pyperclip
import time
import textwrap

# ==============================================================================
# TEMPLATE DO JAVASCRIPT (O código que será injetado no navegador)
# ==============================================================================
JS_TEMPLATE = """
// GRUPO {num_grupo} DE {total_grupos}
(async function() {{
    const MEU_TEXTO = `{texto_formatado}`;
    const DELAY = {delay_ms}; 
    
    // Separa e limpa
    const partes = MEU_TEXTO.split('###').map(p => p.trim()).filter(p => p.length > 0);
    
    if (partes.length === 0) return console.log("Nada para enviar.");

    const caixaTexto = document.activeElement;
    if (!caixaTexto || caixaTexto.getAttribute('contenteditable') !== 'true') {{
        return alert("ERRO: Clique na caixa de mensagem do WhatsApp antes de colar!");
    }}

    const esperar = (ms) => new Promise(resolve => setTimeout(resolve, ms));

    console.log(`Iniciando envio do GRUPO {num_grupo}...`);

    for (let i = 0; i < partes.length; i++) {{
        const textoAtual = partes[i];
        
        // Simula colagem/digitação
        caixaTexto.focus();
        document.execCommand('insertText', false, textoAtual);
        await esperar(300); 
        
        // Simula Enter
        const eventEnter = new KeyboardEvent('keydown', {{
            bubbles: true, cancelable: true, keyCode: 13, which: 13, key: 'Enter'
        }});
        caixaTexto.dispatchEvent(eventEnter);
        
        await esperar(DELAY);
    }}
    
    console.log("Grupo {num_grupo} finalizado!");
}})();
"""

def obter_texto_multilinha():
    print("="*60)
    print("COLE O TEXTO COMPLETO ABAIXO (Use %%% para separar grupos e ### para mensagens):")
    print("Digite 'FIM' em uma nova linha e dê Enter quando terminar.")
    print("="*60)
    
    linhas = []
    while True:
        try:
            linha = input()
            if linha.strip() == "FIM":
                break
            linhas.append(linha)
        except EOFError:
            break
    return "\n".join(linhas)

def formatar_trechos(texto_cru, limite_chars):
    """
    Recebe o texto de um grupo, separa por ###,
    verifica se algum trecho passa de 154 chars e quebra se necessário.
    Retorna o texto pronto para o JS.
    """
    # Separa as mensagens originais
    mensagens_originais = [m.strip() for m in texto_cru.split('###') if m.strip()]
    mensagens_finais = []

    for msg in mensagens_originais:
        if len(msg) <= limite_chars:
            mensagens_finais.append(msg)
        else:
            # Se for maior que o limite, quebra em pedaços menores sem cortar palavras
            sub_partes = textwrap.wrap(msg, width=limite_chars)
            mensagens_finais.extend(sub_partes)
            
    # Remonta o texto usando ### para o JS entender
    return "\n###\n".join(mensagens_finais)

def main():
    try:
        # 1. Configurações
        print("--- CONFIGURAÇÃO ---")
        try:
            delay_segundos = float(input("Delay entre mensagens (segundos) [Padrão: 1]: ") or 1)
            limite_chars = int(input("Limite de caracteres por mensagem [Padrão: 154]: ") or 154)
        except ValueError:
            print("Valor inválido. Usando padrões.")
            delay_segundos = 1
            limite_chars = 154

        delay_ms = int(delay_segundos * 1000)

        # 2. Input do Texto
        texto_completo = obter_texto_multilinha()
        
        # 3. Separação dos Grupos (%%%)
        grupos = [g.strip() for g in texto_completo.split('%%%') if g.strip()]
        
        total_grupos = len(grupos)
        print(f"\nDetectados {total_grupos} grupos de envio.")
        print("-" * 60)

        if total_grupos == 0:
            print("Nenhum grupo detectado (você usou '%%%'?). Encerrando.")
            return

        # 4. Loop de Processamento
        for i, grupo_texto in enumerate(grupos):
            indice = i + 1
            
            # Formata o texto do grupo atual (aplica limite de chars e poe ###)
            texto_formatado_js = formatar_trechos(grupo_texto, limite_chars)
            
            # Preenche o template JS
            codigo_final = JS_TEMPLATE.format(
                num_grupo=indice,
                total_grupos=total_grupos,
                texto_formatado=texto_formatado_js.replace('`', '\\`'), # Escapa crases se houver
                delay_ms=delay_ms
            )
            
            # Copia para o Clipboard
            pyperclip.copy(codigo_final)
            
            print(f"\n[GRUPO {indice}/{total_grupos}]")
            print(f">>> Código copiado para a Área de Transferência!")
            print(f"1. Vá no Console do Navegador (F12).")
            print(f"2. Cole (Ctrl+V) e dê Enter.")
            print(f"3. Espere o envio terminar.")
            
            if indice < total_grupos:
                input(f"\nQuando terminar o envio do grupo {indice}, pressione ENTER aqui para copiar o grupo {indice+1}...")
            else:
                print("\nTodos os grupos foram processados! Bom trabalho.")

    except KeyboardInterrupt:
        print("\nOperação cancelada.")

if __name__ == "__main__":
    main()