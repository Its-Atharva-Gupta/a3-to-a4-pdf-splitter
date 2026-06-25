# A3 to A4 PDF Splitter

Splits an A3 PDF page into two A4 PDF pages (left half and right half) using [pypdf](https://pypdf.readthedocs.io/).

## Usage

1. Install the dependency:

```bash
pip install pypdf
```

2. Place your A3 PDF in the same directory as the script and name it `your_a3_document.pdf` (or edit the `input_path` variable in the script).

3. Run the script:

```bash
python split_a3_to_a4.py
```

4. The output `split_a4.pdf` will contain two A4 pages (left and right halves of the original A3 page).

## How it works

The script takes the first page of the input PDF, computes its midpoint along the width, and creates two new pages — one cropped to the left half and one cropped to the right half. Both halves are combined into a single output PDF.

## Requirements

- Python 3.6+
- [pypdf](https://pypi.org/project/pypdf/) >= 3.0.0

## License

MIT
