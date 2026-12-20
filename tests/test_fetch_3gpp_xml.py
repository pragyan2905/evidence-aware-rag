import os
import sys
import zipfile
from unittest.mock import patch

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "existing_application", "scripts"))

import fetch_3gpp


def test_xml_fallback_preserves_tabs_and_line_breaks(tmp_path):
    xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:body>'
        '<w:p><w:r><w:t>5.1</w:t><w:tab/><w:t>CRC calculation</w:t></w:r></w:p>'
        '<w:p><w:r><w:t>Line A</w:t><w:br/><w:t>Line B</w:t></w:r></w:p>'
        '</w:body></w:document>'
    )
    docx_path = tmp_path / "sample.docx"
    with zipfile.ZipFile(docx_path, "w") as zf:
        zf.writestr("word/document.xml", xml)

    with patch.dict(sys.modules, {"docx": None}):
        text = fetch_3gpp.extract_text_from_docx(str(docx_path))

    assert text == "5.1\tCRC calculation\nLine A\nLine B"
