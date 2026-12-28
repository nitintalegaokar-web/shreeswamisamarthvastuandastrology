from pathlib import Path
import re,zipfile
root=Path(__file__).resolve().parents[2]
target=root/'downloads'/'Remedy-CRM-HTML'
target.mkdir(parents=True,exist_ok=True)
s=(root/'previews'/'consultancy-preview.html').read_text()
s=s.replace('astroRemedies_a5_design_preview_v1','astroRemedies_v10_bw_dualprint').replace('swami_matrugaya_design_preview_v1','swami_matrugaya_bookings_v1').replace('swami_consultancy_profile_preview_v1','swami_consultancy_profile_v1').replace('swami_crm_design_preview_v1','swami_crm_v1').replace('swami_finance_design_preview_v1','swami_finance_v1').replace('swami_documents_design_preview_v1','swami_documents_v1')
s=s.replace('swami_consultation_fee_settings_design_preview_v1','swami_consultation_fee_settings_v1')
s=s.replace('swami_payment_qr_design_preview_v1','swami_payment_qr_v1')
s=s.replace('swami_ayurvedic_remedies_design_preview_v1','swami_ayurvedic_remedies_v1')
s=s.replace('swami_matrugaya_trip_schedules_design_preview_v1','swami_matrugaya_trip_schedules_v1').replace('swami_booking_payment_journal_design_preview_v1','swami_booking_payment_journal_v1')
s=s.replace('DESIGN PREVIEW · SAMPLE DATA','HTML REVIEW VERSION').replace('Design preview · Sample customer data · Remedy and booking printouts use A4 paper','Your data stays on this device · A4 documents · A5 journey tickets')
s=s.replace('It will replace bookings in this preview.','It will replace the currently saved bookings.')
s,count=re.subn(r"^bkSet\(\{bookingId:'SWAMI-SAMPLE-001'.*?\}\);$",'bkNew();',s,flags=re.M)
assert count==1,'Expected sample startup not found'
(target/'index.html').write_text(s)
for icon_name in ['software-logo.svg','software-logo.png','software-icon.ico']:
 (target/icon_name).write_bytes((root/'previews/source/branding'/icon_name).read_bytes())
