# Remedy CRM 1.9.0

Back up your existing records, then run **Remedy-CRM-Setup-1.9.0.exe** on 64-bit Windows. It updates the existing Remedy CRM application identity and retains `%APPDATA%\RemedyCRM`. Advance KP Master remains separate. For the HTML version, extract **Remedy-CRM-HTML.zip** and open `index.html` in Chrome/Edge; its storage is separate from the installed app.

## Matrugaya trips and tickets

1. Open **Settings → Matrugaya trip schedule**. Enter trip name, departure, Journey/Vidhi details, per-person package rate and **Total bus seats**. Save the trip; optionally make it the default.
2. Create/open a booking, choose its trip, enter customer details and persons, and select one numbered seat per traveller. Grey seats are already booked for this trip/departure. Save the booking. Earlier bookings may keep seats unassigned until allocation.
3. Choose **Print A5 journey ticket**. Select **A5 landscape**, 100% scale and headers/footers off. The ticket includes seats, total, received and balance payable. A sample PDF is included alongside the downloads.
4. Full receipts, remedies, Ayurvedic remedies and invoices use **A4 portrait**. Accounts/CRM reports use **A4 landscape**. The earlier general A5 settings are removed.

Use **Saved bookings → Search customer name** to find a booking by name, mobile or booking ID. Open **Payments** to record a dated receipt; it is entered once in Accounts and updates the booking balance. Earlier advance remains an opening amount without invented dates. Void an incorrect receipt, then record its replacement.

## Payment QR and pending reminders

In **Settings → Payment & QR settings**, enter the UPI ID and account holder name, or upload a PNG/JPG payment QR. Save settings. Enable **Print payment QR** to include it on booking receipts, tickets and invoices. Generated UPI QR includes the pending amount; uploaded QR stays fixed and the customer enters the displayed amount.

Open **Accounts → Pending collections · QR / WhatsApp**, or use a booking/invoice reminder button. Review the amount and message, **Download QR payment card**, then **Open WhatsApp reminder**. Attach the downloaded PNG in WhatsApp and send yourself. App links cannot automatically attach an image. Reminders never record or confirm a payment; confirm actual receipt before entering it in the software.

## Ayurvedic Remedies

This is a separate library. Choose **Add Ayurvedic remedy**, enter your name/subject/details/tags and save. Search, edit, print A4, share through the installed WhatsApp app, and export/import its own JSON backup. It includes 194 topic entries from Ayurved Todage.docx in 21 categories. These are added once without replacing your records; later edits and deletions are preserved. Use Add supplied document remedies to restore missing supplied topics. The 209 original astrology remedies remain in Remedy Library.

## Backups and verification

Export each section regularly. Keep matching **Bookings + Accounts** backups for booking payments, and **Documents + Accounts** for invoice payments. Ayurvedic remedies, trip schedules and payment settings each have separate backup/import controls. Existing backup formats and record IDs remain compatible. Windows, browser and Android storage do not automatically sync.

Browser workflows, paper dimensions, generated/printed QR decoding, archive integrity and packaged-source comparisons were checked. The Windows installer is cross-built and unsigned; native installation/uninstall and physical printing need target-computer verification. This release includes Windows and HTML. The existing 1.6.0 APK remains a separate older release; no new APK is supplied without its original signing key.

## Compact CRM and consultation fees

CRM has one More details group, one Appointment / visit booking group and one WhatsApp message selector. History, linked bookings and other documents remain available in History & linked records. Existing data is retained.

Settings → Consultation fee defaults sets an optional default for each service. Save/open a customer, enter consultation date and fee, then Create fee invoice. Record actual money received on the invoice. Consultation fee totals come from those invoices and their Accounts receipts; charges are not counted as money collected. Keep CRM, Documents and Accounts backups together. Fee defaults have their own export/import buttons.

Invoice paid amount entry is directly beneath totals. For a new invoice, complete the invoice fields and use Save invoice & record payment. To issue without a receipt, use Issue invoice · pay later. Failed payment storage leaves an issued unpaid invoice; retry its payment without creating a second invoice.

The original supplied icon is retained in Windows setup and HTML. If Windows retains a cached old pinned icon, unpin it and pin the updated Remedy CRM shortcut again.

## Per-person package and booking/payment actions

Set the package rate per person in Matrugaya trip settings. Booking total is rate × persons. Review older trip defaults before using them for new bookings. Existing saved totals stay unchanged until you edit their rate or person count.

Saved bookings show Edit booking, Payments, WhatsApp, A5 ticket, A4 receipt and Delete. Use Payments to edit/delete a receipt or correct the earlier opening advance. Receipt changes update the existing Accounts entry.

Delete booking removes the booking, its payment history and all Accounts transactions linked to it after confirmation. This updates reports, linked invoice balances where applicable, and releases seats. Unrelated customer records/payments remain. Export backups before permanent deletion.
