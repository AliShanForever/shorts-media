const {chromium}=require('playwright-core'),{spawn}=require('child_process'),fs=require('fs'),http=require('http'),path=require('path');
(async()=>{const [,,n,mode,a,b,out]=process.argv;const root=process.cwd();
const srv=http.createServer((q,r)=>{const u=q.url.split('?')[0];if(u=='/x.html'){r.writeHead(200,{'content-type':'text/html'});return r.end(`<style>@font-face{font-family:Lilita;src:url(node_modules/@fontsource/lilita-one/files/lilita-one-latin-400-normal.woff2)}@font-face{font-family:Nas;src:url(node_modules/@fontsource/noto-nastaliq-urdu/files/noto-nastaliq-urdu-arabic-700-normal.woff2)}</style><script src=${n}.b.js></script>`)}fs.readFile(path.join(root,u),(e,d)=>{r.writeHead(e?404:200,{'content-type':u.endsWith('js')?'text/javascript':'application/octet-stream'});r.end(d)})}).listen(0);
const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await br.newPage({viewport:{width:400,height:400}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&!/404/.test(m.text())&&console.log(m.text().slice(0,300)));
await p.goto(`http://localhost:${srv.address().port}/x.html`);await p.evaluate(async()=>{await document.fonts.load('90px Lilita');await document.fonts.load('90px Nas','جگنو');await window.load()});
const get=async t=>Buffer.from((await p.evaluate(t=>window.frame(t),t)).split(',')[1],'base64');
if(mode=='cover'){await p.evaluate(()=>{window.NOCAP=1});fs.writeFileSync(n+'.art.jpg',await get(+a))}
else if(mode=='still'){let i=0;for(const t of a.split(','))fs.writeFileSync(`s_${n}_${String(i++).padStart(2,'0')}.jpg`,await get(+t))}
else{const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','tmp_'+out],{stdio:['pipe','inherit','inherit']});
for(let i=+a;i<+b;i++){if(!ff.stdin.write(await get(i/30)))await new Promise(r=>ff.stdin.once('drain',r))}ff.stdin.end();const c=await new Promise(r=>ff.on('close',r));if(!c)fs.renameSync('tmp_'+out,out)}
await br.close();srv.close()})();
