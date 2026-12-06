---
name: threejs
description: 3D na web com Three.js — cena, câmera, luz, materiais, objetos girando, partículas, modelos .glb/.gltf, OrbitControls, animação com GSAP, fundo 3D de site. Use quando pedirem 3D, Three.js ou WebGL.
---

# Three.js

## Instalar (import map, sem build)
```html
<script type="importmap">
{ "imports": {
  "three": "https://cdn.jsdelivr.net/npm/three@0.170/build/three.module.js",
  "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.170/examples/jsm/"
} }
</script>
<script type="module"> import * as THREE from "three"; </script>
```
npm: `npm create vite@latest` → `npm i three`.

## Esqueleto (sempre estes 5 pedaços)
```js
const cena = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(50, innerWidth / innerHeight, 0.1, 100);
camera.position.set(0, 1, 5);
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.setSize(innerWidth, innerHeight);
document.body.appendChild(renderer.domElement);

cena.add(new THREE.AmbientLight(0xffffff, 0.4));
const sol = new THREE.DirectionalLight(0xffffff, 2); sol.position.set(3, 5, 2); cena.add(sol);

const cubo = new THREE.Mesh(new THREE.BoxGeometry(1,1,1), new THREE.MeshStandardMaterial({ color: 0x4f7cff, roughness: .4 }));
cena.add(cubo);

const relogio = new THREE.Clock();
renderer.setAnimationLoop(() => {
  const t = relogio.getElapsedTime();
  cubo.rotation.y = t * 0.8;
  renderer.render(cena, camera);
});
addEventListener("resize", () => {
  camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
});
```

## Peças úteis
- Formas: `SphereGeometry`, `TorusKnotGeometry`, `PlaneGeometry`, `IcosahedronGeometry`.
- Materiais: `MeshStandardMaterial` (realista, precisa luz), `MeshNormalMaterial` (colorido, sem luz), `MeshPhysicalMaterial` (vidro: `transmission:1`).
- Girar com o mouse: `import { OrbitControls } from "three/addons/controls/OrbitControls.js"; const c = new OrbitControls(camera, renderer.domElement); c.enableDamping = true;` (chame `c.update()` no loop).
- Modelo 3D: `GLTFLoader` → `new GLTFLoader().load("modelo.glb", g => cena.add(g.scene))`. Precisa de servidor (`npx serve`). Animações do modelo: `AnimationMixer`.
- Partículas:
```js
const n = 2000, pos = new Float32Array(n * 3).map(() => (Math.random() - .5) * 10);
const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(pos, 3));
cena.add(new THREE.Points(g, new THREE.PointsMaterial({ size: .03, color: 0xffffff })));
```
- Parallax do mouse: guarde `mouse.x = e.clientX/innerWidth - .5` e no loop `camera.position.x += (mouse.x - camera.position.x) * .05`.

## Com GSAP / scroll
```js
gsap.to(cubo.rotation, { y: Math.PI * 2, scrollTrigger: { scrub: true } });
gsap.to(camera.position, { z: 2, duration: 2, ease: "power2.inOut" });
```
Canvas fixo de fundo: `renderer.domElement.style.cssText = "position:fixed;inset:0;z-index:-1"`.

## Desempenho
- `setPixelRatio(min(dpr,2))`, poucas luzes, reuse geometrias/materiais, `dispose()` ao remover.
- React? Use React Three Fiber (`@react-three/fiber` + `@react-three/drei`).
