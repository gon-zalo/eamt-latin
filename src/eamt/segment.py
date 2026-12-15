def _segment(file, BoundaryDetector):

    lang = file.stem.split("-")[1]

    detector = BoundaryDetector(
        lang=lang, 
        external_lang_packs=["yasbd_la"], 
        preserve_quote_and_paren=True   
    )

    sentences = []
    for line in file.read_text().splitlines():
        res = detector.segment(line)
        for sent in res:
            sentences.append(sent)

    return sentences

def _save(sentences, output, file, Path):

    output_dir = Path(f"{output}/segments/")

    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)

    with open(output_dir / f"{file.name}", "w", encoding="utf-8") as f:
        for sent in sentences:
            f.write(f"{sent}\n")

def run(input, output): 
    from yasbd import BoundaryDetector
    from pathlib import Path

    input_ = Path(input)
    if input_.is_file() and input_.name.endswith(".txt"):
        print("Segmenting file")
        sentences = _segment(
            file=input_, 
            BoundaryDetector=BoundaryDetector
        )
        _save(
            sentences=sentences, 
            output=output, 
            file=input_,
            Path=Path
        )

    elif input_.is_dir():
        count = 0
        print("Segmenting directory")
        for element in input_.iterdir():
            if element.is_file() and element.name.endswith(".txt"):
                count += 1
                sentences = _segment(
                    element, 
                    BoundaryDetector=BoundaryDetector
                )
                _save(
                    sentences=sentences, 
                    output=output, 
                    file=element,
                    Path=Path
                )
                
        print(f"{count} files segmented")