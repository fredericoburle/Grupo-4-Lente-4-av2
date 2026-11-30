"""Rec Move — regras de negócio (sem entrada/saída de terminal).

Dados FICTÍCIOS, cadastrados previamente no próprio sistema.
Recorte de demonstração (A VALIDAR PELO GRUPO): trajeto Boa Viagem <-> Recife Antigo.
Centro e Derby são locais reconhecidos, mas sem rotas cadastradas (fora do recorte).
"""
import unicodedata

LOCAIS = [
    {"id": "boa-viagem", "nome": "Boa Viagem"},
    {"id": "recife-antigo", "nome": "Recife Antigo"},
    {"id": "centro", "nome": "Centro (Santo Antônio)"},
    {"id": "derby", "nome": "Derby"},
]

LOTACOES = ("vazio", "moderado", "lotado")
ROTULOS_LOTACAO = {"vazio": "Vazio", "moderado": "Moderado", "lotado": "Lotado"}


def _rota(id_, origem, destino, modal, custo_centavos, tempo_min, lotacao):
    return {"id": id_, "origem": origem, "destino": destino, "modal": modal,
            "custo_centavos": custo_centavos, "tempo_min": tempo_min, "lotacao": lotacao}


# custo_centavos e tempo_min são inteiros. Rotas de mão única (origem -> destino).
ROTAS = [
    # Ida: Boa Viagem -> Recife Antigo
    _rota("r01", "boa-viagem", "recife-antigo", "Ônibus (linha direta)", 450, 40, "moderado"),
    _rota("r02", "boa-viagem", "recife-antigo", "Ônibus com integração", 450, 55, "lotado"),
    _rota("r03", "boa-viagem", "recife-antigo", "Metrô + ônibus", 520, 45, "moderado"),
    _rota("r04", "boa-viagem", "recife-antigo", "Carona por aplicativo", 2200, 25, "vazio"),
    _rota("r05", "boa-viagem", "recife-antigo", "Bicicleta compartilhada", 300, 40, "vazio"),
    # Volta: Recife Antigo -> Boa Viagem
    _rota("r06", "recife-antigo", "boa-viagem", "Ônibus (linha direta)", 450, 45, "moderado"),
    _rota("r07", "recife-antigo", "boa-viagem", "Ônibus com integração", 450, 60, "lotado"),
    _rota("r08", "recife-antigo", "boa-viagem", "Metrô + ônibus", 520, 50, "vazio"),
    _rota("r09", "recife-antigo", "boa-viagem", "Carona por aplicativo", 2300, 28, "vazio"),
    _rota("r10", "recife-antigo", "boa-viagem", "Bicicleta compartilhada", 300, 40, "vazio"),
]


def _normalizar(texto):
    sem_acento = unicodedata.normalize("NFD", str(texto))
    sem_acento = "".join(c for c in sem_acento if unicodedata.category(c) != "Mn")
    return " ".join(sem_acento.lower().split())


def nome_do_local(id_, locais=None):
    for local in (locais if locais is not None else LOCAIS):
        if local["id"] == id_:
            return local["nome"]
    return None


def resolver_local(texto, locais=None):
    """RF01/RF02: aceita o número da lista ou o nome do local. Retorna o id ou None."""
    base = locais if locais is not None else LOCAIS
    t = str(texto).strip()
    if not t:
        return None
    if t.isdigit():
        n = int(t)
        return base[n - 1]["id"] if 1 <= n <= len(base) else None
    alvo = _normalizar(t)
    for local in base:
        if alvo == _normalizar(local["nome"]) or alvo == _normalizar(local["id"].replace("-", " ")):
            return local["id"]
    return None


def validar_consulta(origem_id, destino_id, locais=None):
    """RF02/RN01: origem e destino precisam ser opções cadastradas e diferentes."""
    if not origem_id:
        return {"ok": False, "campo": "origem", "mensagem": "Informe a origem."}
    if nome_do_local(origem_id, locais) is None:
        return {"ok": False, "campo": "origem", "mensagem": "Origem não reconhecida. Escolha uma das opções da lista."}
    if not destino_id:
        return {"ok": False, "campo": "destino", "mensagem": "Informe o destino."}
    if nome_do_local(destino_id, locais) is None:
        return {"ok": False, "campo": "destino", "mensagem": "Destino não reconhecido. Escolha uma das opções da lista."}
    if origem_id == destino_id:
        return {"ok": False, "campo": "destino", "mensagem": "Origem e destino devem ser diferentes."}
    return {"ok": True}


def consultar_rotas(origem_id, destino_id, locais=None, rotas=None):
    """RF03/RN02/RF06: só rotas cadastradas; lista vazia = ausência de rota."""
    v = validar_consulta(origem_id, destino_id, locais)
    if not v["ok"]:
        return {"ok": False, "campo": v["campo"], "mensagem": v["mensagem"], "rotas": []}
    base = rotas if rotas is not None else ROTAS
    lista = [dict(r) for r in base if r["origem"] == origem_id and r["destino"] == destino_id]
    if not lista:
        return {"ok": True, "rotas": [],
                "mensagem": "Não há rota cadastrada para a origem e o destino informados."}
    return {"ok": True, "rotas": lista, "mensagem": ""}


def ordenar_rotas(lista, criterio):
    """RF07/RF08/RN07–RN09: só muda a ordem; não altera dados; empates permanecem (sorted é estável)."""
    campo = {"custo": "custo_centavos", "tempo": "tempo_min"}.get(criterio)
    if campo is None:
        return list(lista)
    return sorted(lista, key=lambda r: r[campo])


def escolher_rota(lista, rota_id):
    """RF05/RN05: seleção dentro do protótipo; sem compra, reserva ou pagamento."""
    for r in lista:
        if r["id"] == rota_id:
            return {"ok": True, "rota": r}
    return {"ok": False, "mensagem": "Alternativa não encontrada na consulta atual."}


def formatar_moeda(centavos):
    reais, cent = divmod(centavos, 100)
    return "R$ {},{:02d}".format("{:,}".format(reais).replace(",", "."), cent)


def formatar_tempo(minutos):
    if minutos < 60:
        return "{} min".format(minutos)
    h, m = divmod(minutos, 60)
    return "{} h".format(h) if m == 0 else "{} h {} min".format(h, m)
