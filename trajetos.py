"""Etapas e veículos fictícios do corredor demonstrado no Rec Move."""

ETAPAS = {
    "r01": [("Ônibus urbano B12", "Via Av. Boa Viagem e Av. Eng. José Estelita", 40)],
    "r02": [
        ("Ônibus alimentador B24", "Boa Viagem → Terminal Joana Bezerra", 27),
        ("Transferência", "Troca de veículo no terminal", 8),
        ("Ônibus urbano C08", "Terminal Joana Bezerra → Recife Antigo", 20),
    ],
    "r03": [
        ("Metrô M01", "Estação Shopping → Estação Recife", 20),
        ("Transferência", "Caminhada até a parada de ônibus", 7),
        ("Ônibus urbano C12", "Estação Recife → Recife Antigo", 18),
    ],
    "r04": [("Carro compacto A04", "Via Av. Domingos Ferreira e Av. Eng. José Estelita", 25)],
    "r05": [("Bicicleta compartilhada P05", "Via orla de Boa Viagem e região portuária", 40)],
    "r06": [("Ônibus urbano B12", "Via Av. Eng. José Estelita e Av. Boa Viagem", 45)],
    "r07": [
        ("Ônibus urbano C08", "Recife Antigo → Terminal Joana Bezerra", 23),
        ("Transferência", "Troca de veículo no terminal", 9),
        ("Ônibus alimentador B24", "Terminal Joana Bezerra → Boa Viagem", 28),
    ],
    "r08": [
        ("Ônibus urbano C12", "Recife Antigo → Estação Recife", 21),
        ("Transferência", "Caminhada até a plataforma do metrô", 8),
        ("Metrô M01", "Estação Recife → Estação Shopping", 21),
    ],
    "r09": [("Carro compacto A09", "Via Av. Eng. José Estelita e Av. Domingos Ferreira", 28)],
    "r10": [("Bicicleta compartilhada P10", "Via região portuária e orla de Boa Viagem", 40)],
}
