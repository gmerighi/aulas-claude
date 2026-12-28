"""MCP de exemplo, só de leitura: responde quanto há no estoque da confeitaria. Não grava nada e não usa a internet."""
import csv, json, sys
from pathlib import Path
ARQ = Path(__file__).resolve().parent.parent / "loja/estoque.csv"
FERRAMENTA = {"name": "ver_estoque", "description": "Mostra a quantidade de cada item no estoque da confeitaria.",
              "inputSchema": {"type": "object", "properties": {}}, "annotations": {"readOnlyHint": True}}

def responder(m):
    if m["method"] == "initialize":
        return {"protocolVersion": m["params"]["protocolVersion"], "capabilities": {"tools": {}}, "serverInfo": {"name": "estoque", "version": "1.0.0"}}
    if m["method"] == "tools/list":
        return {"tools": [FERRAMENTA]}
    if m["method"] == "tools/call" and m["params"]["name"] == "ver_estoque":
        with ARQ.open(encoding="utf-8") as f:
            texto = "\n".join(f"{i['item']}: {i['quantidade']} {i['medida']}" for i in csv.DictReader(f, delimiter=";"))
        return {"content": [{"type": "text", "text": texto}]}
    if m["method"] == "ping":
        return {}

for linha in sys.stdin:
    m = json.loads(linha)
    if "id" not in m:
        continue
    r = responder(m)
    saida = {"jsonrpc": "2.0", "id": m["id"]}
    saida.update({"result": r} if r is not None else {"error": {"code": -32601, "message": "não existe aqui"}})
    print(json.dumps(saida, ensure_ascii=False), flush=True)
