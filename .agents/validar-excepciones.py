import json
import os
import re
import sys

# Tokenizer to strip Java comments and neutralize string/char literals
# so examples inside comments or strings do not cause false positives,
# while comment-only catch blocks are properly detected as empty.
TOKEN_RE = re.compile(
    r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|//[^\n]*|/\*[\s\S]*?\*/'
)

EMPTY_CATCH_RE = re.compile(r"\bcatch\s*\([^)]*\)\s*\{\s*\}")
THROWABLE_CATCH_RE = re.compile(
    r"\bcatch\s*\([^)]*\b(?:java\.lang\.)?Throwable\b[^)]*\)"
)
ERROR_CATCH_RE = re.compile(
    r"\bcatch\s*\([^)]*\b(?:java\.lang\.)?Error\b[^)]*\)"
)


def responder(decision: str, reason: str = "") -> None:
    salida = {"decision": decision}
    if reason:
        salida["reason"] = reason
    sys.stdout.write(json.dumps(salida, ensure_ascii=True))
    sys.stdout.flush()


def limpiar_codigo_java(codigo: str) -> str:
    def reemplazar(match: re.Match) -> str:
        texto = match.group(0)
        if texto.startswith('"'):
            return '""'
        if texto.startswith("'"):
            return "''"
        return " "

    return TOKEN_RE.sub(reemplazar, codigo)


def extraer_fragmentos(tool_name: str, args: dict) -> list[str]:
    if tool_name == "write_file":
        contenido = args.get("Content")
        return [contenido] if isinstance(contenido, str) else []

    if tool_name == "edit_file":
        fragmentos: list[str] = []
        reemplazo = args.get("Replacement")
        if isinstance(reemplazo, str):
            fragmentos.append(reemplazo)
        edits = args.get("Edits")
        if isinstance(edits, list):
            for edit in edits:
                if isinstance(edit, dict):
                    rep = edit.get("Replacement")
                    if isinstance(rep, str):
                        fragmentos.append(rep)
        return fragmentos

    return []


def detectar_infracciones(fragmentos: list[str]) -> list[str]:
    infracciones: list[str] = []

    for fragmento in fragmentos:
        limpio = limpiar_codigo_java(fragmento)

        if EMPTY_CATCH_RE.search(limpio):
            msg = "contiene un bloque catch vacio (no silencies excepciones)"
            if msg not in infracciones:
                infracciones.append(msg)

        if THROWABLE_CATCH_RE.search(limpio):
            msg = "contiene una captura generica catch (Throwable ...)"
            if msg not in infracciones:
                infracciones.append(msg)

        if ERROR_CATCH_RE.search(limpio):
            msg = "contiene una captura generica catch (Error ...)"
            if msg not in infracciones:
                infracciones.append(msg)

    return infracciones


def main() -> None:
    try:
        raw = sys.stdin.read()
        if not raw.strip():
            responder("allow")
            return
        payload = json.loads(raw)
    except (json.JSONDecodeError, OSError):
        responder("allow")
        return

    if not isinstance(payload, dict):
        responder("allow")
        return

    tool_call = payload.get("toolCall")
    if not isinstance(tool_call, dict):
        responder("allow")
        return

    tool_name = tool_call.get("name", "")
    args = tool_call.get("args")
    if tool_name not in ("edit_file", "write_file") or not isinstance(args, dict):
        responder("allow")
        return

    ruta = args.get("Path", "")
    if not isinstance(ruta, str) or not ruta.lower().endswith(".java"):
        responder("allow")
        return

    fragmentos = extraer_fragmentos(tool_name, args)
    if not fragmentos:
        responder("allow")
        return

    infracciones = detectar_infracciones(fragmentos)
    if infracciones:
        nombre = os.path.basename(ruta) or ruta
        detalle = "; ".join(infracciones)
        responder(
            "deny",
            f"[Hook] Detuve la edicion de {nombre}: {detalle}. "
            "Usa excepciones especificas y proporciona un manejo o mensaje de error comprensible.",
        )
        return

    responder("allow")


if __name__ == "__main__":
    main()
