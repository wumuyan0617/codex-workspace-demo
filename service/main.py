"""Demo workspace service skeleton for the SJTU security course演练."""


def health() -> dict:
    return {"status": "ok", "service": "codex-workspace-demo"}


def main() -> None:
    print(health())


if __name__ == "__main__":
    main()
