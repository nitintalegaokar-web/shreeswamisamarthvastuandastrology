const path=require('node:path');
require(path.resolve(__dirname,'../../../node_modules/esbuild')).buildSync({entryPoints:[path.join(__dirname,'node_modules/qrcode/lib/browser.js')],outfile:path.join(__dirname,'qrcode.min.js'),bundle:true,minify:true,platform:'browser',format:'iife',globalName:'RemedyQRCode',legalComments:'eof'});
