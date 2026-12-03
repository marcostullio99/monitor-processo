> **Nota:** este projeto de estudo evoluiu para o [`pharma-anomaly-monitor`](https://github.com/marcostullio99/pharma-anomaly-monitor), que inclui testes automatizados e integracao continua (CI). Este repositorio fica mantido como registro da versao original (v0.1).

# Monitor de Processo com Detecção de Anomalias

Projeto de estudo que junta **automação industrial** e **Python**: monitorar a temperatura de um biorreator (processo farmacêutico) e detectar automaticamente leituras fora do padrão.

![Gráfico do monitor](grafico_monitor.png)

## Como funciona (v0.1)
1. Lê as leituras de um CSV (ou gera dados simulados de 24h, uma leitura a cada 5 min)
2. Calcula os limites de controle estatístico (média ± 3 desvios padrão)
3. Marca como anomalia tudo que sai dos limites
4. Gera um relatório no terminal e um gráfico

## Como rodar
```bash
pip install matplotlib
python monitor.py
```

## Próximos passos
- [ ] Ler dados de mais variáveis (pressão, pH, oxigênio dissolvido)
- [ ] Alertas em tempo real
- [ ] API com Django para consultar o histórico
- [ ] Dashboard web

## O que usei dos cursos da Alura
- Funções, listas e tuplas
- Tratamento de exceções (try/except) na leitura do arquivo
- Leitura e escrita de CSV
- Versionamento com Git e GitHub
