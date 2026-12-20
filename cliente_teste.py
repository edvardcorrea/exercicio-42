"""Executa o servidor local e emite um único JSON com os resultados reais."""

import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def ler_resultado(resposta, *, lista=False):
    """Aceita JSON estruturado ou os blocos de texto do transporte MCP."""
    if resposta.isError:
        raise RuntimeError(f"Falha na ferramenta MCP: {resposta.content}")

    dados = getattr(resposta, "structuredContent", None)
    if dados is not None:
        if isinstance(dados, dict) and set(dados) == {"result"}:
            return dados["result"]
        return dados

    itens = [json.loads(bloco.text) for bloco in resposta.content]
    if lista:
        if len(itens) == 1 and isinstance(itens[0], list):
            return itens[0]
        return itens
    if len(itens) != 1:
        raise ValueError("Esperava uma única tarefa criada.")
    return itens[0]


async def main() -> dict:
    servidor = Path(__file__).with_name("servidor_mcp.py").resolve()
    params = StdioServerParameters(command=sys.executable, args=[str(servidor)])
    async with stdio_client(params) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()
            ferramentas = await sessao.list_tools()
            nomes = sorted(tool.name for tool in ferramentas.tools)
            titulo = "tarefa via mcp"
            criada = ler_resultado(
                await sessao.call_tool("criar_tarefa", {"titulo": titulo})
            )
            tarefas = ler_resultado(
                await sessao.call_tool("listar_tarefas", {}), lista=True
            )
            if not isinstance(tarefas, list) or criada not in tarefas:
                raise ValueError("A tarefa criada não apareceu na listagem da API.")
            return {
                "tools": nomes,
                "criar_resultado": criada,
                "listar_resultado": tarefas,
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main())))
