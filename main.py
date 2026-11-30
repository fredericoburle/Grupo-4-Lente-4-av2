"""Rec Move — Um passe, muitos modais (v0.2). Projeto Lentes · Grupo 4.

Programa de terminal. Execute:  python main.py
Protótipo educacional: dados fictícios, cadastrados previamente; sem tempo real,
pagamento ou reserva.
"""
import sys

import regras as R

LARGURA = 66


def linha(saida, texto=""):
    saida(texto)


def mostrar_locais(saida):
    linha(saida, "Locais disponíveis:")
    for i, local in enumerate(R.LOCAIS, start=1):
        linha(saida, "  {}. {}".format(i, local["nome"]))


def pedir_local(rotulo, entrada, saida):
    """Repete até receber um local válido; retorna o id ou None se o usuário digitar 0."""
    while True:
        texto = entrada("{} (número ou nome, 0 para voltar): ".format(rotulo)).strip()
        if texto == "0":
            return None
        local = R.resolver_local(texto)
        if local is not None:
            return local
        linha(saida, "  ! Opção não reconhecida. Escolha uma das opções da lista.")


def mostrar_alternativas(lista, escolhida_id, saida):
    linha(saida, "-" * LARGURA)
    linha(saida, "{:<4}{:<27}{:>10}{:>10}  {}".format("Nº", "Modal", "Custo", "Tempo", "Lotação"))
    linha(saida, "-" * LARGURA)
    for i, r in enumerate(lista, start=1):
        marca = "*" if r["id"] == escolhida_id else " "
        linha(saida, "{:<4}{:<27}{:>10}{:>10}  {}{}".format(
            str(i) + ".", r["modal"], R.formatar_moeda(r["custo_centavos"]),
            R.formatar_tempo(r["tempo_min"]), R.ROTULOS_LOTACAO[r["lotacao"]],
            "  <- escolhida" if marca == "*" else ""))
    linha(saida, "-" * LARGURA)


def menu_resultado(consulta, rotas, entrada, saida):
    criterio = "padrao"
    escolhida_id = None
    nomes = {"padrao": "ordem cadastrada", "custo": "menor custo", "tempo": "menor tempo"}
    while True:
        lista = R.ordenar_rotas(rotas, criterio)
        linha(saida)
        linha(saida, "{} -> {}  ({} alternativa(s), {})".format(
            R.nome_do_local(consulta[0]), R.nome_do_local(consulta[1]), len(lista), nomes[criterio]))
        mostrar_alternativas(lista, escolhida_id, saida)
        linha(saida, "Valores cadastrados (fictícios); não são dados em tempo real.")
        linha(saida, "[1] Ordem cadastrada  [2] Menor custo  [3] Menor tempo  [4] Escolher  [0] Nova consulta")
        op = entrada("Opção: ").strip()
        if op == "0":
            return
        elif op == "1":
            criterio = "padrao"
        elif op == "2":
            criterio = "custo"
        elif op == "3":
            criterio = "tempo"
        elif op == "4":
            n = entrada("Número da alternativa (1 a {}): ".format(len(lista))).strip()
            if n.isdigit() and 1 <= int(n) <= len(lista):
                r = R.escolher_rota(lista, lista[int(n) - 1]["id"])["rota"]
                escolhida_id = r["id"]
                linha(saida)
                linha(saida, "Alternativa escolhida: {} · {} · {} · Lotação: {}".format(
                    r["modal"], R.formatar_moeda(r["custo_centavos"]),
                    R.formatar_tempo(r["tempo_min"]), R.ROTULOS_LOTACAO[r["lotacao"]]))
                linha(saida, "(Apenas uma seleção no protótipo: sem compra, reserva ou pagamento.)")
            else:
                linha(saida, "  ! Número inválido.")
        else:
            linha(saida, "  ! Opção inválida.")


def consultar(entrada, saida):
    linha(saida)
    mostrar_locais(saida)
    origem = pedir_local("Origem", entrada, saida)
    if origem is None:
        return
    destino = pedir_local("Destino", entrada, saida)
    if destino is None:
        return
    res = R.consultar_rotas(origem, destino)
    if not res["ok"]:
        linha(saida, "  ! " + res["mensagem"])
        return
    if not res["rotas"]:
        linha(saida, "  ! " + res["mensagem"])
        return
    menu_resultado((origem, destino), res["rotas"], entrada, saida)


def executar(entrada=input, saida=print):
    linha(saida, "=" * LARGURA)
    linha(saida, "Rec Move — Um passe, muitos modais")
    linha(saida, "Protótipo educacional v0.2 · dados fictícios · sem tempo real")
    linha(saida, "=" * LARGURA)
    while True:
        linha(saida)
        linha(saida, "[1] Consultar rotas   [0] Sair")
        try:
            op = entrada("Opção: ").strip()
        except EOFError:
            op = "0"
        if op == "1":
            try:
                consultar(entrada, saida)
            except EOFError:
                return
        elif op == "0":
            linha(saida, "Até logo!")
            return
        else:
            linha(saida, "  ! Opção inválida.")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # acentos corretos em terminais Windows
    executar()
