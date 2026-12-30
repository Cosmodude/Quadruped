import * as T from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
const $=s=>document.getElementById(s), host=$('model'), scene=new T.Scene();
const camera=new T.OrthographicCamera(-1,1,1,-1,.1,1500);
const renderer=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
renderer.setPixelRatio(Math.min(devicePixelRatio,2));
host.appendChild(renderer.domElement);
const orbit=new OrbitControls(camera,renderer.domElement);
orbit.minZoom=.6;orbit.maxZoom=7;
scene.add(new T.HemisphereLight(0xffffff,0xf1f4ff,1.75));
for (const [x,y,z,p] of [[2,-5,3,2.1],[-4,2,1,1.65],[3,1,-4,.7]]){
  let lamp=new T.DirectionalLight(0xffffff,p);lamp.position.set(x,y,z);scene.add(lamp);
}
const pieces=[];
function solid(parent,geo,color,x=0,y=0,z=0,outline=false){
  const obj=new T.Mesh(geo,new T.MeshStandardMaterial({color,roughness:.6,side:T.DoubleSide}));
  obj.position.set(x,y,z);parent.add(obj);
  if(outline)obj.add(new T.LineSegments(new T.EdgesGeometry(geo,25),
    new T.LineBasicMaterial({color:0x132737,transparent:true,opacity:.38})));
  return obj;
}
for(const [name,o] of Object.entries(data)){
  const group=new T.Group();scene.add(group);pieces.push([group,o.step]);
  if(o.step!==3){
    const geo=new T.BufferGeometry();
    geo.setAttribute('position',new T.Float32BufferAttribute(o.v,3));geo.setIndex(o.f);geo.computeVertexNormals();
    solid(group,geo,o.color,0,0,0,true);continue;
  }
  // Illustrate a holder within the 64 x 58 x 16 envelope, open toward deck.
  const casing=(a,b,c,x,y,z)=>solid(group,new T.BoxGeometry(a,b,c),o.color,x,y,z,true);
  casing(64,1.4,58,0,-26.3,0);
  for(const s of [-1,1]){
    casing(1,14.6,58,31.5*s,-18.3,0);
    casing(62,14.6,2,0,-18.3,28*s);
  }
  for(let i=0;i<4;i++){
    const x=(i-1.5)*15.35;
    for(const [z,len,r,color] of [[0,50,7.1,0x9bced3],[17*(i%2?-1:1),11,7.13,0xf0a84d]]){
      solid(group,new T.CylinderGeometry(r,r,len,36),color,x,-18.35,z).rotation.x=Math.PI/2;
    }
  }
  for(const s of [-1,1]){
    const path=[[-32,-18,s],[-45,-18,s],[-57,-15,s],[-68,-8,s+3]].map(v=>new T.Vector3(...v));
    solid(group,new T.TubeGeometry(new T.CatmullRomCurve3(path),22,.84,10),s<0?0x232836:0xc64731);
  }
  solid(group,new T.CylinderGeometry(4,4,14,24),0x1e303e,-74,-8,3).rotation.z=Math.PI/2;
  solid(group,new T.CylinderGeometry(2.75,2.75,9,24),0xadb8be,-85,-8,3).rotation.z=Math.PI/2;
}
const captions=[
 ['Mounting order','Remove the old tray, pads and battery. Work with an empty deck and the robot upside down. The old tray and the AA bridge share the same holes.'],
 ['Seat the bridge','Bring part 13 up against the four deck bosses. The flat face touches the deck. Point the four pillars away from it.'],
 ['Fasten from below','Drive four screws through the recessed holes. Check that all heads sit below the battery contact surface.'],
 ['Check the holder','Test with an empty holder. Orient the 64 mm length front to back, with the cells facing the bridge. Keep the cable between the rear posts or in an open corner. Support the holder by hand.'],
 ['Close the tray','Lift part 14 around the holder with its tabs inward. Verify the tray sits on all four pillars without pressing the cells or pinching the lead.'],
 ['Secure the case','Add four screws from below. Check retention and swing each leg by hand. Remove the lower tray for battery changes.']];
let t=5,expanded=false,playing=false,last=0;
function resize(){
  const w=host.clientWidth,h=host.clientHeight;
  renderer.setSize(w,h,false);
  const f=Math.max(expanded?105:72,(expanded?187:186)*h/w/2);
  Object.assign(camera,{left:-f*w/h,right:f*w/h,top:f,bottom:-f});camera.updateProjectionMatrix();
}
function home(){
  camera.zoom=1;orbit.target.set(0,expanded?-59:-20,0);
  camera.position.copy(orbit.target).add(new T.Vector3(95,expanded?-85:-146,209));resize();orbit.update();
}
function update(){
  for (const [obj,s] of pieces){
    const k=Math.max(0,Math.min(1,t-s+1));
    obj.visible=expanded||!s||k>0;
    obj.position.y=expanded?-[0,14,30,57,76,94][s]:s?-40*(1-k*k*(3-2*k)):0;
  }
  const i=expanded?0:Math.ceil(t);
  $('progress').value=t;$('count').textContent=i?'STEP 0'+i+' / 05':'START';
  $('title').textContent=captions[i][0];$('detail').textContent=captions[i][1];
  $('play').textContent=playing?'Pause':t===5||expanded?'Play assembly':'Continue';
}
$('play').onclick=()=>{if(expanded||t===5){t=0;expanded=false;home()}playing=!playing;update()};
$('explode').onclick=()=>{expanded=true;playing=false;t=0;home();update()};
$('reset').onclick=()=>{expanded=playing=false;t=5;home();update()};
$('progress').oninput=()=>{playing=false;if(expanded){expanded=false;home()}t=+$('progress').value;update()};
new ResizeObserver(resize).observe(host);home();update();
function tick(now){
  if(playing){t=Math.min(5,t+Math.min(now-last,100)/3450);if(t===5)playing=false;update()}
  last=now;renderer.render(scene,camera);requestAnimationFrame(tick);
}
requestAnimationFrame(tick);