(target/'THIRD-PARTY-NOTICES.txt').write_bytes((root/'previews/source/vendor/THIRD-PARTY-NOTICES.txt').read_bytes())
(target/'READ-ME.txt').write_text('''REMEDY CRM — REMEDIES, CUSTOMERS & BOOKINGS
HTML version 1.9.0

GET STARTED
This is Remedy CRM, a separate application from Advance KP Master.
Import your exported section backups to transfer earlier records.

1. Extract this ZIP to a folder on your computer.
2. Open index.html with Microsoft Edge or Google Chrome.
3. Open Settings and enter the consultancy name, astrologer name,
   address and mobile. Click Save settings.

INCLUDED
- Payment & QR settings: generate UPI QR or upload a bank payment QR,
  choose receipt printing, prepare pending-amount WhatsApp reminders and
  download a PNG payment card to attach in WhatsApp. No automatic sending.
- Separate Ayurvedic Remedies library: add/edit/search, A4 print, WhatsApp,
  and its own Ayurvedic JSON backup/import. Includes 194 topics in 21 categories
  from Ayurved Todage.docx, added once without replacing existing records.
  Edits/deletions are preserved; Add supplied document remedies restores missing
  supplied entries if requested. Imported text is unverified reference material.
- Compact CRM: grouped extra details and booking type, one WhatsApp selector,
  and collapsible history/linked records. Existing fields and records retained.
- Consultation fees: Settings service defaults; create a fee invoice from a
  saved customer, then record actual receipts once in Accounts. Paid/pending
  totals follow the linked invoices. Fee defaults have separate backup/import.
- Invoice paid-now entry is beside totals. Save invoice & record payment
  issues the draft and records one receipt; Issue invoice / pay later does not.
- Payment summary at the top of invoices and quotations, with paid/balance
  amounts in the document list and unpaid filter. Converted quotations show
  payments from their linked invoice; recording still happens once in Accounts.
- Quotations, itemised invoices, quote conversion, A4 print/PDF and linked payments.
- Offline customer CRM, consultation history and on-screen follow-up reminders.
- Daily collections and expenses with daily/monthly/yearly A4 reports and Excel.
- Saved appointment and site visit schedules, with WhatsApp sharing buttons.
- Separate CRM, accounts and quotation/invoice JSON backup/restore.
- All 209 remedies in 49 subjects, with search and editing.
- Saved bookings Export Excel button creates a real .xlsx workbook with
  payment totals, repeated headings and A4 landscape print settings.
- Package total is calculated as per-person rate × persons. Existing saved
  totals remain until their rate/person count is edited. Review older trip rates
  before selecting them for new bookings.
- Saved bookings include Edit, Payments, WhatsApp, A5 ticket, A4 receipt and Delete.
  Payment history offers Edit/Delete (including earlier advance corrections).
  Booking deletion removes its payment history and linked Accounts entries
  after confirmation, releases seats and updates balances/reports. Back up first.
- Matrugaya A5 landscape journey tickets with total, paid and balance payable.
- Customer-name search in bookings and dated payment history linked to Accounts.
- Settings > Matrugaya trip schedule: Journey & Vidhi, per-person rate, default trip,
  and Total bus seats. Select numbered seats in the booking form.
  One seat per traveller when assigning; duplicate seats on the same trip/date
  are blocked. Earlier bookings can remain unassigned until seats are chosen.
- Matrugaya booking form, automatic remaining balance, saved bookings,
  booking JSON export/restore and prepared WhatsApp confirmations.
- Editable business profile, live letterhead preview and settings backup.
- A4 portrait remedy printouts and booking receipts.

PRINT SELECTION
Settings > Print astrologer details turns the astrologer name, address
and mobile on or off together. Use the individual checkboxes to choose
consultancy name, astrologer name, address and mobile separately.
Click Save settings after making changes. These choices affect remedy
printouts, booking receipts, accounts reports and quotations/invoices.
WhatsApp signatures retain saved contact
information; print selections do not remove details from messages.

A4 PRINTING
Use a remedy's Print button or Print A4 receipt in the booking form.
In the print dialog choose A4 paper (210 x 297 mm), Portrait, scale 100%,
and turn browser headers/footers off. Select Save as PDF to download a PDF.
Long remedies or unusually long booking details continue onto more A4
pages. No content is deliberately clipped to force a one-page receipt.

A5 JOURNEY TICKET
Open a saved booking and choose Print A5 journey ticket, or use A5 ticket
in Saved bookings / Payments. Select A5 landscape (210 x 148 mm), scale
100%, browser headers/footers off. Other documents remain A4. Save edits
before issuing a ticket. Long exceptional details may require more pages.

PAYMENT QR & PENDING REMINDERS
Settings > Payment & QR: enter UPI ID and account holder name, or upload
a PNG/JPG payment QR. Save settings. Enable the receipt checkbox to print
a QR on A4 booking receipts/invoices and A5 journey tickets. Generated UPI
QR includes the pending amount; uploaded QR stays fixed. Always verify the
payee name in your payment app. Payment settings have their own backup.
Use Pending collections in Accounts, Customer payments in a booking, or
the invoice reminder button. Review the balance/message, download the PNG
payment card, open WhatsApp, then attach that PNG and send. App links
cannot attach images automatically. Reminders do not confirm or record money.
Confirm the actual receipt before recording a payment in the software.

DATA AND BACKUPS
Data is kept in this browser on this device. Export remedies, bookings,
settings, Ayurvedic remedies, CRM, accounts and documents regularly using each section's separate
JSON backup button. Keep matching Accounts and Documents backups together:
invoice payments are ledger entries, not stored inside document backups.
Keep matching Bookings and Accounts backups together for payment history.
Trip schedules have their own Export/Import schedules buttons in Settings.
Browser storage and the Windows desktop app store data separately.
To transfer existing notes, export a backup in the old software and import
it here. Keep a copy before importing: remedy and booking imports replace
the respective current collections. Moving or renaming index.html can
change the browser storage location, so export first.

CRM AND WHATSAPP
Save the customer, follow-up date/purpose, appointment date/time/location,
and visit date/time/address/details in Customer CRM. Use WhatsApp follow-up,
appointment or visit buttons below the form. Review the prepared message
and press Send in the installed WhatsApp app. WhatsApp must be installed
and signed in on this computer; browser versions may ask permission to open it. Only the shareable schedule fields are included;
private consultation notes and birth details are excluded. Use +country code
for international mobile numbers. Indian 10-digit mobiles use +91.
Follow-up reminders appear inside the app; no background alerts are sent.

ACCOUNTS AND DOCUMENTS
In Collections & Expenses, record money actually received or spent. Select
Daily, Monthly or Yearly, choose a date/month/year, then Print or Export Excel.
Reports use A4 landscape. Net movement is collections minus expenses, not
an opening/closing bank balance. Earlier opening advances do not create collection entries or invented payment
dates. For new booking receipts use Customer payments: each receipt updates
booking history and creates one collection in Accounts. Do not enter it again.
Void incorrect linked receipts with a reason; they remain visible in history.
In Quotations & Invoices, save an itemised draft, finalise it or convert a quote
to an invoice. Issue the invoice, then Record payment in Accounts. This creates
one collection entry; do not enter the same payment again in Accounts.
Invoice balances use active linked ledger entries. To correct a receipt, void
it with a reason in Accounts, then record the correct receipt. Issued documents
are locked; void and create a replacement if needed. Quotation and invoice
Preview & print lets you choose A4 portrait and top space (4-40 mm).
Review the document, then Print / Save PDF. Select the matching paper in the
printer dialog, scale 100%, headers/footers off. Long documents span pages.

No server or installation is needed for this HTML version. It works offline,
except WhatsApp sharing. Marathi rendering requires a suitable installed
font (standard Windows Marathi fonts are supported).

This ZIP is the standalone HTML version; update Windows using its installer.
Your original supplied Swami artwork and Windows icon are retained.
The original full artwork is retained separately. PNG, SVG and a multi-size
Windows ICO are included.
''')
zip_path=root/'downloads'/'Remedy-CRM-HTML.zip'
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for p in sorted(target.iterdir()):z.write(p,'Remedy-CRM-HTML/'+p.name)
with zipfile.ZipFile(zip_path) as z:
 assert z.testzip() is None
 assert z.read('Remedy-CRM-HTML/index.html')==(target/'index.html').read_bytes()
print('ZIP verified:',zip_path,'('+str(zip_path.stat().st_size)+' bytes)')
