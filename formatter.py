def formatar_RS(numero: float) -> str:
    formatado: str = "R$ "+str(round(numero,2)).replace('.',',')
    if numero - round(numero) == 0:
        formatado = formatado + ',00'
    return formatado

def porcentagem(numero: float) -> str:
    return f"{numero:.2%}".replace('.',',')