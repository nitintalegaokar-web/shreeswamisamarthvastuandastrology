const { app, BrowserWindow, Menu, shell, session, dialog, screen } = require('electron');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { fitWindow } = require('./fit-window.cjs');
const pagePath = path.join(__dirname, 'app', 'Remedy.html');
const pageUrl = pathToFileURL(pagePath).href;
let window;
// Remedy CRM has its own profile; never automatically open/copy another product's data.
app.setName('Remedy CRM');
if (process.platform === 'win32') app.setAppUserModelId('com.swamisamarth.remedycrm');
app.setPath('userData', path.join(app.getPath('appData'), 'RemedyCRM'));
const { isWhatsAppAppUrl } = require('./whatsapp.cjs');
const openWhatsAppApp = async url => {
  try { await shell.openExternal(url); }
  catch { dialog.showMessageBox(window, {
    type: 'info', title: 'Open WhatsApp',
    message: 'Install WhatsApp on this computer to share messages.',
    detail: 'Open WhatsApp and sign in, then try sharing again. Remedy CRM opens the installed app only.'
  }); }
};
if (!app.requestSingleInstanceLock()) app.quit();
else {
  app.on('second-instance', () => {
    if (window) { if (window.isMinimized()) window.restore(); window.show(); window.focus(); }
  });
  app.whenReady().then(() => {
    session.defaultSession.setPermissionRequestHandler((_contents, permission, callback) => {
      callback(permission === 'clipboard-sanitized-write');
    });
    window = new BrowserWindow({
      ...fitWindow(screen.getDisplayNearestPoint(screen.getCursorScreenPoint()).workAreaSize),
      title: 'Remedy CRM', backgroundColor: '#f5f3ee',
      icon: path.join(__dirname, 'icon.ico'), show: false,
      webPreferences: { preload: path.join(__dirname,'preload.cjs'), nodeIntegration: false, contextIsolation: true, sandbox: true, webSecurity: true }
    });
    window.webContents.setWindowOpenHandler(({ url }) => {
      if (isWhatsAppAppUrl(url)) void openWhatsAppApp(url);
      return { action: 'deny' };
    });
    window.webContents.on('will-navigate', (event, url) => {
      if (url !== pageUrl) {
        event.preventDefault();
        if (isWhatsAppAppUrl(url)) void openWhatsAppApp(url);
      }
    });
    window.webContents.on('will-attach-webview', event => event.preventDefault());
    Menu.setApplicationMenu(Menu.buildFromTemplate([
      { label: 'File', submenu: [
        {label:'New Matrugaya booking',accelerator:'CmdOrCtrl+N',click:()=>window.webContents.send('remedy-command','new-booking')},
        {label:'New customer',accelerator:'CmdOrCtrl+Shift+N',click:()=>window.webContents.send('remedy-command','new-customer')},
        {label:'Save current form',accelerator:'CmdOrCtrl+S',click:()=>window.webContents.send('remedy-command','save')},
        {label:'Preview / Print',accelerator:'CmdOrCtrl+P',click:()=>window.webContents.send('remedy-command','print')},
        {type:'separator'},
        {label:'Search bookings',accelerator:'CmdOrCtrl+F',click:()=>window.webContents.send('remedy-command','find')},
        {label:'Booking payments',accelerator:'CmdOrCtrl+Shift+P',click:()=>window.webContents.send('remedy-command','booking-payments')},
        {label:'Matrugaya trip schedules',accelerator:'CmdOrCtrl+T',click:()=>window.webContents.send('remedy-command','trip-settings')},
        {type:'separator'},
        { label: 'Backup guidance', click: () => dialog.showMessageBox(window, {
          type: 'info', title: 'Keep your data safe',
          message: 'Export your remedies, bookings, CRM, accounts, documents, Ayurvedic remedies, trip schedules, payment QR and settings regularly.',
          detail: 'Use remedy Export (JSON), booking Export booking backup, CRM Backup CRM, accounts Backup accounts, Quotations & Invoices Backup documents and Settings Export settings. Ayurvedic Remedies and payment QR settings each have a separate JSON backup/import. Trip schedules have their own export/import in Settings. Keep booking and Accounts backups together to preserve matching payment history. Each has its own import option. Browser data is separate: export it from the browser before importing here. Moving or uninstalling software is not a substitute for backups.'
        }) }, { type: 'separator' }, { role: 'quit' }
      ] },
      { label: 'Edit', submenu: [{ role: 'undo' }, { role: 'redo' }, { type: 'separator' }, { role: 'cut' }, { role: 'copy' }, { role: 'paste' }, { role: 'selectAll' }] },
      { label: 'View', submenu: [{ role: 'reload' }, { role: 'resetZoom' }, { role: 'zoomIn' }, { role: 'zoomOut' }, { role: 'togglefullscreen' }] },
      { label: 'Help', submenu: [{ label: 'About', click: () => dialog.showMessageBox(window, {
          type: 'info', title: 'Remedy CRM',
          message: 'Shree Swami Samarth Vastu & Astrology Consultancy',
          detail: `Version ${app.getVersion()}\n209 bundled remedies · 49 subjects\nCRM · Collections & Expenses · Reports · Invoices\nMatrugaya bookings · A5 journey tickets · A4 documents\nContact: 8412098690\nWorks offline. WhatsApp sharing requires an Internet connection.`
      }) }] }
    ]));
    window.once('ready-to-show', () => window.show());
    window.loadFile(pagePath);
  });
  app.on('window-all-closed', () => app.quit());
}
