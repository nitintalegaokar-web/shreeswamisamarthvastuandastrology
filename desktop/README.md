# Remedy CRM — Windows 1.8.0

Update based on the published Remedy CRM 1.6.0. Advance KP Master files, calculation logic and licensing systems are unchanged.

## Features

- Docked Windows workspace, internal scrolling, responsive display sizing, command toolbar and native keyboard shortcuts.
- 209 astrology remedies retained; a separate Ayurvedic Remedies library with 194 supplied topic entries in 21 categories, with search, add/edit/delete, subject filters, WhatsApp app sharing, A4 print and its own JSON backup/import.
- Matrugaya saved-booking search by customer name, mobile or booking ID. Filtered row actions retain the original record identity; totals and Excel export include all records.
- Settings → Matrugaya trip schedule: Journey & Vidhi details, whole-booking package amount, default trip and total bus seats (1–200). Existing bookings keep trip snapshots.
- Numbered seat picker, one seat per traveller when assigning. No duplicate seats for the same trip ID and departure date. Capacity reductions cannot invalidate existing assignments. Seats can remain unassigned for earlier bookings or later allocation. Separate buses on the same date require separate trip schedules.
- Dated booking payment history and single linked Accounts receipts. Legacy advance remains an opening amount with no invented payment date. Voids retain history and update balance. A write-ahead recovery journal rolls back an interrupted two-store payment before data loads.
- A5 landscape bus-style journey ticket with seat numbers, customer, departure, persons, total, received and prominent balance payable. Full booking receipt and remedies use A4 portrait. CRM and Accounts reports use A4 landscape. Invoice/quotation previews use A4 portrait with adjustable top space. Other A5 settings removed.
- Manual Accounts entry no longer exposes optional CRM customer / booking / invoice selectors. Automatic internal links for invoice and booking payments remain.
- Existing offline CRM, follow-ups, private consultation notes, appointment/visit sharing, daily/monthly/yearly Accounts reports, bar diagrams, Excel exports, quotations and invoices retained.

- Payment & QR settings: UPI-generated amount-specific QR or uploaded PNG/JPG, receipt print switch, pending collections list, customer/booking/invoice reminder buttons, and downloadable QR payment-card PNG. WhatsApp app links prepare text and UPI links; users attach the PNG and send themselves. Reminders never post money.

- Compact CRM combines extra contact/birth/private/archive fields and appointment/visit editors, with one WhatsApp message selector. History and linked records are grouped separately.
- Consultation fees: per-service defaults in Settings; create one purpose-marked invoice from a saved customer, with paid/pending totals drawn from Accounts. Consultation receipts use the Consultation category.
- Paid-now input is beside invoice totals. Save invoice & record payment issues the draft and posts one receipt. If receipt storage fails, the issued invoice remains unpaid and can be retried without creating another invoice.
- Clear portrait-based Swami icon with 16–256 px Windows ICO layers, larger in-app logo, and original full artwork retained as a separate branding asset.

## Product identity and data

| Identity | Value |
| --- | --- |
| Product / shortcut / uninstall | Remedy CRM |
| App ID / AppUserModelID | com.swamisamarth.remedycrm |
| NSIS GUID | 38a6638f-04d2-5d6c-acf9-32cab91581b7 |
| User data | `%APPDATA%\RemedyCRM` |
| Installer | Remedy-CRM-Setup-1.8.0.exe |

Installation identity and data keys are unchanged from 1.6.0. Setup uses the dedicated Remedy CRM folder; directory selection is disabled. No other product profile is opened or copied. Uninstall preserves Remedy CRM data.

Export per-section backups before updating. Keep Bookings and Accounts backups together for booking payments; keep Documents and Accounts together for invoice payments. Payment settings, Ayurvedic remedies and trip schedules each have their own export/import. Browser and installed app storage are separate. Preview storage is isolated from production keys. Old booking/settings backups remain compatible. Avoid parallel edits from multiple browser tabs.

## Build and verification

```sh
npm ci --ignore-scripts --prefix desktop
python3 previews/source/build-preview.py
python3 previews/source/package-html.py
XDG_CACHE_HOME=$PWD/.task-cache/build ELECTRON_CACHE=$PWD/.task-cache/electron ELECTRON_BUILDER_CACHE=$PWD/.task-cache/builder npm run dist:win --prefix desktop
```

Node.js 22.12+, Electron 44.9.0 and electron-builder 26.15.3 are pinned. Shared source is in `previews/source`; `stage.cjs` adds the desktop shell and CSP. The preload exposes only allowlisted native menu commands. Node integration is disabled; context isolation and sandboxing are enabled. External navigation permits validated WhatsApp app send links only; no automatic sending.

See `desktop/tests/README.md` for browser workflow checks. PDF dimensions are independently checked with pdfinfo, and extracted text checks the final printed fields. Generated app and installer archives must match the final staged source.

Cross-built on Linux. Native Windows installation, uninstall and physical printing cannot be verified here. The installer is unsigned. No new Android APK is produced because the original Android signing key is unavailable in this environment.
