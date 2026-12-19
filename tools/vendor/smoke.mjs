// Loads each vendored library from disk in Chromium with the network blocked, and fails if any does not start.
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
import { readFileSync } from 'fs';
const V = new URL('.', import.meta.url).pathname;
const g = readFileSync(V + 'gsap-3.13.0/gsap.min.js', 'utf8') + readFileSync(V + 'gsap-3.13.0/ScrollTrigger.min.js', 'utf8');
const l = readFileSync(V + 'lenis-1.3.32/lenis.min.js', 'utf8');
const t = readFileSync(V + 'three-0.187.0/three.module.min.js', 'utf8');
const html = `<!doctype html><body style="height:3000px"><canvas id=c width=64 height=64></canvas>
<script>${g}</script><script>${l}</script>
<script type=text/plain id=three>${t.replace(/<\/script/g, '<\\/script')}</script>
<script type=module>
const {REVISION,WebGLRenderer,Scene,OrthographicCamera,Mesh,PlaneGeometry,ShaderMaterial}=await import(URL.createObjectURL(new Blob([document.getElementById('three').textContent],{type:'text/javascript'})));
window.T={REVISION, ok:!!WebGLRenderer};
try{const r=new WebGLRenderer({canvas:document.getElementById('c')});const s=new Scene();const c=new OrthographicCamera(-1,1,1,-1,0,1);
s.add(new Mesh(new PlaneGeometry(2,2),new ShaderMaterial({fragmentShader:'void main(){gl_FragColor=vec4(1.,0.,0.,1.);}'})));r.render(s,c);window.T.render=true}catch(e){window.T.render='no webgl: '+e.message}
</script>`;
const b = await chromium.launch(); const p = await b.newPage();
const errs = []; p.on('pageerror', e => errs.push(e.message));
await p.route('**/*', r => r.request().url().startsWith('http') ? (errs.push('outside request: ' + r.request().url()), r.abort()) : r.continue());
await p.setContent(html); await p.waitForFunction(() => window.T, null, { timeout: 10000 }).catch(() => errs.push('three did not start'));
const res = await p.evaluate(() => ({ gsap: window.gsap?.version, scrollTrigger: !!window.ScrollTrigger, lenis: typeof window.Lenis === 'function' && !!new window.Lenis().raf, three: window.T }));
await b.close();
console.log(JSON.stringify(res));
const ok = res.gsap && res.scrollTrigger && res.lenis && res.three?.ok && !errs.length;
if (errs.length) console.log('errors:', errs.join(' | '));
console.log(ok ? 'PASS vendored libraries start offline' : 'FAIL'); process.exit(ok ? 0 : 1);
