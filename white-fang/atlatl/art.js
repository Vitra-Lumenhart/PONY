// Static plates in a 1000 x 500 optical bench.
let c;const T='#65d9be',G='#f0c26f',R='#ff6475',V='#b6a0e8',W='#dcebea',D='#365158',B='#0b1417',K='#6ce699',A=accent,pi=Math.PI;
function start(id,w,h){c=document.getElementById(id).getContext('2d');c.scale(2,2);let g=c.createRadialGradient(w*.48,h*.52,0,w*.48,h*.52,w*.58);g.addColorStop(0,'#172c32');g.addColorStop(1,B);c.fillStyle=g;c.fillRect(0,0,w,h);for(let x=15;x<w;x+=25)for(let y=15;y<h;y+=25)box(x,y,1.5,1.5,'#37525a77')}
function box(x,y,w,h,f,s){if(f){c.fillStyle=f;c.fillRect(x,y,w,h)}if(s){c.strokeStyle=s;c.lineWidth=1;c.strokeRect(x,y,w,h)}}
function path(p,s=D,w=1,f=null,d=[]){c.beginPath();p.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));if(f){c.closePath();c.fillStyle=f;c.fill()}if(s){c.setLineDash(d);c.strokeStyle=s;c.lineWidth=w;c.stroke();c.setLineDash([])}}
function l(x,y,u,v,s=D,w=1,d=[]){path([[x,y],[u,v]],s,w,null,d)}
function ring(x,y,r,s=D,w=1,f=null,b=r,a=0,lo=0,hi=2*pi){c.beginPath();c.ellipse(x,y,r,b,a,lo,hi);if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=w;c.stroke()}}
function dot(x,y,r,s){c.shadowColor=s;c.shadowBlur=4*r;ring(x,y,r,null,0,s);c.shadowBlur=0;ring(x,y,r*.37,null,0,W)}
function txt(s,x,y,col=W,size=15,align='left'){c.fillStyle=col;c.font='500 '+size+'px monospace';c.textAlign=align;c.fillText(s,x,y)}
function polar(x,y,r,a){return [x+r*Math.cos(a),y+r*Math.sin(a)]}
function arrow(x,y,u,v,s){let a=Math.atan2(v-y,u-x);l(x,y,u,v,s,2);path([[u,v],polar(u,v,11,a+2.75),polar(u,v,11,a-2.75)],s,1,s)}
function at(x,y,k,f,a=0){c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);f();c.restore()}
function floor(y){for(let i=-9;i<=9;i++)l(500+28*i,y,500+110*i,470,'#334f5766');for(let i=0;i<9;i++)l(20,y+(470-y)*(i/9)**2,980,y+(470-y)*(i/9)**2,'#334f5766')}
function dog(x,y,k,s,phase=0,wire=false){
 at(x,y,k,()=>{for(let i=0;i<4;i++){let u=(i%2?76:-76)+(i<2?14:0),v=i<2?-12:0,b=u+(i%2?-27:24),end=u+phase*(i==1||i==2?1:-1);path([[u,v],[b,55+v],[end,102+v]],s,i<2?5:9);for(let [xx,yy] of [[u,v],[b,55+v],[end,102+v]])ring(xx,yy,7,s,2,B)}
 path([[-98,-26],[-74,-45],[104,-45],[104,6],[80,26],[-98,26]],s,2,wire?null:'#20373e');path([[-98,-26],[80,-26],[104,-45]],s,2);l(80,-26,80,26,s);l(-98,-10,78,-10,s,1,[5,4]);for(let j=-2;j<=2;j++)box(j*24-19,-20,15,16,s+'55',s)
 path([[63,-42],[79,-82],[114,-82]],s,9);box(71,-113,69,50,B,s);box(80,-123,51,10,s+'44',s);ring(120,-89,12,s,2);ring(120,-89,5,s,2,s);l(-96,-13,-133,-58,s,5);ring(-133,-58,5,s,2);for(let u of [-76,76])ring(u,0,13,s,3,B)
 })}
