# Blackhaven: La Orden del Yunque

Juego de rol de acción en 3D para el navegador, en tres actos.

## Cómo jugar

- **En el computador:** doble clic en `index.html`. No necesita instalar nada.
- **En la web:** sube la carpeta completa a cualquier hosting. `index.html` es la página de entrada.

## Qué hay en cada carpeta

| Carpeta | Qué tiene |
|---|---|
| `index.html` | La página del juego: textos, botones y estilos de la interfaz |
| `js/` | El código del juego |
| `mus/` | La música |
| `tex/` | Las texturas de personajes, casas y objetos, en tamaño normal y para celular (`_m`) |
| `local/` | El juego en una sola pieza, para abrirlo con doble clic. Se genera a partir de `js/`, `mus/` y `tex/`, no se edita a mano |
| `fuentes/modelos-blender/` | Los programas con los que se hicieron los modelos en Blender, y el archivo de Gareth |
| `fuentes/musica/` | Los programas con los que se compuso la música y las cinco muestras de estilo |

No muevas `index.html` fuera de la carpeta: necesita las demás para funcionar.

## Archivos principales de `js/`

- `main.js`: arranque, cámara y dibujo
- `story.js`: Acto 1, misiones y diálogos
- `act2.js`, `act2b.js`: Acto 2
- `acto3.js`, `acto3b.js`: Acto 3 y epílogo
- `world.js`, `valle.js`, `valle2.js`: la ciudad y el valle
- `player.js`, `ents.js`, `rig.js`: Gareth, los demás personajes y sus movimientos
- `magia.js`, `males.js`, `sangre.js`, `fx.js`: poderes y efectos
- `modelos.js`, `modelos2.js`, `paisaje.js`: modelos exportados desde Blender
- `cuerpos.js`, `movs.js`, `kits.js`, `natura.js` y sus archivos `_datos.js`: cuerpos, movimientos, casas, objetos y naturaleza
- `menu.js`, `arbol.js`, `emblemas.js`: menú de pausa, árbol de habilidades y sus dibujos
- `final.js`: el cierre del juego, con el informe de la partida y los créditos

## Para volver a generar `local/juego.js`

Hace falta cuando cambia algo en `js/`:

```
npm install esbuild three@0.170.0
npx esbuild js/main.js --bundle --minify --format=iife --define:import.meta.url=BASE_LOCAL --charset=utf8 --outfile=local/juego.js
```

## Créditos

Los cuerpos, movimientos, casas, objetos y plantas parten de los kits de [Quaternius](https://quaternius.com), adaptados para este juego.
