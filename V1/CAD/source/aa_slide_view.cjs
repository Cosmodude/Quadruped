// Bundle a local, offline viewer from the assembly vertices exported by aa_slide.py.
const fs=require('fs'), path=require('path'), root=path.resolve(__dirname,'../../Assembly'),
      modules=path.join(root,'../../.render/node_modules');
const js=require(modules+'/esbuild').buildSync({entryPoints:[path.join(__dirname,'aa_slide_view.js')],
  nodePaths:[modules],bundle:true,minify:true,write:false}).outputFiles[0].text;
const mesh=fs.readFileSync(path.join(root,'../../.temp/aa-slide-mesh.json'),'utf8');
fs.writeFileSync(path.join(root,'AA-slide','Assembly.html'),`<!doctype html><html lang=en>
<meta charset=utf-8><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Quadruped V1 · AA slide assembly</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#edf2f2;color:#162f41;font:16px/1.5 -apple-system,BlinkMacSystemFont,Arial,sans-serif}
main{display:grid;grid-template-columns:minmax(0,1fr) 350px;height:100dvh}
#model{position:relative;min-height:0;min-width:0;background:radial-gradient(#fff,#dce6e6)}
canvas{display:block;width:100%;height:100%}aside{background:white;padding:30px 24px;overflow:auto}
h1{font-size:29px;margin:6px 0 22px;letter-spacing:-1px}h2{font-size:21px;margin:7px 0}
p{color:#42596a;font-size:15px;margin:0 0 20px}small,header{font:600 12px ui-monospace,monospace;color:#11736e;letter-spacing:1px}
header,footer{position:absolute;pointer-events:none;left:20px;top:20px}footer{top:auto;bottom:15px;font-size:13px}
button{border:0;border-radius:7px;padding:12px 10px;font-weight:600;color:#173043;background:#eaf0f2;cursor:pointer}
#play{background:#087169;color:white;flex-grow:1}nav{display:flex;gap:6px}input{width:100%;margin:24px 0 15px;accent-color:#0b776e}
section{border-top:1px solid #dbe3e7;margin-top:24px;padding-top:21px}
@media(max-width:740px){main{display:block}#model{height:51dvh}aside{padding:16px}h1{font-size:21px;margin-bottom:8px}input{margin-top:12px}section{margin-top:15px;padding-top:10px}}
</style>
<main><div id=model><header>V1 &nbsp; / &nbsp; BATTERY BAY</header><footer>Drag to orbit · Scroll to zoom</footer></div>
<aside><small>QUADRUPED &nbsp; / &nbsp; 4 × AA</small><h1>Sliding cartridge</h1>
<nav><button id=play>Play assembly</button><button id=explode>Load view</button><button id=reset>Fit</button></nav><button style="width:100%;margin-top:7px;background:#ffe8d5" id=swap>Show battery change</button>
<input type=range id=progress aria-label="Assembly step" min=0 max=7 step=.005 value=7>
<small id=count></small><h2 id=title></h2><p id=detail></p>
<section><small>HARDWARE</small><h2>4 × PT M2 × 8 mm</h2><p>The teal rail and red tab print as one piece. Four screws stay in the deck. Support the amber drawer during removal.</p>
<small>FIT PROTOTYPE</small><p>Latch flex is estimated. Holder, cells and loose lead are illustrative. Check actual polarity markings and clearances. Keep power disconnected. Legs and top electronics hidden.</p></section>
</aside></main><script>const data=${mesh};${js}</script><!-- ${fs.readFileSync(modules+'/three/LICENSE','utf8')} -->`);
