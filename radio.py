def localizar(faixas, codigo):
    resultado = []
    for faixa in faixas:
        if faixa["codigo"] == faixas["codigo"]:
            return 
        resultado.append(codigo)
    return None

print(localizar(faixas,"A7"))


def minutos_restantes(faixas):
    n_tocadas = []
    for faixa in faixas:
        if faixa["tocada"] == False:
            n_tocadas.append(faixa)
            minutos_restantes = sum(n_tocadas)
        return minutos_restantes
        
def registrar(faixas, texto):
    registro = texto.strip()
    if registro == "":
        return "pendente"
    
    if localizar(faixas) is None:
        try:


# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
#
# 2. Total após o primeiro envio e motivo:
#
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
#