function label(s,x,y,u,v,col=A){path([[u,v],[x-10,y-5],[x,y-5]],col);dot(u,v,3,col);txt(s,x+6,y,col)}
function rays(x,y,r,n){for(let j=0;j<n;j++){let a=j*2*pi/n;l(...polar(x,y,r,a),...polar(x,y,r+(j%6?4:11),a),D,1.5)}}
function wave(x,y,w,h,s,fun){path(Array.from({length:151},(_,i)=>[x+w*i/150,y-h*fun(i/150)]),s,2)}
start('hero',1000,500);
const lamps=[[-70,-37,K],[-40,-42,G],[-25,-42,G],[6,-39,R],[25,-36,K],[58,-44,R],[67,7,R],[-74,5,G],[-44,8,R],[41,8,K],[2,-9,R]];
switch(N){
case 1:
 floor(285);dog(477,265,1.7,A);for(let [x,y,s] of lamps)dot(477+x*1.7,265+y*1.7,6,s);
 for(let x of [118,867]){let y=x==118?105:378;path([[x,y],[545,136],[621,216]],T+'55',1,T+'0c');l(x,y,590,174,T,1.5);ring(x,y,27,A,2,B);ring(x,y,14,T,2);dot(x,y,5,T);txt(x==118?'A / 01':'B / 02',x,y+52,W,15,'center')}
 ring(590,174,52,T,1,T+'16',21,-.53);arrow(576,190,590,174,R);dot(590,174,6,T);label('OPTICAL FIT',696,83,590,174,T);label('BOARD DATUM',145,369,365,275,G);txt('RESIDUAL × 20',751,459,R);break;
case 2:
 floor(275);l(500,30,500,454,A,1,[4,6]);for(let i=0;i<2;i++){let x=250+i*500,s=i?T:G;txt(i?'02   RECONSTRUCTED':'01   SIMULATED',x,57,s,17,'center');dog(x,235,1.28,s,i?-16:33);if(i)dog(x,235,1.28,G+'55',33,true);l(x-196,366,x+195,366,D);for(let j=0;j<3;j++)wave(x-180,426,360,39,j==2?s:s+'38',t=>Math.max(0,Math.sin(4*pi*(t-.075*i-.025*j))));}arrow(827,379,892,379,R);txt('Δt',862,404,R);break;
case 3:
 for(let j=0;j<3;j++){let y=94+154*j,s=[G,T,A][j];txt(['SPEED','STABILITY','COVERAGE'][j],24,y-5,s);txt('0'+(j+1),24,y+21,D);for(let i=0;i<27;i++){for(let k=-2;k<=2;k++){let on=i<[25,19,21][j]&&Math.abs(k)<=[i%4?0:1,1,2][j]&&(i+k*3)%7!=2;box(153+i*30,y+k*22-10,27,19,on?s+'47':'#17272b',on?s+'65':D)}}
 for(let m=0;m<12;m++)ring(173+m*[60,44,49][j],y+12*(m%2?1:-1),8,null,1,s,3,-.25);let x=[890,705,775][j];dog(x,y,.43,s,20);path([[x+48,y-37],[974,y-52],[974,y+45]],s,1,s+'13')}break;
case 4:
 for(let i=0;i<72;i++){let a=i*pi/36-pi/2;for(let j=0;j<5;j++){let gap=i>47&&i<60,r=88+24*j,score=.5+.5*Math.cos(a*3+j);let color=[W,T,G,A,V][j];ring(410,249,r,j<4&&gap?D:color+(score>.42?'bb':'48'),j===4&&gap?22:15,null,r,0,a+.01,a+.078)}}
 rays(410,249,210,72);dog(410,250,.45,T);for(let a of [-2.6,-1.35,.53])l(410,250,...polar(410,250,200,a),V,1.5,[5,5]);arrow(410,250,215,181,V);label('UNSEEN',37,116,225,169,V);
 ['01   HEADING','02   LIGHT','03   ECHO','04   AGE','05   NEXT LOOK'].forEach((v,i)=>txt(v,704,153+49*i,[W,T,G,A,V][i],18));break;
case 5:
 path([[270,153],[492,65],[734,153],[734,360],[500,452],[270,360]],D,2,'#122329');for(let [x,y] of [[270,153],[492,65],[734,153]])l(x,y,x,y+207,D,1,[3,5]);path([[270,360],[492,272],[734,360]],D,2);box(423,153,94,73,null,T);l(470,153,470,226,T);for(let i=0;i<95;i++){let x=300+(i*73)%380,y=323+Math.sin(i*.12)*38;dot(x,y,1+i%3,T+'99')}
 dog(163,267,.86,'#6a8386',0,true);at(840,271,.8,()=>{box(-92,-43,184,69,'#273249',A);for(let i of [-58,58])ring(i,34,31,A,4,B);l(0,-43,0,-95,A,7);ring(0,-96,23,T,2,B)});for(let [x,y] of [[470,199],[550,310],[376,300]]){l(257,191,x,y,T,1);l(840,194,x,y,V,1,[6,6]);dot(x,y,6,G)}txt('BODY 01',80,424,T);txt('BODY 02',817,424,V);txt('ROOM FRAME',500,44,W,15,'center');break;
case 6:
 dog(248,270,1.06,'#75979f');for(let [x,y] of [[375,176],[198,235],[164,286],[318,281]]){path([[x,y],[422,y],[493,247]],A,1.6);dot(x,y,5,T)}
 for(let i=0;i<4;i++){let y=83+110*i;path([[493,247],[600,247],[709,y],[794,y]],i==1?G:A,2);box(794,y-26,164,52,B,D);txt(['POSE','LIGHT FIELD','REPLAY','WHITE FANG'][i],876,y+5,W,16,'center');for(let j=0;j<4;j++)dot(722+j*18,y,3,i==1?G:T)}
 ring(493,247,39,A,2,B);txt('ROS 2',493,253,T,16,'center');path([[375,176],[422,176],[493,247],[600,247],[709,193],[794,193]],G,3);dot(632,231,7,G);txt('ECHO  /  014',351,125,G);txt('SENSOR',113,432);txt('PUBLISH',466,432);txt('DELIVER',658,432);break;
case 7:
 floor(320);dog(465,337,1.18,'#6e8d93',4,true);for(let x of [382,534])l(x,100,x,378,W,1,[5,7]);for(let j=0;j<2;j++){let y=161+j*69;path([[341,y],[540,y],[587,y-29],[389,y-29]],T,2,'#1d4947');for(let i=0;i<8;i++)box(379+i*19,y-20,12,11,'#132326',G);box(414,y-26,53,24,B,W)}
 box(401,42,136,58,B,A);for(let x of [436,502]){ring(x,71,23,A,2);ring(x,71,14,D,3);dot(x,71,4,T)}
 label('01  ECHO RETURN',677,76,538,69);label('02  CONTROLLER',677,161,560,145,T);label('03  POWER RAIL',677,231,557,214,T);label('04  JOINT ZERO',677,341,552,338);label('05  GROUND CONTACT',677,453,552,452);txt('ASSEMBLY',46,164);txt('DATUM',46,187);arrow(126,203,126,351,A);break;
case 8:
 rays(456,248,207,96);for(let a of [0,.56,-.62])ring(456,248,194,a?A:D,1.6,null,a?75:194,a);
 at(456,248,1,()=>dog(0,0,.76,T),.22);ring(456,248,167,G,2,null,167,0,-pi/2,-1.04);l(456,248,536,104,G,2);arrow(456,37,456,464,W);l(188,248,723,248,T,1,[6,5]);label('INERTIAL',719,105,536,104,G);label('HORIZON',741,220,654,248,T);label('GRAVITY',666,438,456,429,W);txt('Δθ',487,63,G,20);break;
case 9:
 at(189,238,1,()=>{box(-102,-102,204,204,W);box(-90,-90,180,180,B);['10101','01011','11010','00001','10110'].forEach((v,j)=>[...v].forEach((b,i)=>{if(+b)box(-65+26*i,-65+26*j,26,26,W)}))},-.15);
 txt('SCHEMATIC TAG',189,401,W,14,'center');dog(680,277,1.65,'#50666a',0,true);for(let i=0;i<lamps.length;i++){let [x,y,s]=lamps[i],u=680+x*1.65,v=277+y*1.65;dot(u,v,7,s);ring(u,v,13,s);l(300,180+i*13,u,v,D,1,[2,6]);l(u,v,686-y*2,235+x*2,V+'79',1,[5,6])}txt('POSE A',488,72,T);txt('POSE B ?',788,94,V);break;
case 10:
 box(50,40,675,401,'#162630',A);for(let j=0;j<15;j++)l(375,191,52+j*48,441,D);box(248,113,252,164,'#182a32',D);for(let x of [50,725]){l(x,40,x<300?248:500,113,D);l(x,441,x<300?248:500,277,D)}
 for(let i=0;i<4;i++)box(269+i*50,133,44,78,'#688880','#b6ccba');box(490,170,152,155,G+'1f',G);box(517,186,94,128,'#efd599aa');path([[517,314],[611,314],[495,440],[254,440]],G,1,G+'23');l(345,230,405,230,T);l(375,200,375,260,T);ring(375,230,16,T);txt('HEAD / OPTICAL AXIS',70,72,W);txt('PREDICTION',490,155,G);box(758,96,203,288,null,D);path([[849,330],[769,123],[950,123]],A,2,A+'28');dog(848,331,.33,W);dot(849,330,5,T);txt('PLAN VIEW',860,411,A,15,'center');break;
case 11:
 for(let j=0;j<15;j++)for(let i=0;i<15;i++){let q=Math.hypot(i-7,j-7),s=[[A,K],[K,R]][j%2][i%2];c.globalAlpha=.19+.81*Math.exp(-q*q/19);box(44+i*23,75+j*23,21,21,q<1.7?W:s);c.globalAlpha=1}
 box(43,190,346,115,null,T);l(44,247,393,247,W,1.5);path([[389,190],[513,174],[513,317],[389,305]],T,1,T+'0b');for(let r=65;r>=5;r-=4)ring(587,246,r,null,0,r<13?W:'#ff293315');ring(587,246,64,T);ring(587,246,34,G);arrow(662,246,780,246,T);box(791,163,165,170,null,D);dot(852,215,6,R);txt('R',866,219,R);txt('u  .37',817,270);txt('v  .31',817,292);txt('MOSAIC  /  DETAIL',45,49);txt('CORE + HALO',587,358,G,15,'center');txt('LATEST ONLY',864,358,T,15,'center');txt('ILLUSTRATIVE BAYER PHASE',44,461,A,13);break;
case 12:
 let nodes=[[130,163,38,'CAMERA'],[305,365,46,'PI'],[517,161,68,'CPU'],[759,301,86,'GPU'],[885,94,32,'CACHE']];
 for(let [i,j,w,s] of [[0,2,11,D],[0,1,2,T],[1,2,2,T],[2,3,7,D],[1,3,1,A],[2,4,3,G],[4,3,3,G]]){let [x,y]=nodes[i],[u,v]=nodes[j];l(x,y,u,v,s,w);for(let q of [.32,.45,.56])dot(x+(u-x)*q,y+(v-y)*q,3,s)}
 nodes.forEach(([x,y,r,name],i)=>{ring(x,y,r,A,1.5,B);ring(x,y,r+12,D);rays(x,y,r+12,36);let n=[2,2,3,8,2][i],w=r*1.21/n;for(let j=0;j<n;j++)for(let k=0;k<n;k++)box(x-r*.6+w*k,y-r*.6+w*j,w-3,w-3,(k+2*j)%4?A+'66':i==4?G:T);txt(name,x,y+r+41,W,16,'center')});txt('IMAGE',264,141);txt('POINTS',151,302,T);txt('REUSE',694,96,G);break;
}
start('chart',400,215);
function bars(names,vals){names.forEach((s,i)=>{let y=43+i*52;txt(s,18,y,W,13);box(139,y-11,236,11,D);box(139,y-11,vals[i]*236,11,[T,G,A][i]);dot(139+vals[i]*236,y-6,3,W)})}
function axes(a,b){l(34,25,34,167);l(34,167,374,167);for(let i=0;i<4;i++)l(34,40+i*32,374,40+i*32,'#30454b');txt(a,35,19,T,12);txt(b,373,193,W,12,'right')}
switch(N){
case 1:axes('ERROR','BOARD TILT →');wave(36,151,332,295,A,x=>(x-.54)**2);l(215,38,215,165,G,1,[3,3]);dot(215,151,5,T);txt('BEST FIT',225,59,G,12);break;
case 2:axes('TOE HEIGHT','TIME →');for(let j=0;j<2;j++)wave(35,157,338,104,j?T:G,x=>Math.max(0,Math.sin(3*pi*(x-.12*j))));arrow(147,137,187,137,R);break;
case 3:bars(['SPEED','STABILITY','COVERAGE'],[.33,.63,.89]);txt('SAME STEP BUDGET',138,191,A,12);break;
case 4:bars(['NOVELTY','SURPRISE','TRAVEL COST'],[.88,.55,.21]);txt('CANDIDATE   −70°',139,191,V,12);break;
case 5:axes('TRUST','ELAPSED TIME →');for(let i=0;i<2;i++)wave(36,161,335,110,i?V:T,x=>Math.exp(-x*(i?6:.7)));txt('WALL',289,79,T,13);txt('SOUND',104,152,V,13);break;
case 6:['CAPTURE','RELAY','ARRIVAL'].forEach((v,i)=>{txt(v,16,55+i*48,W,13);l(112,50+i*48,377,50+i*48);for(let j=0;j<3;j++)dot(121+81*j+i*(j==1?40:19),50+i*48,5,j==1?G:T)});path([[202,50],[242,98],[282,146]],G,2);txt('TIME →',370,188,A,13,'right');break;
case 7:['POWER','RANGE','LIGHT','MOTION'].forEach((v,i)=>{txt(v,22,48+i*40,W,14);for(let j=0;j<5;j++)ring(142+j*49,44+40*i,9,T,1,j<[5,3,2,4][i]?T:null)});break;
case 8:axes('ERROR','60 s →');box(112,29,149,135,V+'22');txt('NO VISION',130,50,V,12);wave(36,159,332,110,G,x=>x);wave(36,159,332,101,T,x=>x<.68?x:x*Math.exp(-14*(x-.68)));break;
case 9:axes('POSES','MORE VISIBLE LIGHTS →');path([[35,48],[106,48],[106,91],[182,91],[182,118],[296,118],[296,151],[367,151]],A,2);dot(355,151,5,T);txt('ONE FIT',299,139,T,12);break;
case 10:axes('BRIGHTNESS','HEAD TURN →');box(136,30,119,134,V+'20');l(34,89,375,89,G,2,[5,4]);path([[35,95],[87,80],[136,89]],T,3);path([[255,112],[315,106],[374,117]],T,3);txt('UNSEEN',168,64,V,13);break;
case 11:['PIXELS','MARKERS','HISTORY'].forEach((v,i)=>{let x=70+i*130;box(x-44,54,88,86,null,D);txt(v,x,165,W,13,'center');if(!i){for(let j=0;j<36;j++)box(x-34+j%6*12,62+Math.floor(j/6)*12,9,9,[R,K,A][j%3])}else if(i==1)dot(x,91,5,R);else for(let j=0;j<5;j++)dot(x-28+j*14,112-j*7,4,T);if(i<2)arrow(x+47,97,x+79,97,A)});txt('CAMERA',29,32,A,12);txt('WORKSTATION',284,32,T,12);break;
case 12:['EDGE','CPU','GPU'].forEach((v,i)=>{txt(v,22,48+44*i,W,13);let x=93;[[12,28,218],[55,41,102],[84,15,28]][i].forEach((w,j)=>{box(x,35+44*i,w,15,[A,G,T][j]);x+=w+2})});['TRANSFER','QUEUE','COMPUTE'].forEach((v,i)=>txt(v,33+i*122,184,[A,G,T][i],13));break;
}
