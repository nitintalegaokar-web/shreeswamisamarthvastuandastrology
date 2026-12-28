# Remedy CRM verification

Use the root Playwright dependency and `/usr/bin/chromium`. Build/package/stage first. Serve the repository on an available local port, then set `KP_TEST_URL` to `/desktop/app/Remedy.html` at that port. Generated verification output belongs in `.artifacts/` (ignored by Git).

Run:

```sh
node desktop/tests/check-whatsapp-app.cjs
node desktop/tests/check-whatsapp-routing.cjs
node desktop/tests/check-product-isolation.cjs
node desktop/tests/check-desktop-commands.cjs
node desktop/tests/check-whatsapp-renderer.cjs
node desktop/tests/check-crm-finance.cjs
node desktop/tests/check-billing-whatsapp.cjs
node desktop/tests/check-billing-preview.cjs
node desktop/tests/check-data-safety.cjs
node desktop/tests/check-document-restore.cjs
node desktop/tests/check-simple-reports.cjs
node desktop/tests/check-a4-printing.cjs
node desktop/tests/check-update-170.cjs
node desktop/tests/check-recovery-170.cjs
node desktop/tests/check-ayurveda-seats.cjs
node desktop/tests/check-payment-qr.cjs
node desktop/tests/check-billing-paid-view.cjs
node desktop/tests/check-supplied-ayurveda.cjs
node desktop/tests/check-consultation-compact.cjs
node desktop/tests/check-inline-invoice-payment.cjs
node desktop/tests/check-matrugaya-professional.cjs
# Also run the same check against /downloads/Remedy-CRM-HTML/index.html using KP_TEST_URL.
```

The document restore check consumes the backup created by the billing workflow. The A5-heading test is retained as a compatibility entry point for the A4 printing test. Quote-number fixtures use calendar year 2026. Tests create synthetic records in fresh browser contexts and mock WhatsApp opening; they do not send customer messages. Browser tests do not verify native Windows install/uninstall or a physical printer.

Verify PDFs with pdfinfo: only journey tickets should be A5 landscape (about 595 × 420 pt); remedies, booking receipts and Ayurvedic remedies A4 portrait (about 595 × 842 pt); Accounts/CRM reports A4 landscape (about 842 × 595 pt). Use pdftotext to check seat numbers, totals, balance and final content on long documents.
