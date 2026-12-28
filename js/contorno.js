// Línea de tinta en los objetos cercanos del escenario, sacada de la profundidad. En una superficie plana la profundidad cambia parejo: solo marca bordes y esquinas
import * as THREE from 'three';
import { Pass, FullScreenQuad } from 'three/addons/postprocessing/Pass.js';
export class Contorno extends Pass {
  constructor(cam) { super(); this.cam = cam; this.mat = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { a: { value: null }, d: { value: null }, p: { value: new THREE.Vector2() }, n: { value: .1 }, f: { value: 900 } }, vertexShader: 'varying vec2 u; void main(){ u=uv; gl_Position=vec4(position.xy,0.,1.); }', fragmentShader: `uniform sampler2D a; uniform highp sampler2D d; uniform vec2 p; uniform float n,f; varying vec2 u;
    float iz(vec2 q){ return mix(1./n,1./f,texture2D(d,q).x); } // inverso de la distancia
    void main(){ vec4 c=texture2D(a,u); float z=iz(u), D=1./z; if(D<70.){ float w=mix(1.5,.9,smoothstep(4.,30.,D)); vec2 x=vec2(p.x*w,0.), y=vec2(0.,p.y*w); float l=iz(u-x),r=iz(u+x),t=iz(u+y),b=iz(u-y); float ex=2.*z-l-r, ey=2.*z-t-b; float e=max(abs(ex),abs(ey))/z; // la línea cae del lado de adelante
        float k=smoothstep(.02,.09,e)*step(-.004,max(ex,ey)/z)*.85; k=max(k,smoothstep(.006,.03,max(ex,ey)/z)*.4); k*=1.-smoothstep(16.,62.,D); k*=smoothstep(.6,1.6,D)*smoothstep(.3,.95,c.a); c.rgb=mix(c.rgb,c.rgb*vec3(.12,.09,.13),k); } gl_FragColor=vec4(c.rgb,1.); }` }); this.q = new FullScreenQuad(this.mat); }
  setSize(w, h) { this.mat.uniforms.p.value.set(1 / w, 1 / h); }
  render(R, w, r) { const u = this.mat.uniforms; u.a.value = r.texture; u.d.value = r.depthTexture; u.n.value = this.cam.near; u.f.value = this.cam.far; R.setRenderTarget(this.renderToScreen ? null : w); this.q.render(R); }
}
