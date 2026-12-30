import * as T from 'three';
export function holder(group,o,solid){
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
