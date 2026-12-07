# Offline print-format tests

Renders every Reybill print format with a stubbed database (no site needed) in German and English,
asserts the content, and decodes the GiroCode QR codes like a banking app would.

    pip install jinja2 cairosvg opencv-python-headless numpy
    python reybill_core/tests/print_offline/test_phase1.py        # all formats
    python reybill_core/tests/print_offline/suite_invoice.py \
        reybill_core/templates/print/formats/reybill_invoice.html \
        reybill_core/templates/print/rb_print.css                # full invoice suite

Run from the repository root. Preview HTML files are written to `_out/` (git-ignored).
