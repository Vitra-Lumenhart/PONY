 function camera(q,k){
  const row=q.objects.find(r=>r.kind==='image'&&r.id.toUpperCase().startsWith('CLOARKS '+k+' '));
  const plane=objects.get(row?.id), img=plane?.mesh?.material?.map?.image;
  const status=q['camera_'+k]||'', age=Date.now()/1000-q.captured_unix;
  if(!img || !row?.asset || plane.asset!==row.asset || !img.width || !img.height ||
     /offline|unavailable|stale|duplicate|waiting|error|unknown|503|missing/i.test(status) ||
     !Number.isFinite(age) || age>5) return holdFrame(k);
  const old=cams[k];
  if(old?.asset===row.asset){
   if(Date.now()-old.t>5000)holdFrame(k);
   return
  }
  // Analyze offscreen. Commit pixels only after the entire read succeeds.
  const c=document.createElement('canvas');c.width=320;c.height=144;
  const ctx=c.getContext('2d');
  ctx.drawImage(img,0,0,320,144);
  const d=ctx.getImageData(0,0,320,144).data,columns=Array(16).fill(0);
  for(let y=0;y<126;y++)for(let x=0;x<320;x++){
   let i=4*(y*320+x);columns[Math.floor(x/20)]+=(.2126*d[i]+.7152*d[i+1]+.0722*d[i+2])/2520
  }
  const mean=Math.round(columns.reduce((a,b)=>a+b)/16),peak=Math.max(...columns),j=columns.indexOf(peak);
  ctx.fillStyle='#091417';ctx.fillRect(0,126,320,18);
  columns.forEach((v,i)=>{ctx.fillStyle=i===j?'#ffce76':'#66d5bf';ctx.fillRect(i*20,143-v/16,18,1+v/16)});
  $('sc'+k).getContext('2d').drawImage(c,0,0);
  $('sc'+k).dataset.frame='fresh';
  cams[k]={asset:row.asset,t:Date.now(),mean};
  say('sy'+k,'Y '+mean+'/255 · '+(peak-mean<6?'even light':'brightest '+(j<5?'left':j>10?'right':'middle')))
 }
 function holdFrame(k){
  const last=cams[k];
  $('sc'+k).dataset.frame=last?'held':'empty';
  say('sy'+k,last?'Held · '+Math.floor((Date.now()-last.t)/1000)+' s since update':'Waiting for first frame')
 }
