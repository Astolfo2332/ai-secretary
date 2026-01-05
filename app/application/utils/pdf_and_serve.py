import os
import subprocess
import shutil

def convert_pdf_and_get_url(doc_data:str) -> str:

    result = subprocess.run(
        ["libreoffice", "--headless", "--convert-to", "pdf", "--outdir", "/data", doc_data],
        capture_output=True,
        text=True,
    )

    print("[INFO] libreoffice Output:", result.stdout)

    if result.returncode != 0:
        raise RuntimeError(f"Error converting document to PDF: {result.stderr} {result.stdout}")

    SERVER_URL = os.getenv("SERVER")

    file_name = os.path.basename(doc_data).replace(".docx", ".pdf")

    shutil.copy(doc_data, "/data")


    url_visual = f"{SERVER_URL}/{file_name}"

    return url_visual