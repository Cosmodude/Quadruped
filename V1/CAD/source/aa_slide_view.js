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
const pieces=[],flex=[],spec=data.latch;
const bend=x=>{
  const r=Math.max(0,(spec.root-x)/(spec.root-spec.press));
  return spec.stroke*(r<1?r*r*(3-r)/2:1+1.5*(r-1));
};
function solid(parent,geo,color,x=0,y=0,z=0,outline=false){
  const obj=new T.Mesh(geo,new T.MeshStandardMaterial({color,roughness:.6,side:T.DoubleSide}));
  obj.position.set(x,y,z);parent.add(obj);
  if(outline)obj.add(new T.LineSegments(new T.EdgesGeometry(geo,25),
    new T.LineBasicMaterial({color:0x132737,transparent:true,opacity:.38})));
  return obj;
}
for(const [name,o] of Object.entries(data)){
  const group=new T.Group();scene.add(group);pieces.push([group,o.step]);
  if(o.step!==4){
    const geo=new T.BufferGeometry();
    geo.setAttribute('position',new T.Float32BufferAttribute(o.v,3));geo.setIndex(o.f);geo.computeVertexNormals();
    const mesh=solid(group,geo,o.color,0,0,0,true);
    if(name==='latch')mesh.traverse(obj=>{
      const attr=obj.geometry.attributes.position;
      flex.push([attr,attr.array.slice()]);
    });
    continue;
  }
  // Illustrate a holder within the 64 x 58 x 16 envelope, open toward deck.
  const casing=(a,b,c,x,y,z)=>solid(group,new T.BoxGeometry(a,b,c),o.color,x,y,z,true);
  casing(64,1.4,58,0,-26.5,0);
  for(const s of [-1,1]){
    casing(1,14.6,58,31.5*s,-18.5,0);
    casing(62,14.6,2,0,-18.5,28*s);
  }
  for(let i=0;i<4;i++){
    const x=(i-1.5)*15.35;
    for(const [z,len,r,color] of [[0,50,7.1,0x9bced3],[17*(i%2?-1:1),11,7.13,0xf0a84d]]){
      solid(group,new T.CylinderGeometry(r,r,len,36),color,x,-18.55,z).rotation.x=Math.PI/2;
    }
  }
  for(const s of [-1,1]){
    const path=[[-32,-15.5,-18+s],[-48,-15.5,-18+s],[-70,-15.5,-18+s]].map(v=>new T.Vector3(...v));
    solid(group,new T.TubeGeometry(new T.CatmullRomCurve3(path),8,.84,10),s<0?0x232836:0xc64731);
  }
  solid(group,new T.CylinderGeometry(4,4,14,24),0x1e303e,-77,-15.5,-18).rotation.z=Math.PI/2;
  solid(group,new T.CylinderGeometry(2.75,2.75,9,24),0xadb8be,-88.5,-15.5,-18).rotation.z=Math.PI/2;
}
const captions=[
 ['Prepare the deck','Disconnect power. Fit the guard screws first. Remove the old tray, pack and pads. The rear of the robot is on the left.'],
 ['Seat the rail','Place the flat face of part 15 against the four bosses under the deck. Point the ribbed red tab to the rear.'],
 ['Fasten from below','Hand tighten four screws into the deck. The heads must sit inside their recesses. Check that the tab springs back freely.'],
 ['Drawer out','Support the drawer as it leaves the guides. Lift the holder out to change cells. Follow the polarity marks on the actual holder.'],
 ['Load the holder','Test empty first. Set the holder in part 16 with the open face up. Run its 64 mm side front to back. Keep the lead beside the latch and the plug outside.'],
 ['Engage the guides','Slide the beveled edges into the guides. Stop about 14 mm short of home, with the amber lug just behind the red tooth. Keep the wires on the opposite side from the tab.'],
 ['Press and slide','Push the offset ribbed pad toward the deck until the lug clears the tooth. Support the drawer just above its seat. Slide it forward to the stop.'],
 ['Check the lock','Lower the drawer onto its rails and let the tab spring back. Gently pull on the amber grip to check it holds. Test over a soft surface before walking.']];
