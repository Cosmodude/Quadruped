const fs=require('fs'),p=require('path'),here=__dirname,root=p.resolve(here,'../../Assembly'),modules=p.resolve(here,'../../../.render/node_modules');
const js=require(modules+'/esbuild').buildSync({entryPoints:[here+'/view.js'],nodePaths:[modules],bundle:true,minify:true,write:false}).outputFiles[0].text;
const read=x=>fs.readFileSync(x,'utf8');
const html=read(here+'/view.html').replace('__DATA__',()=>read(root+'/review/meshes.json')).replace('__FRAMES__',()=>read(root+'/review/timeline.json')).replace('__JS__',()=>js);
fs.writeFileSync(root+'/V1-viewer.html',html+'\n<!-- '+read(modules+'/three/LICENSE')+' -->');
