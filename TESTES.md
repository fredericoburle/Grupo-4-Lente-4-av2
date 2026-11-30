# Registro de testes — Rec Move (Python)

Preencher **após executar**. Não marque "Aprovado" sem confirmar o resultado esperado.

Automáticos: `python -m unittest -v` — anotar o resumo ("Ran N tests ... OK" ou falhas).

| Teste | Passos | Esperado | Observado | Situação | Responsável / evidência |
| --- | --- | --- | --- | --- | --- |
| T01 | `python main.py`; opção 1; origem 1; destino 2 | 5 alternativas cadastradas (Boa Viagem → Recife Antigo) | [preencher] | Não executado | [nome / print] |
| T01b | Informar origem inexistente (ex.: `marte`) | Mensagem de opção não reconhecida e nova pergunta | [preencher] | Não executado | [nome / print] |
| T01c | Origem = destino | "Origem e destino devem ser diferentes." | [preencher] | Não executado | [nome / print] |
| T02 | Conferir a tabela | Custo, tempo e lotação (vazio/moderado/lotado) em cada linha | [preencher] | Não executado | [nome / print] |
| T03 | Origem 3 (Centro), destino 1 (Boa Viagem) | "Não há rota cadastrada…" e volta ao menu | [preencher] | Não executado | [nome / print] |
| T03b | Opção 4 e escolher uma alternativa | Mensagem "Alternativa escolhida" e marca `<- escolhida` na tabela | [preencher] | Não executado | [nome / print] |
| T04 | Boa Viagem → Recife Antigo; opção 2 | R$ 3,00; 4,50; 4,50; 5,20; 22,00 | [preencher] | Não executado | [nome / print] |
| T05 | Mesmo trajeto; opção 3 | 25, 40, 40, 45, 55 min; as 5 visíveis (empate em 40 min) | [preencher] | Não executado | [nome / print] |
| T06 | Recife Antigo → Boa Viagem | 5 alternativas da volta | [preencher] | Não executado | [nome / print] |
| T07 | Digitar letras onde se espera número (menus, nº da alternativa) | "Opção inválida"/"Número inválido", sem travar | [preencher] | Não executado | [nome / print] |
| T08 | Opção 0 em cada tela | Volta ao nível anterior; no menu principal, "Até logo!" | [preencher] | Não executado | [nome / print] |

Sistema operacional, versão do Python e data da execução: [preencher]
