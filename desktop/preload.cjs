const {contextBridge,ipcRenderer}=require('electron');
const allowed=new Set(['new-booking','new-customer','save','print','find','trip-settings','booking-payments']);
contextBridge.exposeInMainWorld('remedyDesktop',{onCommand(callback){if(typeof callback!=='function')return;ipcRenderer.on('remedy-command',(_event,command)=>{if(allowed.has(command))callback(command)})}});
