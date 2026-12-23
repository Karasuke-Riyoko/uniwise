# UniWize Task 3 v2 (content workflow): build sources

Both deliverables read from `content_v2_data.py`, so edit the content there and rebuild both.

- `build_pdf.py` makes UniWize_Task3_Content_Workflow_v2.pdf (ReportLab).
- `build_xlsx.py` makes UniWize_Content_Kit_v2.xlsx (openpyxl).
- `otf2ttf.py` converts the Inter OTF fonts to TrueType, which ReportLab needs. Without the fonts the PDF falls back to Helvetica.

Rebuild:

```
pip install reportlab openpyxl fonttools
mkdir -p fonts
for f in Inter-Regular Inter-Italic Inter-Medium Inter-SemiBold Inter-Bold InterDisplay-SemiBold InterDisplay-Bold; do
  python3 otf2ttf.py /usr/share/fonts/opentype/inter/$f.otf fonts/$f.ttf
done
python3 build_pdf.py UniWize_Task3_Content_Workflow_v2.pdf fonts
python3 build_xlsx.py UniWize_Content_Kit_v2.xlsx
```

Built on 12 October 2026 with ReportLab 5.0.1, openpyxl 3.1.5 and fontTools 4.66.1.
