// Dificultad: qué tan duro pega el mundo. Se puede cambiar en cualquier momento desde la pausa
import { G } from './core.js';
// dano: lo que te quitan · vida: la de los enemigos · ritmo: cada cuánto atacan · aviso: cuánto dura el gesto antes del golpe
// vent: margen del bloqueo y la esquiva perfectos · cura: lo que te recuperas fuera de pelea · juntos: cuántos te atacan a la vez
export const DIF = [
  { n: 'Historia', d: 'Para seguir el cuento. Te pegan menos, avisan más y se turnan.', dano: .55, vida: .85, ritmo: .75, aviso: 1.2, vent: 1.4, cura: 1.8, juntos: 1 },
  { n: 'Normal', d: 'Como se pensó el juego. Hay que bloquear y esquivar a tiempo.', dano: 1, vida: 1, ritmo: 1, aviso: 1, vent: 1, cura: 1, juntos: 2 },
  { n: 'Yunque', d: 'Atacan más seguido, de a tres, casi sin avisar. Y pegan de verdad.', dano: 1.3, vida: 1.2, ritmo: 1.4, aviso: .84, vent: .88, cura: .5, juntos: 3 }
];
G.D = DIF[1];
export const acto = () => G.S?.flags.a3 ? 3 : G.S?.act || 1;
export function ponDif(i) { const S = G.S; if (i != null && S) S.dif = i; G.D = DIF[S?.dif ?? 1] || DIF[1]; anota(); }
// la más baja que usaste en cada acto: de ahí salen los logros del Yunque
export function anota() { const S = G.S; if (!S) return; const k = 'dm' + acto(), d = S.dif ?? 1; if (S.flags[k] == null || S.flags[k] > d) S.flags[k] = d; }
