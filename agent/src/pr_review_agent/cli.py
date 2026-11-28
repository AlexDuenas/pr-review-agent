"""Punto de entrada del CLI. Fase 1.1 (desde el 14/12): enviar el diff a Claude
y devolver hallazgos en JSON con schema. De momento solo lee el diff."""
import sys


def read_diff(path: str | None) -> str:
    if path is None or path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else None
    diff = read_diff(path)
    print(f"Diff recibido: {len(diff.splitlines())} líneas. Revisión aún no implementada.")


if __name__ == "__main__":
    main()
