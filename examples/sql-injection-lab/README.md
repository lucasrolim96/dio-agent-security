# Laboratório local: SQL Injection

Este exemplo usa SQLite em memória e contém apenas usuários fictícios. A versão `app.py` concatena as entradas à consulta de propósito; `app_fixed.py` usa parâmetros. Não há serviço de rede, dados reais ou dependências externas.

## Executar

Na pasta `examples/sql-injection-lab`, rode uma das versões:

```powershell
python app.py
```

```powershell
python app_fixed.py
```

Na versão vulnerável, para observar o problema no laboratório local, use `alice` como usuário e como senha digite:

```text
' OR '1'='1' -- 
```

Na versão corrigida, a mesma entrada é tratada como dado literal e não deve autenticar. A conta legítima de demonstração é `alice` com senha `correct-horse`.

## Conversar com o DIO Agent

Abra o terminal do harness na raiz do repositório e inicie o Hermes. Peça uma análise defensiva do arquivo `examples/sql-injection-lab/app.py`, informando que é um laboratório local seu. Peça que o agente:

1. aponte a evidência e explique a causa;
2. avalie impacto, probabilidade e severidade no contexto;
3. indique uma técnica MITRE ATT&CK apenas se houver uma correspondência apropriada;
4. sugira uma correção e um modo de validá-la em laboratório;
5. compare depois com `app_fixed.py`.

Ao documentar a atividade, capture evidências reais do agente analisando os dois arquivos. Não apresente uma análise simulada como se fosse uma execução do Hermes.

