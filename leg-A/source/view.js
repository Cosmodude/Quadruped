import * as T from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
const $=id=>document.getElementById(id), stage=$('stage'), scene=new T.Scene(), camera=new T.OrthographicCamera(-1,1,1,-1,.1,1500);
const render=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
render.setPixelRatio(Math.min(devicePixelRatio,2));stage.appendChild(render.domElement);
const controls=new OrbitControls(camera,render.domElement); controls.minZoom=.5;controls.maxZoom=10;
scene.add(new T.HemisphereLight(0xffffff,0xa6b9ce,1.85));
function sun(x,y,z,p){let l=new T.DirectionalLight(0xffffff,p);l.position.set(x,y,z);scene.add(l)}
sun(-3,6,5,1.95);sun(4,2,-3,1.2);
const m={};
for(const [n,a] of Object.entries(D.items)){
 let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(a.v,3));g.setIndex(a.f);g.computeVertexNormals();
 let mesh=new T.Mesh(g,new T.MeshStandardMaterial({color:a.color,roughness:.6,metalness:n.includes('ear')||n.includes('lock')?.38:.03,side:T.DoubleSide}));
 let lines=new T.LineSegments(new T.EdgesGeometry(g,28),new T.LineBasicMaterial({color:0x102e42,transparent:true,opacity:.43}));mesh.add(lines);
 scene.add(mesh);m[n]=mesh;
}
let assembly=false,playing=false,last=0,turn=0;
function resize(){
 let w=stage.clientWidth,h=stage.clientHeight;render.setSize(w,h,false);
 let f=Math.max(assembly?174:142,(assembly?260:112)*h/w)/2;
 Object.assign(camera,{left:-f*w/h,right:f*w/h,top:f,bottom:-f});camera.updateProjectionMatrix()
}
function reset(){
 turn=0; camera.zoom=1;controls.target.set(...(assembly?[0,-33,47]:[4,-35,11]));camera.position.copy(controls.target).add(new T.Vector3(...(assembly?[-92,88,460]:[-240,120,470])));resize();controls.update()
}
const tips=[
 ['Slide both motors in','With the output shafts facing you, slide the cases up into the open forks. Keep the tabs on the front faces and the wires behind the forks.'],
 ['Secure the tabs','Check pilot holes against the supplied screws. Drive both screws on each servo from the front. Centre both servos while unloaded, then disconnect power.'],
 ['Seat the horns','From the back, seat a double arm in each long pocket, with the splined socket facing its motor. Check for rocking or a proud hub.'],
 ['Retain both horns','Thread two thin ties per horn through the slots. Keep the heads on the front, snug evenly, then trim. Check that the rear straps clear the case.'],
 ['Fit the thigh','Line up the hip horn over the centred spline, then press straight on. Support the back of the servo and keep the knee lead clear.'],
 ['Lock the hip','Install the supplied centre screw through the round opening. The screwdriver goes straight in from the front.'],
 ['Fit the shin','Press the lower leg onto the centred knee spline. Use the nearest spline position to the illustrated bend. Trim the zero angles in software.'],
 ['Lock and inspect','Fit the knee centre screw. Secure the hip plate in a fixture. Route loose leads behind the leg, then begin with short unloaded moves.']
];
function update(){
 const t=+$('progress').value,h=(assembly?22:+$('hip').value)*Math.PI/180,k=-(assembly?44:+$('knee').value)*Math.PI/180;
 const ramp=(a,b)=>{let u=Math.min(1,Math.max(0,(t-a)/(b-a)));return u*u*(3-2*u)};
 if(assembly){
  const angle=-2.72*(ramp(1.82,2.18)-ramp(3.06,3.55))-.78*(ramp(3.7,4.2)-ramp(4.94,5.4)+ramp(5.74,6.2)-ramp(6.95,7.4));
  camera.position.sub(controls.target).applyAxisAngle(new T.Vector3(0,1,0),angle-turn).add(controls.target);turn=angle;controls.update();
 }
 const ax=assembly?67*(1-ramp(4,4.5)):0,az=assembly?40*(1-ramp(4.5,5)):0;
 const bx=assembly?67*(1-ramp(6,6.5)):0,bz=assembly?78*(1-ramp(6.5,7)):0;
 for(const [n,obj] of Object.entries(m)){
  let g=D.items[n].g,theta=g===0?0:g===1?h:h+k;
  let x=g===2?D.L*Math.sin(h):0,y=g===2?-D.L*Math.cos(h):0,z=g===2?D.KZ:0;
  if(assembly){
   x+=g===0?-ax:g===1?0:bx;
   if(g===1)z+=az;if(g===2)z+=bz;
   if(/case|cap|wire|shaft/.test(n)){const dy=-27*(1-ramp(0,.92));y+=dy*Math.cos(theta);x-=dy*Math.sin(theta)}
   if(n.includes('ear'))z+=26*(1-ramp(1,1.88));
   if(n.includes('horn'))z-=25*(1-ramp(2.24,2.95));
   if(n.includes('lock')){let a=g===1?5:7;z+=26*(1-ramp(a,a+.88))}
  }
  obj.visible=!assembly||(!n.includes('tie')||t>=(n.endsWith('L')?3.25:3.7))&&(!n.includes('lock')||t>=(g===1?5:7));
  obj.position.set(x,y,z); obj.rotation.z=theta;
 }
 const N=+$('mass').value,dx=D.L*Math.sin(h)+D.R*Math.sin(h+k),dy=D.L*Math.cos(h)+D.R*Math.cos(h+k);
 const tau=x=>(Math.abs(x)*N/10000).toFixed(3)+' kgf·cm';
 for(const [id,v] of Object.entries({hval:$('hip').value+'°',kval:$('knee').value+'°',massval:N+' g',tauh:tau(dx),tauk:tau(D.R*Math.sin(h+k)),height:dy.toFixed(1)+' mm',offset:dx.toFixed(1)+' mm'}))$(id).textContent=v;
 let i=Math.min(7,Math.floor(t)); $('count').textContent=(i+1)+' / 8';$('title').textContent=tips[i][0];$('body').textContent=tips[i][1];
}
function play(p){playing=p;$('play').textContent=p?'Pause':+$('progress').value>=8?'Replay':'Play'}
function mode(a){elapsed=0;assembly=a;$('test').hidden=a;$('assembly').hidden=!a;$('pose').classList.toggle('active',!a);$('build').classList.toggle('active',a);$('progress').value=0;play(a);reset();update()}
$('build').onclick=()=>mode(true);$('pose').onclick=()=>mode(false);$('reset').onclick=reset;
$('play').onclick=()=>{if(+$('progress').value>=8)$('progress').value=0;play(!playing)};
document.querySelectorAll('input').forEach(el=>el.oninput=()=>{play(false);update()});
new ResizeObserver(resize).observe(stage);reset();update();
let elapsed=0;
function tick(time){
 if(playing){elapsed+=Math.min(time-last,80)/3500;let dt=Math.floor(elapsed*100)/100,t=+$('progress').value+dt;elapsed-=dt;$('progress').value=Math.min(t,8);if(t>=8)play(false);update()}
 last=time;render.render(scene,camera);requestAnimationFrame(tick)
}requestAnimationFrame(tick)
