import { escena, seg, suave, cubica, lerp, LITE, REDUCE } from './escena.js'
import { capitulos } from './capitulos.js'
import { vitrina } from './vitrina.js'

const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)]
const chico = matchMedia('(max-width: 860px)')

// ---- Portada: las palabras suben por detrás de él, cruza un cometa en cada cambio y al final queda la frase
{
  const s = $('#inicio'), pal = $$('.palabras span', s), ciudad = $('.ciudad', s), persona = $('.persona', s), cometa = $('.cometa', s), quien = $('.quien', s), frase = $('.frase', s), [f1, f2] = $$('p', frase)
  const cortes = [0, .24, .46, .68]
  escena(s, { fijo: 0, pinta(p) {
    pal.forEach((el, i) => {
      const entra = i ? cubica(seg(p, cortes[i] - .02, cortes[i] + .07)) : 1, sale = cubica(seg(p, (cortes[i + 1] ?? .68) - .05, (cortes[i + 1] ?? .68) + .03))
      el.style.opacity = entra * (1 - sale)
      el.style.transform = `translate3d(0, ${lerp(55, 0, entra) - sale * 26}%, 0) scale(${lerp(.9, 1, entra)})`
    })
    const fin = suave(seg(p, .66, .82)), x = chico.matches ? -50 : -50
    ciudad.style.transform = `scale(${1 + p * .14})`
    persona.style.transform = `translate3d(${x}%, ${fin * 12}%, 0) scale(${1 + p * .16})`
    persona.style.opacity = ciudad.style.opacity = 1 - fin
    quien.style.opacity = 1 - seg(p, .58, .68); quien.style.pointerEvents = p > .62 ? 'none' : ''
    const k = seg(p % .22, .0, .2), vivo = p > .01 && p < .66
    cometa.style.opacity = vivo ? Math.sin(k * Math.PI) : 0
    cometa.style.transform = `translate3d(${lerp(-40, 110, k)}vw, ${lerp(8, 52, k)}vh, 0) rotate(${chico.matches ? 40 : 14}deg)`
    f1.style.opacity = seg(p, .78, .86); f2.style.opacity = seg(p, .87, .95)
    f1.style.translate = `0 ${(1 - suave(seg(p, .78, .86))) * 40}px`; f2.style.translate = `0 ${(1 - suave(seg(p, .87, .95))) * 40}px`
    frase.style.visibility = p > .76 ? 'visible' : 'hidden'
  } })
}

// ---- El camino: la cámara viaja por la carretera y cada estación aparece al llegar
{
  const s = $('#camino'), svg = $('svg', s), cam = $('#camara', s), ruta = $('#ruta', s), est = $$('.est', s), nodos = $$('.nodo', s), n = est.length
  const dx = +svg.dataset.dx, dy = +svg.dataset.dy, cap = $$('.etapas .capitulo', s)
  escena(s, { fijo: 0, suavizado: 6, pinta(p) {
    const f = Math.min(n - 1, p * n * .999), i = Math.floor(f), v = Math.min(n - 1, i + cubica(seg(f - i, .58, 1))), m = chico.matches
    const bajo = m && innerHeight < 740, z = bajo ? .47 : m ? .58 : .98
    cam.setAttribute('transform', `translate(${(m ? 800 : 560) - dx * v * z} ${(bajo ? 285 : m ? 345 : 540) - dy * v * z}) scale(${z})`)
    ruta.setAttribute('stroke-dashoffset', 1 - v / (n - 1))
    est.forEach((el, j) => { const k = j ? cubica(seg(v, j - .62, j - .06)) : 1; el.style.transform = `translateY(${(1 - k) * -260}px)`; el.style.opacity = k * (1 - suave(seg(v, j + .35, j + .85))); nodos[j].classList.toggle('ya', v >= j - .02) })
    cap.forEach((el, j) => { const k = (j ? suave(seg(v, j - .28, j - .02)) : 1) * (1 - suave(seg(v, j + .02, j + .28))); el.style.opacity = k; el.style.translate = `0 ${(v < j ? 1 : -1) * (1 - k) * 34}px`; el.style.visibility = k > .01 ? 'visible' : 'hidden' })
  } })
}

