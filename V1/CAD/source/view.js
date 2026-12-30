import {holder} from './holder.js';
import * as T from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
const $=id=>document.getElementById(id), stage=$('stage'), scene=new T.Scene(), camera=new T.OrthographicCamera(-1,1,1,-1,.1,1500);
const render=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
render.setPixelRatio(Math.min(devicePixelRatio,2));stage.appendChild(render.domElement);
const controls=new OrbitControls(camera,render.domElement); controls.minZoom=.5;controls.maxZoom=10;
scene.add(new T.HemisphereLight(0xffffff,0xa6b9ce,1.85));
function sun(x,y,z,p){let l=new T.DirectionalLight(0xffffff,p);l.position.set(x,y,z);scene.add(l)}
sun(-3,6,5,1.95);sun(4,2,-3,1.2);
const template={},items={};
for(const [n,a] of Object.entries(D.geo)){
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(a.v,3));g.setIndex(a.f);g.computeVertexNormals();
 const mesh=new T.Mesh(g,new T.MeshStandardMaterial({color:a.color,roughness:.68,metalness:/ear|lock|Bolt|Deck/.test(n)?.36:.035,side:T.DoubleSide}));
 mesh.add(new T.LineSegments(new T.EdgesGeometry(g,28),new T.LineBasicMaterial({color:0x172f44,transparent:true,opacity:.36})));template[n]=mesh
}
for(const [n,it] of Object.entries(D.items)){
 const assembly=n==='AA-holder-envelope',mesh=assembly?new T.Group():template[it.key].clone();
 if(assembly)holder(mesh,D.geo[it.key],(parent,geo,color,x,y,z)=>{
   const m=new T.Mesh(geo,new T.MeshStandardMaterial({color,roughness:.6}));
   m.position.set(x,y,z);parent.add(m);return m;
 });
 scene.add(mesh);items[n]=mesh;
}
const beam=new T.BufferGeometry(),spec=D.latch;
beam.setAttribute('position',new T.Float32BufferAttribute(spec.v,3));
beam.setIndex(spec.f);beam.computeVertexNormals();
items['15-AA-rail'].add(new T.Mesh(beam,new T.MeshStandardMaterial({color:spec.color,side:T.DoubleSide})));
let priorPress=0;
function flex(press){
 if(press===priorPress)return;
 priorPress=press;
 const pos=beam.attributes.position;
 for(let i=0;i<pos.count;i++){
  const r=Math.max(0,(spec.root-pos.getX(i))/(spec.root-spec.press));
  pos.setY(i,spec.v[3*i+1]+press*spec.stroke*(r<1?r*r*(3-r)/2:1+1.5*(r-1)));
 }
 pos.needsUpdate=true;beam.computeVertexNormals();
}
let wires=new T.Group();scene.add(wires);
function wire(points,col,r=.79){
 const curve=new T.CatmullRomCurve3(points.map(p=>new T.Vector3(...p)),false,'centripetal');
 wires.add(new T.Mesh(new T.TubeGeometry(curve,64,r,8,false),new T.MeshStandardMaterial({color:col,roughness:.8})))
}
let grid=new T.GridHelper(260,26,0xacc3c8,0xb7cdd2);grid.material.transparent=true;grid.material.opacity=.37;scene.add(grid)
let feet=[];
for(let n=0;n<4;n++){
 const blob=new T.Group();
 for(let i=1;i<=12;i++){
 let circle=new T.Mesh(new T.CircleGeometry(i*1.3,36),new T.MeshBasicMaterial({transparent:true,opacity:.033,color:0x32444d,depthWrite:false}));circle.rotation.x=-Math.PI/2;circle.scale.y=.63;blob.add(circle)}
 scene.add(blob);feet.push(blob)
}
const titles=[
 ['Seat the servos','Slide each case up through its fork. The tabs rest against the outside face. Drive two supplied ear screws from the outside. Centre the servos unloaded, then disconnect power.'],
 ['Fit the horns','Seat each stock double arm in the pocket on the back of its link. The socket faces the output shaft. Check that the horn sits flush.'],
 ['Secure the horns','Loop two thin ties through each pair of slots, with the heads on the outer face. Trim the tails and check that the centre screw is accessible.'],
 ['Join the thigh','Support the hip motor. Align the thigh with the nearest spline tooth and seat it straight onto the output. Install the small centre screw.'],
 ['Join the shin','Repeat at the knee. Bend the shin back toward the body centre. Set the neutral offsets in software after assembly.'],
 ['Mount the legs','Match diagonal pairs under the deck. Guide the forks onto the deck with the leads inward. Seat two PT M2 × 8 screws per fork from above.'],
 ['Fit the electronics','Use insulating pads and keep the USB port accessible at the rear. The servo board is a space reservation. Check the actual PCA9685 and mounting clearances.'],
 ['Route the harness','Leave slack at each knee. Check all eight leads through the full joint range. Keep cables out of the drawer path.'],
 ['Lower the guard','Point the chevron forward. Clear all wires and the antenna before seating the four posts.'],
 ['Fasten the guard','Install four PT M2 × 8 screws from below while the underside is accessible.'],
 ['Seat the AA rail','Place the flat face of part 15 against the four bosses with the red release tab toward the rear.'],
 ['Secure the rail','Install four PT M2 × 8 screws from below. Keep the heads recessed. Check that the tab springs back freely.'],
 ['Load and latch','Keep power disconnected. Load the holder into part 16, lead opposite the tab. Slide forward, press the tab for the last 14 mm and release. Pull gently to check retention.']
];
let mode=0,playing=false,time=0,prior=0,turn=0,tilt=0;
function size(){
 const w=stage.clientWidth,h=stage.clientHeight;render.setSize(w,h,false);
 let f=Math.max([223,149,338][mode],[269,124,460][mode]*h/w)/2;
 Object.assign(camera,{left:-f*w/h,right:f*w/h,top:f,bottom:-f});camera.updateProjectionMatrix()
}
function reset(){
 camera.zoom=1;turn=tilt=0;controls.target.set(...[[0,-24,0],[D.A+4,-35,D.Z+12],[0,-33,0]][mode]);
 camera.position.copy(controls.target).add(new T.Vector3(...[[345,258,475],[-263,118,485],[365,207,505]][mode]));size();controls.update()
}
function orient(t){
 let ramp=(a,b)=>Math.min(1,Math.max(0,(t-a)/(b-a)));
 const yaw=1.45*(ramp(.82,1.34)-ramp(2.05,2.66)),pitch=.98*ramp(8.85,9.7);
 const s=new T.Spherical().setFromVector3(camera.position.clone().sub(controls.target));s.theta+=yaw-turn;s.phi=Math.max(.1,Math.min(3.04,s.phi+pitch-tilt));
 camera.position.copy(controls.target).add(new T.Vector3().setFromSpherical(s));turn=yaw;tilt=pitch;controls.update()
}
function routes(h,k){
 for(const q of [...wires.children]){q.geometry.dispose();q.material.dispose();wires.remove(q)}
 let num=0;
 for(const [i,j] of Object.values(D.legs)){
  const x=i*(D.A+D.L*Math.sin(h)-28.85*Math.cos(h)),y=-D.L*Math.cos(h)-28.85*Math.sin(h);
  for(let n=0;n<2;n++){
   const u=30+(num++-3.5)*2.54,z=j*(n?25:19);
   let p=n?[[x,y,j*37.55],[i*23,y-2,j*34],[i*25,-18,j*23],[i*24,-5,z],[i*12,1,z]]:[[i*7.15,0,j*19.2],[i*4.5,.1,z]];
   wire(p.concat([[i*5.5,10,z],[i*5.5,17,z],[i*6.5,26,z],[u-5,33,z],[u,34,15],[u,32.1,13]]),n?0xd07029:0x865137,.71)
  }
 }
 wire([[-8,21,12],[-3,26,9],[8,24,9],[14,18,13]],0x194875,1.15)
}
function update(){
 let anim=mode===2,t=time,idx=Math.min(259,Math.floor(20*t)),f=20*t-idx;
 let h=(anim?22:+$('hip').value)*Math.PI/180,k=-(anim?44:+$('knee').value)*Math.PI/180;
 if(anim)orient(t);
 flex(anim?F.press[idx]*(1-f)+F.press[idx+1]*f:0);
 for(const [n,o] of Object.entries(items)){
  const a=D.items[n],path=F.paths[F.ids[n]],p=path[idx],q=path[idx+1];
  o.visible=anim?!!p:mode===1?(a.leg==='FR'):!($('open').checked&&n.startsWith('guard'));
  if(!o.visible)continue;
  if(a.leg){
   const [i,j]=D.legs[a.leg],v=a.g===2;
   o.rotation.z=i*(a.g?h+(v?k:0):0);o.scale.set(i,1,j);
   o.position.set(i*(D.A+(v?D.L*Math.sin(h):0)),v?-D.L*Math.cos(h):0,j*(D.Z+(v?D.K:0)));
  }else o.position.set(0,0,0);
  if(anim)o.position.add(new T.Vector3(...p.map((u,i)=>u+f*((q||p)[i]-u))))
 }
 const foot=D.A+D.L*Math.sin(h)+D.R*Math.sin(h+k),drop=D.L*Math.cos(h)+D.R*Math.cos(h+k)+5.4;
 grid.visible=mode===0;grid.position.y=-drop-.13;
 Object.values(D.legs).forEach(([i,j],idx)=>{feet[idx].visible=mode===0;feet[idx].position.set(i*foot,-drop-.02,j*(D.Z+D.K+15.85))});
 $('hval').textContent=$('hip').value+'°';$('kval').textContent=$('knee').value+'°';
 $('height').textContent=drop.toFixed(1)+' mm';$('span').textContent=(2*foot).toFixed(1)+' mm';
 $('torque').textContent=(.015*Math.abs(D.R*Math.sin(h+k))).toFixed(3)+' kgf·cm';
 const u=Math.min(12,Math.floor(t));$('count').textContent=(u+1)+' / 13';$('title').textContent=titles[u][0];$('body').textContent=titles[u][1];
 const show=anim?t>=7.93:mode===0&&$('routes').checked;
 if(show&&(!wires.visible||!anim))routes(h,k);wires.visible=show;
 $('note').textContent=mode===1?'Front right also fits rear left. Mirror the fork and thigh for the opposite diagonal. The shin is shared.':'Dimensions exclude loose leads and the plug. Sliders change the height and toe spacing. Torque assumes a static vertical foot load.';
 $('hint').textContent=show?'Illustrative routes only. Verify connector space, bend radius, cable lengths and strain relief on hardware.':'Check the horn, screw pilots and cable clearances on one leg before loading the robot.'
}
wires.visible=false;
function play(p){playing=p;$('play').textContent=p?'Pause':time>=13?'Replay':'Play'}
function change(i){mode=i;time=0;$('progress').value=0;$('assembly').hidden=i!==2;$('test').hidden=i===2;$('toggles').hidden=i!==0;['whole','leg','build'].forEach((id,k)=>$(id).classList.toggle('active',k===i));play(i===2);reset();update()}
$('whole').onclick=()=>change(0);$('leg').onclick=()=>change(1);$('build').onclick=()=>change(2);$('reset').onclick=()=>{reset();update()};
$('neutral').onclick=()=>{$('hip').value=22;$('knee').value=44;update()};
$('play').onclick=()=>{if(time>=13)time=0;play(!playing)};
for(const id of ['hip','knee','open','routes','progress'])$(id).oninput=()=>{time=+$('progress').value;play(false);update()};
new ResizeObserver(size).observe(stage);change(0);
function tick(t){if(playing){time=Math.min(13,time+Math.min(t-prior,80)/3400);$('progress').value=time;if(time===13)play(false);update()}prior=t;render.render(scene,camera);requestAnimationFrame(tick)}
requestAnimationFrame(tick)