const change=[
 ['Unplug first','Power off and unplug the holder. Support the drawer. Press the red tab toward the deck and lift the drawer slightly.'],
 ['Pull back 14 mm','Hold the offset tab up and pull the amber grip rearward about 14 mm. Release the tab as soon as the lug clears the tooth.'],
 ['Slide the drawer out','Move your finger clear. Support the drawer and pull it straight back out of both guides. Set it on a stable surface.'],
 ['Lift the holder','Change cells with the holder outside the robot. Follow its polarity marks. Press Continue to see how to fit it again.']];
let t=7,reverse=false,playing=false,last=0,wide=0;
const ease=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)};
function resize(){
  const w=host.clientWidth,h=host.clientHeight;
  renderer.setSize(w,h,false);
  const f=Math.max(71+wide*25,(212+wide*113)*h/w/2);
  Object.assign(camera,{left:-f*w/h,right:f*w/h,top:f,bottom:-f});camera.updateProjectionMatrix();
}
function home(top=false){
  camera.zoom=1;orbit.target.set(-10-wide*53,-12,0);
  camera.position.copy(orbit.target).add(top?new T.Vector3(-72,172,184):new T.Vector3(-129,-91,200));resize();orbit.update();
}
function update(){
  const out=1-(1-spec.park/spec.pull)*ease(t-4)-spec.park/spec.pull*ease((t-5.38)/.62);
  const press=ease((t-5)/.38)*(1-ease((t-6.25)/.75)),lift=spec.lift*(1-ease((t-6)*4));
  const zoom=ease(t-2)*out;
  if(zoom!==wide){
    const delta=(wide-zoom)*53;
    camera.position.x+=delta;orbit.target.x+=delta;wide=zoom;resize();
  }
  for (const [obj,s] of pieces){
    obj.visible=s<3||t>2;
    obj.position.set(0,0,0);
    if(s===1)obj.position.y=-40*(1-ease(t));
    if(s===2)obj.position.y=-40*(1-ease(t-1))-40*(1-ease(t));
    if(s>=3){
      obj.position.x=-spec.pull*out;
      obj.position.y=lift+(s===4?34*(1-ease(t-3)):0);
      obj.traverse(o=>{if(o.material){o.material.transparent=true;
        o.material.opacity=ease(t-2)*(o.isMesh?1:.38);}});
    }
  }
  for(const [a,initial] of flex){
    for(let i=0;i<a.count;i++)a.setY(i,initial[3*i+1]+press*bend(initial[3*i]));
    a.needsUpdate=true;
  }
  const i=Math.ceil(t);
  const r=Math.min(3,Math.floor(7-t));
  $('progress').value=t;$('count').textContent=reverse?'CHANGE 0'+(r+1)+' / 04':i?'STEP 0'+i+' / 07':'START';
  const caption=reverse?change[r]:captions[i];
  $('title').textContent=caption[0];$('detail').textContent=caption[1];
  $('play').textContent=playing?'Pause':t===7?'Play assembly':'Continue';
}
$('play').onclick=()=>{
  if(!playing&&t===7&&!reverse){t=0;reverse=false;home()}
  if(!playing&&t===3)reverse=false;
  playing=!playing;update();
};
$('swap').onclick=()=>{t=7;reverse=playing=true;home();update()};
$('explode').onclick=()=>{playing=reverse=false;t=3;update();home(true)};
$('reset').onclick=()=>{playing=reverse=false;t=7;update();home()};
$('progress').oninput=()=>{playing=reverse=false;t=+$('progress').value;update()};
new ResizeObserver(resize).observe(host);home();update();
function tick(now){
  if(playing){
    t=Math.max(reverse?3:0,Math.min(7,t+(reverse?-1:1)*Math.min(now-last,100)/2950));
    if(t===(reverse?3:7))playing=false;
    update();
  }
  last=now;renderer.render(scene,camera);requestAnimationFrame(tick);
}
requestAnimationFrame(tick);
