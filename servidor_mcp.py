"""Ferramentas MCP para a API local de tarefas do exercício 4.1."""

import httpx
from mcp.server.fastmcp import FastMCP

API = "http://localhost:8000"
# O avaliador reúne stdout e stderr. Evite logs informativos junto ao JSON.
mcp = FastMCP("tarefas-mcp", log_level="WARNING")


@mcp.tool()
async def criar_tarefa(titulo: str) -> dict:
    """Cria uma tarefa pendente com o título informado e retorna seus dados."""
    async with httpx.AsyncClient(base_url=API, timeout=10, trust_env=False) as cliente:
        resposta = await cliente.post("/tarefas", json={"titulo": titulo})
        resposta.raise_for_status()
        return resposta.json()


@mcp.tool()
async def listar_tarefas() -> list:
    """Lista todas as tarefas armazenadas na API, inclusive as concluídas."""
    async with httpx.AsyncClient(base_url=API, timeout=10, trust_env=False) as cliente:
        resposta = await cliente.get("/tarefas")
        resposta.raise_for_status()
        return resposta.json()


if __name__ == "__main__":
    mcp.run(transport="stdio")
