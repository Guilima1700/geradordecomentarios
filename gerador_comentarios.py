# gerador_comentarios_avancado.py

def gerar_comentarios(codigo):
    linhas = codigo.split("\n")
    resultado = []

    for linha in linhas:
        linha_strip = linha.strip()

        if not linha_strip:
            resultado.append(linha)
            continue

        if linha_strip.startswith("def "):
            nome_funcao = linha_strip.split("(")[0].replace("def", "").strip()
            resultado.append(linha + f"  # Define a função '{nome_funcao}'")
        
        elif linha_strip.startswith("class "):
            nome_classe = linha_strip.split("(")[0].replace("class", "").strip().rstrip(":")
            resultado.append(linha + f"  # Define a classe '{nome_classe}'")
        
        elif linha_strip.startswith("import ") or linha_strip.startswith("from "):
            resultado.append(linha + "  # Importa biblioteca/módulo")
        
        elif "=" in linha_strip and not linha_strip.startswith(("if", "for", "while", "elif")):
            var = linha_strip.split("=")[0].strip()
            resultado.append(linha + f"  # Declaração/atribuição da variável '{var}'")
        
        elif linha_strip.startswith("for "):
            resultado.append(linha + "  # Loop for: percorre elementos em uma sequência")
        
        elif linha_strip.startswith("while "):
            resultado.append(linha + "  # Loop while: executa enquanto a condição for verdadeira")
        
        elif linha_strip.startswith("if "):
            resultado.append(linha + "  # Estrutura condicional: verifica se a condição é verdadeira")
        
        elif linha_strip.startswith("elif "):
            resultado.append(linha + "  # Estrutura condicional alternativa (elif)")
        
        elif linha_strip.startswith("else"):
            resultado.append(linha + "  # Estrutura condicional: caso contrário (else)")
        
        elif linha_strip.startswith("return "):
            resultado.append(linha + "  # Retorna o valor especificado para quem chamou a função")
        
        elif "print(" in linha_strip:
            resultado.append(linha + "  # Exibe informações na tela")
        
        else:
            resultado.append(linha)

    return "\n".join(resultado)


if __name__ == "__main__":
    print("=== Gerador Automático de Comentários (Versão Avançada) ===")
    print("Cole seu código abaixo (digite 'FIM' em uma linha para encerrar):")

    linhas = []
    while True:
        entrada = input()
        if entrada.strip().upper() == "FIM":
            break
        linhas.append(entrada)

    codigo_usuario = "\n".join(linhas)
    resultado = gerar_comentarios(codigo_usuario)

    print("\n--- Código com Comentários ---\n")
    print(resultado)
