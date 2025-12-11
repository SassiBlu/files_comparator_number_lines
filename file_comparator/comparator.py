from pathlib import Path

def confronta_file(file1: str, file2: str) -> dict:
    """
    Confronta due file e ritorna un dizionario con le righe comuni
    e quelle presenti solo in ciascun file.
    """
    path1 = Path(file1)
    path2 = Path(file2)

    """
    Leggi i file come insiemi (set)
    """
    with path1.open(encoding="utf-8") as f1:
        righe1 = set(line.strip() for line in f1)

    with path2.open(encoding="utf-8") as f2:
        righe2 = set(line.strip() for line in f2)

    """
    Ritorna i risultati del confronto
    """
    return {
        "comuni": righe1 & righe2,
        "solo_file1": righe1 - righe2,
        "solo_file2": righe2 - righe1
    }

def stampa_risultati(risultati: dict, file1: str, file2: str) -> None:
    """
    Stampa i risultati del confronto tra i file.
    Stampa il numero di righe comuni e quelle uniche a ciascun file.
    """
    print(f"Righe comuni: {len(risultati['comuni'])}")
    print(f"Solo in {file1}: {len(risultati['solo_file1'])}")
    print(f"Solo in {file2}: {len(risultati['solo_file2'])}")
