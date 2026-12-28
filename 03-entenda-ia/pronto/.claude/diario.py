"""Hook: anota num diário cada arquivo que o Claude gravou. Só escreve em diario.txt."""
import datetime, json, os, sys
d = json.load(sys.stdin); raiz = os.environ.get("CLAUDE_PROJECT_DIR", ".")
arq = os.path.relpath(d.get("tool_input", {}).get("file_path", "?"), raiz)
with open(os.path.join(raiz, "diario.txt"), "a", encoding="utf-8") as f:
    f.write(f"{datetime.datetime.now():%d/%m/%Y %H:%M}  {arq}\n")
