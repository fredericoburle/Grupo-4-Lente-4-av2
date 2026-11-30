# Rec Move — Interface Web

Interface gráfica em Streamlit para o protótipo Rec Move. A aplicação reutiliza `regras.py`, preservando as regras de negócio e os dados fictícios do projeto.

## Requisitos
- Python 3.10 ou superior
- Conexão com a internet apenas para instalar o Streamlit (a aplicação não consulta dados externos).

## Executar no Windows
1. Extraia o arquivo ZIP.
2. Abra o terminal dentro da pasta `rec_move_interface`.
3. (Opcional, recomendado) Crie um ambiente virtual:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
4. Instale a dependência:
   ```bash
   pip install -r requirements.txt
   ```
5. Inicie a interface:
   ```bash
   streamlit run app.py
   ```
6. O navegador abrirá o Rec Move. Se não abrir automaticamente, acesse o endereço local informado no terminal.

## Testes
Para executar os testes existentes:
```bash
python -m unittest -v
```

## Fluxo para a apresentação

1. Consulte Boa Viagem → Recife Antigo ou o sentido inverso.
2. Compare tarifa, duração e lotação. Em **Ver trajeto e veículos**, confira cada trecho e transferência.
3. Clique em **Revisar esta rota** e depois em **Confirmar rota e ir para pagamento**.
4. Na tela de pagamento, confira o total e clique em **Simular pagamento via Pix**. A tela final exibe a rota e o código de confirmação. O Pix é o único meio de pagamento do protótipo.

## Escopo

Os dados de rota, tarifa, lotação, duração e veículo são fictícios. Os trajetos do protótipo cobrem o corredor Boa Viagem ↔ Recife Antigo. Centro e Derby podem ser selecionados para demonstrar a mensagem de rota indisponível. O pagamento é simulado, sem cobrança ou coleta de dados bancários, e a confirmação dura apenas durante a sessão.
