# Exercício 4.2 — Servidor MCP para a lista de tarefas

Edvard Rodrigo Sousa Correa · IDP-TD 2026

O [cliente de teste](cliente_teste.py) inicia o [servidor MCP](servidor_mcp.py) como processo local e conversa com ele pela entrada e pela saída padrão (stdio). O servidor usa HTTP para acessar a [API do exercício 4.1](https://github.com/edvardcorrea/exercicio-41). Somente a API mantém as tarefas em memória.

## Ferramentas

| Chamada MCP | Requisição à API | Resultado |
|---|---|---|
| `criar_tarefa(titulo)` | `POST /tarefas` | Tarefa com ID, título e estado inicial pendente |
| `listar_tarefas()` | `GET /tarefas` | Lista de todas as tarefas, inclusive as concluídas |

## Execução no PowerShell

Use Python 3.12 e dois terminais. Os comandos abaixo criam um ambiente virtual separado em cada projeto.

**Terminal A • Na pasta do exercício 4.1**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Mantenha este terminal aberto. Confira se [a rota de saúde](http://localhost:8000/health) responde com `{"status":"ok"}`.

**Terminal B • Na pasta do exercício 4.2**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe cliente_teste.py
```

O cliente usa o mesmo interpretador para iniciar o servidor. Ele descobre as ferramentas, cria uma tarefa e verifica se ela aparece na lista. A saída padrão contém um único objeto JSON. Com a API recém-iniciada, o resultado esperado é:

```json
{
  "tools": ["criar_tarefa", "listar_tarefas"],
  "criar_resultado": {"id": 1, "titulo": "tarefa via mcp", "concluida": false},
  "listar_resultado": [{"id": 1, "titulo": "tarefa via mcp", "concluida": false}]
}
```

Cada execução cria uma nova tarefa. Encerrar o cliente também encerra o servidor MCP. A lista permanece disponível até reiniciar a API do terminal A.

## Validação

Com o autograde autenticado, a API ativa e o terminal B na pasta que contém o [marcador](.autograde-exercise), execute:

```powershell
$env:Path = "$PWD\.venv\Scripts;$env:Path"
autograde validar 4.2
```

O ajuste vale para esse terminal e faz o avaliador encontrar o Python com as [dependências](requirements.txt) instaladas. Consulte o [tutorial da disciplina](https://github.com/alexlopespereira/idp_governodigital/blob/main/exercicios/tutorial_4.2.md) para os critérios de correção.

## Reflexão — O que o MCP abstraiu?

Ao chamar `criar_tarefa(titulo)`, o agente só informa o título, pois o servidor MCP conhece o endereço da API, escolhe o método POST e monta o corpo JSON da requisição.
