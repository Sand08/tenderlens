from pypdf import PdfReader          # library that reads PDF files

CHUNK_SIZE = 300                    # max characters per chunk
OVERLAP = 200                        # characters repeated between chunks

def load_pages(path):
    reader = PdfReader(path)         # open the PDF
    pages = []                       # we'll collect (page_number, text) here
    for i, page in enumerate(reader.pages):   # loop over pages, i starts at 0
        text = page.extract_text() or ""      # get the page's text ("" if empty/scanned)
        pages.append((i + 1, text))           # store with human page number (1, 2, 3…)
    return pages

def chunk_page(page_number, text):
    chunks = []
    start = 0                                  # where the current chunk begins
    while start < len(text):                   # until we reach the end of the text
        end = start + CHUNK_SIZE               # where this chunk ends
        chunks.append({"page": page_number, "text": text[start:end]})  # slice + remember page
        start = end - OVERLAP                  # step forward, but back up by the overlap
    return chunks

if __name__ == "__main__":                     # runs only when you run this file directly
    pages = load_pages("data/raw/sample.pdf")
    all_chunks = []
    for page_number, text in pages:
        all_chunks.extend(chunk_page(page_number, text))   # add this page's chunks to the list
    print(f"{len(pages)} pages -> {len(all_chunks)} chunks")
    print("First chunk:", all_chunks[0])