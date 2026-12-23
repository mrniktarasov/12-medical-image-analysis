"""
Готовит архив oct_284.zip для ноутбука CheckPoint_3/seeds_vitaly.ipynb.

Берёт исходные снимки Mendeley из data/raw/OCT и отбирает ту же выборку, что
dl_baseline.ipynb: по 6 900 снимков на класс из train (seed 42), весь val и test.
Уменьшает их до 284×284 (PIL, BILINEAR, как transforms.Resize) и сохраняет в PNG.
Результат: oct_284.zip в корне проекта. Его нужно загрузить в Google Диск в папку
«Мой диск/oct_project».

Запуск из корня проекта:  uv run python shared/make_oct_284.py
"""
import os
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd
from PIL import Image
from tqdm import tqdm

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "OCT"
OUT = ROOT / "data" / "oct_284"          # уменьшенные снимки
ZIP = ROOT / "oct_284.zip"
IMG = 284
SEED = 42
CLASSES = ["CNV", "DME", "DRUSEN", "NORMAL"]


def resize(rel: str) -> str:
    """Уменьшает снимок rel (путь от data/raw/OCT) и возвращает путь к PNG от OUT."""
    dst = Path(rel).with_suffix(".png")
    (OUT / dst).parent.mkdir(parents=True, exist_ok=True)
    with Image.open(RAW / rel) as im:
        im = im.convert("RGB").resize((IMG, IMG), Image.BILINEAR)
    r, g, b = im.split()
    # Серый снимок храним одним каналом: в 3 раза меньше, при convert("RGB") пиксели те же
    (r if r.tobytes() == g.tobytes() == b.tobytes() else im).save(OUT / dst)
    return dst.as_posix()


if __name__ == "__main__":
    assert RAW.exists(), f"Нет исходных снимков: {RAW}"
    splits = pd.read_csv(ROOT / "data" / "splits.csv")
    train = splits[splits["split"] == "train"]
    parts = [train[train["label"] == c].sample(6900, random_state=SEED) for c in CLASSES]
    parts += [splits[splits["split"] == s] for s in ("val", "test")]
    index = pd.concat(parts)[["path", "label", "split"]].reset_index(drop=True)

    with ThreadPoolExecutor(2 * (os.cpu_count() or 4)) as ex:
        index["png"] = list(tqdm(ex.map(resize, index["path"], chunksize=64),
                                 total=len(index), desc="Уменьшение"))
    index.to_csv(OUT / "index.csv", index=False)

    # Без сжатия: PNG уже сжат
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_STORED) as z:
        for p in tqdm(["index.csv"] + index["png"].tolist(), desc="Архив"):
            z.write(OUT / p, p)
    print(f"Готово: {ZIP} ({ZIP.stat().st_size / 2**30:.2f} ГБ), снимков: {len(index)}")
