# src/paths.py — пути проекта (как в лекции 12)
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
FIG = ROOT / "reports" / "figures"
Path(__file__).resolve().parents[1]