import re

NUMBER_PATTERN = re.compile(r"\d+\.|[IVXLCDM]+\.")
ENDING_PATTERN = re.compile(r"^(?:Dada en|Dated at|Datum)")
CITATION_PATTERN = re.compile(r"\s*\([^)]*(?:\d|\.)[^)]*\)")

def _remove_numbers(text):
    return NUMBER_PATTERN.sub("", text).strip()

def _remove_citation(text):
    return CITATION_PATTERN.sub("", text).strip()

def _preprocess(file):

    lines = file.read_text().splitlines()
    
    preprocessed = []
    for line in lines:
        cleaned = _remove_numbers(line)
        cleaned = _remove_citation(cleaned)
        if not cleaned or cleaned.isupper() or not cleaned.endswith("."):
            continue

        preprocessed.append(cleaned)

        if ENDING_PATTERN.match(cleaned):
                break
            
    return preprocessed
    
def _save(text, output, file, Path):
    
    output_dir = Path(f"{output}/preprocessed/")

    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)

    with open(output_dir / f"{file.name}", "w", encoding="utf-8") as f:
        for sent in text:
            f.write(f"{sent}\n")

def run(input, output):

    from pathlib import Path

    input_ = Path(input)
    if input_.is_file() and input_.name.endswith(".txt"):
        print("Preprocessing file")
        text = _preprocess(
            file=input_
        )
        _save(
            text=text, 
            output=output, 
            file=input_,
            Path=Path
        )

    elif input_.is_dir():
        count = 0
        print("Preprocessing directory")
        for element in input_.iterdir():
            if element.is_file() and element.name.endswith(".txt"):
                count += 1
                text = _preprocess(
                    element, 
                )
                _save(
                    text=text, 
                    output=output, 
                    file=element,
                    Path=Path
                )
                
        print(f"{count} files preprocessed")