/** Un SVG animado cuyo reloj es el scroll. `hasta` = segundo que corresponde al final; `marco` = encuadre en celular. */
function pelicula(id, { hasta, dura, marco, oculta = '' }) {
  const s = $('#' + id); if (!s) return
  const obj = $('object', s), pie = $('.pie', s) && capitulos($('.pie', s), { fundido: .05 })
  let anim = null, raiz = null, e
  const armar = () => {
    const d = obj.contentDocument; raiz = d?.documentElement
    if (!raiz || raiz.tagName !== 'svg' || anim) return
    anim = d.getAnimations().filter((a) => Math.abs(a.effect.getTiming().duration - dura * 1000) < 60)
    anim.forEach((a) => a.pause())
    const st = d.createElementNS('http://www.w3.org/2000/svg', 'style'); st.textContent = `@media (max-width: 860px) { ${oculta} }`; raiz.append(st)
    raiz.style.width = '100%'; raiz.style.height = '100%'; e?.repintar()
  }
  new IntersectionObserver(([x], io) => { if (x.isIntersecting) { obj.addEventListener('load', armar); obj.data = obj.dataset.src; io.disconnect() } }, { rootMargin: '900px 0px' }).observe(s)
  e = escena(s, { fijo: 1, pinta(p) {
    pie?.(p)
    if (!anim) return
    const t = Math.min(hasta, p * 1.06 * hasta) * 1000
    anim.forEach((a) => { a.currentTime = t })
    raiz.setAttribute('viewBox', chico.matches ? marco(p) : raiz.dataset.caja ?? (raiz.dataset.caja = raiz.getAttribute('viewBox')))
  } })
}
pelicula('cometax', { hasta: 10.4, dura: 15.6, marco: () => '20 100 750 800' })
pelicula('sistema', { hasta: 11.4, dura: 12, marco: (p) => `${lerp(90, 900, suave(seg(p, .05, .5)))} 130 690 730`, oculta: '.t0,.t1,.t2,.t3{display:none}' })
pelicula('jfast', { hasta: 12, dura: 17, marco: () => '815 60 785 740' })

// ---- Productos
{
  const s = $('#productos')
  const v = vitrina(s, [{ url: 'rankit.pro' }, { url: 'eventotes.com' }])
  escena(s, { fijo: .34, pinta: v.pinta })
}

// ---- Tecnologías: de cuadrícula plana a mesa 3D; cada grupo se levanta cuando se habla de él
{
  const s = $('#tecnologia'), mesa = $('.mesa', s), tab = $('.tablero', s), titulo = $('.tec-titulo', s), piezas = $$('.pieza', s).map((el) => ({ el, g: el.dataset.g.split(' ').map(Number) }))
  const cap = capitulos($('.tec-textos', s), { fundido: .05, recorrido: 30 })
  const tramos = [[.26, .46], [.49, .68], [.71, .93]]
  escena(s, { fijo: 0, pinta(p) {
    const k = cubica(seg(p, .06, .26)), m = chico.matches, base = m ? Math.min(innerWidth / 900, .5) : Math.min(innerWidth / 1500, innerHeight / 860)
    mesa.style.transform = `translate3d(${m ? 0 : -k * innerWidth * .165}px, ${m ? -k * innerHeight * .07 : k * 10}px, 0) scale(${base * lerp(1, m ? .86 : .93, k)})`
    tab.style.transform = `rotateX(${k * 56}deg) rotateZ(${lerp(0, -40, k) + (p - .26) * 16 * k}deg)`
    tab.style.setProperty('--g', `${k * 5}px`)
    titulo.style.opacity = 1 - seg(p, .06, .15); titulo.style.translate = `0 ${-seg(p, .06, .15) * 40}px`
    const luz = tramos.map(([a, b]) => suave(seg(p, a, a + .06)) * (1 - suave(seg(p, b - .03, b + .03))))
    for (const { el, g } of piezas) { const l = Math.max(...g.map((i) => luz[i])); el.style.transform = `translateZ(${l * 92}px)`; el.style.setProperty('--luz', l) }
    cap(p)
  } })
}

// ---- Lo que no es escena: aparecer, cargar tarde, copiar
if (!REDUCE && !LITE) document.documentElement.classList.add('anima')
const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('visto'); io.unobserve(e.target) } }), { rootMargin: '0px 0px -10% 0px' })
$$('.aparece').forEach((el) => io.observe(el))
const tarde = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.src = e.target.dataset.tarde; tarde.unobserve(e.target) } }), { rootMargin: '700px 0px' })
$$('img[data-tarde]').forEach((el) => tarde.observe(el))
$$('[data-copia]').forEach((b) => b.addEventListener('click', async () => {
  const antes = b.textContent
  try { await navigator.clipboard.writeText(b.dataset.copia); b.textContent = b.dataset.listo } catch { b.textContent = b.dataset.copia }
  setTimeout(() => { b.textContent = antes }, 1800)
}))

// ---- Consola: cada comando se escribe la primera vez que se ve
if (!document.documentElement.classList.contains('reducido')) {
  const ver = new IntersectionObserver((es) => es.forEach(({ isIntersecting, target: el }) => {
    if (!isIntersecting) return
    ver.unobserve(el)
    const t = el.dataset.t; let n = 0
    const tecla = () => { el.textContent = t.slice(0, ++n); if (n < t.length) setTimeout(tecla, 55 + Math.random() * 70) }
    setTimeout(tecla, 350)
  }), { threshold: .6 })
  $$('.consola').forEach((el) => { el.dataset.t = el.textContent; el.textContent = ''; ver.observe(el) })
}
