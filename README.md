# ULY

*A game by **Gente del Mar** for a game jam with the theme **shift**.*

Uly walks across a rainy city behind an open umbrella. The wind changes direction without warning and pushes the umbrella like a sail. Read the wind, steer, and reach the door before the clock runs out, while dodging manholes, pedestrians and everything the wind throws at you.

> *Shift* → **wind shift**: the whole game is about adapting to the wind as it changes.

*(Español más abajo.)*

## How to play

| Action | Keyboard + mouse | Gamepad (Xbox layout) |
|---|---|---|
| Steer (Uly walks where the umbrella points) | Mouse cursor | Left stick |
| Use the stored power-up | Shift | X |
| Pause | Esc / P | Menu (Start) |
| Back in menus | Esc / Backspace | B |

**Power-ups:** some pedestrians carry one (they glow). Bump into them to take it. You can hold one at a time, and you use it with Shift / X:

- **Time:** adds seconds to the clock.
- **Shift Wind:** 3 seconds of bullet time to aim; then a strong gust blows wherever the umbrella points.
- **Freeze:** stops pedestrians and flying objects for a while.
- **Push (sneeze):** knocks away everything around you.
- **Light:** the wind and the crowd push you less for a while.

## Opening the project

- **Engine:** Unreal Engine **5.8**. The game is made **only with Blueprints**, so no C++ compiler is needed.
- **Git LFS is required:** all Unreal assets (`.uasset`, `.umap`) and source art and audio are stored with [Git LFS](https://git-lfs.com/). Install it before cloning, or the project will open with broken files:

  ```
  git lfs install
  git clone https://github.com/JeroniMomo/ShiftingWinds.git
  ```

- Open `ShiftingWinds.uproject`. The main map is `Content/Paraguas/Maps/L_City`.

## Repository layout

| Folder | Contents |
|---|---|
| `Content/Paraguas/` | The game: Blueprints, maps, materials, UI, audio and meshes |
| `Config/` | Project settings and input |
| `ArtSource/` | Source art and audio: Blender files, hand-painted textures, UI drawings, sound effects and music, plus helper scripts |
| `GDD.md` | Game design document and development log (in Spanish) |

## Licenses

- **Code and Blueprints:** [MIT](LICENSE).
- **Art, audio and music:** © Gente del Mar, [CC BY-NC 4.0](LICENSE-ASSETS.md). You can share and adapt them with credit, but not for commercial use.
- `ArtSource/Tools/blender_mcp_addon.py` is third-party code (blender-mcp, by Siddharth Ahuja) and keeps its original license.

---

## ULY (español)

*Un juego de **Gente del Mar** para una game jam con el tema **shift**.*

Uly cruza una ciudad lluviosa detrás de un paraguas abierto. El viento cambia de dirección sin avisar y empuja el paraguas como si fuera una vela. Lee el viento, corrige el rumbo y llega a la puerta antes de que se acabe el tiempo, esquivando alcantarillas, peatones y todo lo que arrastra el viento.

**Controles:**

| Acción | Teclado + ratón | Mando (Xbox) |
|---|---|---|
| Dirigir (Uly anda hacia donde apunta el paraguas) | Cursor del ratón | Stick izquierdo |
| Usar el power-up guardado | Shift | X |
| Pausa | Esc / P | Menú (Start) |
| Atrás en los menús | Esc / Retroceso | B |

**Power-ups:** algunos peatones llevan uno (brillan). Chócate con ellos para quitárselo. Solo se lleva uno a la vez y se usa con Shift / X: **Tiempo** (más segundos), **Shift Wind** (3 s de tiempo bala para apuntar y una ráfaga hacia donde apunta el paraguas), **Quietos** (para peatones y objetos un rato), **Empuje** (un estornudo que aparta todo alrededor) y **Ligero** (el viento y la gente te empujan menos un rato).

**Abrir el proyecto:** Unreal Engine 5.8, solo Blueprints. Hace falta **Git LFS** antes de clonar (ver arriba). Mapa principal: `Content/Paraguas/Maps/L_City`.

**Licencias:** código y Blueprints con [MIT](LICENSE); arte, sonido y música © Gente del Mar con [CC BY-NC 4.0](LICENSE-ASSETS.md).
