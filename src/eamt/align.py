# src_file = Path("test/segments-Arcanum_Divinae-la.txt")
# tgt_file = Path("test/segments-Arcanum_Divinae-es.txt")
# tgt_file = Path("test/segments-The_Great_Encyclical_Letters_of_Pope_Leo_XIII_Christian_Marriage-en.txt")

def _align(src, tgt, max_align):
    from bertalign import Bertalign

    src_lines = src.read_text(encoding="utf-8")
    tgt_lines = tgt.read_text(encoding="utf-8")

    aligner = Bertalign(
        src_lines, 
        tgt_lines, 
        is_split=True, 
        max_align=max_align
    )
        
    aligner.align_sents()

    aligned_sents = []
    for src_ids, tgt_ids in aligner.result:
        src_line = " ".join(aligner.src_sents[i] for i in src_ids)
        tgt_line = " ".join(aligner.tgt_sents[i] for i in tgt_ids)
        aligned_sents.append((src_line, tgt_line))

    return aligned_sents

def _save(aligned_sents, output, Path, src_lang, tgt_lang, file_name):
    import csv

    output_dir = Path(f"{output}/aligned/")

    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)

    with open(output_dir / f"{file_name}-{tgt_lang}.csv", "w", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([f"{src_lang}", f"{tgt_lang}"])
        writer.writerows(aligned_sents)

def run(src_file, tgt_file, max_align, output):
    from pathlib import Path

    src = Path(src_file)
    tgt = Path(tgt_file)

    if src.is_file() and tgt.is_file() and src.name.endswith(".txt") and tgt.name.endswith(".txt"):
        print("Aligning pair")

        src_lang =  src.stem.split("-")[1]
        tgt_lang =  tgt.stem.split("-")[1]
        file_name = src.stem

        aligned_sents = _align(
            src=src, 
            tgt=tgt,
            max_align=max_align
        )
        
        _save(aligned_sents, output, Path, src_lang, tgt_lang, file_name)

    elif src.is_dir() and tgt.is_dir():
        count = 0
        print("Aligning directories")
        for src_element in src.iterdir():
            for tgt_element in tgt.iterdir():

                if src_element.is_file() and tgt_element.is_file() and src_element.name.endswith(".txt") and tgt_element.name.endswith(".txt"):
                    src_name = src_element.name.lower().split("-")[0]
                    tgt_name = tgt_element.name.lower().split("-")[0]

                    if src_name == tgt_name:
                        print(f"Match found: {src_name} | {tgt_name}")
                        count += 1

                        src_lang =  src_element.stem.split("-")[1]
                        tgt_lang =  tgt_element.stem.split("-")[1]
                        file_name = src_element.stem

                        aligned_sents = _align(
                            src=src_element,
                            tgt=tgt_element,
                            max_align=max_align
                        )

                        _save(aligned_sents, output, Path, src_lang, tgt_lang, file_name)

        print(f"{count} files aligned")