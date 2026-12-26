function fitWindow(workArea={}) {
  const size=(value,fallback)=>Number.isFinite(value)&&value>0?Math.floor(value):fallback;
  const width=size(workArea.width,1380),height=size(workArea.height,960);
  return {width:Math.min(1380,width),height:Math.min(960,height),minWidth:Math.min(360,width),minHeight:Math.min(480,height)};
}
module.exports={fitWindow};
