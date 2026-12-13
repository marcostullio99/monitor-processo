> **Nota:** este projeto de estudo evoluiu para o [`pharma-anomaly-monitor`](https://github.com/marcostullio99/pharma-anomaly-monitor), que inclui testes automatizados e integracao continua (CI). Este repositorio fica mantido como registro da versao original (v0.1).

# Monitor de Processo com Detecção de Anomalias

Projeto de estudo que junta **automação industrial** e **Python**: monitorar a temperatura de um biorreator (processo farmacêutico) e detectar automaticamente leituras fora do padrão.

![Gráfico do monitor](grafico_monitor.png)

## Como funciona (v0.1)
1. Lê as leituras de um CSV (ou gera dados simulados de 24h, uma leitura a cada 5 min)
2. Calcula os limites de controle estatístico (média ± 3 desvios padrão)
3. Marca como anomalia tudo que sai dos limites
4. Gera um relatório no terminal e um gráfico

## Como reproduzir a v0.1

Na raiz do repositório, instale o Matplotlib e crie uma pasta separada para os arquivos gerados.

```bash
python -m pip install matplotlib
mkdir reproducao
cd reproducao
python ../monitor.py
```

O programa lê `dados_biorreator.csv` na pasta atual. Se o arquivo estiver ausente, gera 288 leituras simuladas. Para usar a amostra do repositório, copie `dados_biorreator.csv` para `reproducao` antes de executar o programa. O CSV usa o cabeçalho `timestamp,temperatura`, com horários no formato `AAAA-MM-DD HH:MM` e ponto decimal na temperatura.

Cada execução grava `grafico_monitor.png` na pasta atual e substitui qualquer PNG com esse nome. Executar em `reproducao` preserva o gráfico versionado na raiz.

## Ideias registradas na v0.1
- [ ] Ler dados de mais variáveis (pressão, pH, oxigênio dissolvido)
- [ ] Alertas em tempo real
- [ ] API com Django para consultar o histórico
- [ ] Dashboard web

## O que usei dos cursos da Alura
- Funções, listas e tuplas
- Tratamento de exceções (try/except) na leitura do arquivo
- Leitura e escrita de CSV
- Versionamento com Git e GitHub
