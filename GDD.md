# GDD — Shifting Winds (título provisional)

> **Para agentes:** este documento es la fuente de verdad del proyecto. Al empezar una sesión, lee primero **§0 Estado actual** y **§9 Registro de sesiones**. Al terminar, actualízalos (y el **Índice** si añades o renombras secciones o hitos). No tomes decisiones de diseño nuevas sin preguntar al usuario: propónlas y regístralas en **§8 Decisiones** solo cuando estén confirmadas.

---

## Índice

**Accesos rápidos:** [Estado actual](#0-estado-actual) · [Parámetros de ajuste](#44-parámetros-de-ajuste-un-solo-sitio) · [Hitos](#7-hitos) · [Decisiones](#8-decisiones-confirmadas) · [Registro de sesiones](#9-registro-de-sesiones) · [Herramienta de diseño de nivel](#13-herramienta-de-diseño-de-nivel-d64-h21)

- [0. Estado actual](#0-estado-actual)
- [1. Resumen](#1-resumen)
- [2. Pilares](#2-pilares)
- [3. Controles](#3-controles)
- [4. Mecánica principal](#4-mecánica-principal)
  - [4.1 Movimiento constante](#41-movimiento-constante)
  - [4.2 Viento global](#42-viento-global)
  - [4.3 Paraguas como vela](#43-paraguas-como-vela-modelo-de-fuerza)
  - [4.4 Parámetros de ajuste](#44-parámetros-de-ajuste-un-solo-sitio)
- [5. Cámara y mundo](#5-cámara-y-mundo)
- [6. Legibilidad del viento (crítico, porque no hay aviso)](#6-legibilidad-del-viento-crítico-porque-no-hay-aviso)
- [7. Hitos](#7-hitos)
  - [H0 — Setup del proyecto](#h0--setup-del-proyecto)
  - [H1 — Movimiento constante y apuntado](#h1--movimiento-constante-y-apuntado)
  - [H2 — Sistema de viento](#h2--sistema-de-viento)
  - [H3 — Paraguas como vela](#h3--paraguas-como-vela)
  - [H4 — Legibilidad del viento](#h4--legibilidad-del-viento)
  - [H5 — Playtest y ajuste](#h5--playtest-y-ajuste-punto-de-decisión)
  - [H6 — Meta, temporizador y reinicio](#h6--meta-temporizador-y-reinicio)
  - [H7 — Ciudad: blockout del mapa grande](#h7--ciudad-blockout-del-mapa-grande)
  - [H8 — Alcantarillas](#h8--alcantarillas)
  - [H9 — Peatones empujados por el viento](#h9--peatones-empujados-por-el-viento)
  - [H10 — Objetos voladores](#h10--objetos-voladores)
  - [H11 — Ajuste y pulido del recorrido](#h11--ajuste-y-pulido-del-recorrido)
  - [H12 — Power-ups](#h12--power-ups-añadido-a-petición-del-usuario-h11-queda-con-el-segundo-playtest-pendiente)
  - [H13 — Mobiliario arrancable y nuevos objetos voladores](#h13--mobiliario-arrancable-y-nuevos-objetos-voladores)
  - [H18 — Lluvia como indicador del viento](#h18--lluvia-como-indicador-del-viento-prueba-se-puede-hacer-antes-que-h14)
  - [H14 — Arte: prueba del pipeline de punta a punta](#h14--arte-prueba-del-pipeline-de-punta-a-punta-pendiente-de-empezar)
  - [H15 — Protagonista final](#h15--protagonista-final-propuesto)
  - [H16 — Ciudad: suelo, edificios, árboles y mobiliario](#h16--ciudad-suelo-edificios-árboles-y-mobiliario-propuesto)
  - [H17 — Peatones](#h17--peatones-propuesto)
  - [H19 — Meta en una puerta y tiempo bala](#h19--meta-en-una-puerta-y-tiempo-bala-propuesto)
  - [H20 — Escalada de caos con el tiempo](#h20--escalada-de-caos-con-el-tiempo-propuesto-cuando-el-arte-esté-implementado-o-en-proceso)
  - [H21 — Power-ups nuevos, meta en puerta y herramienta de diseño de nivel](#h21--power-ups-nuevos-meta-en-puerta-y-herramienta-de-diseño-de-nivel-pedido-por-el-usuario-el-2026-11-20)
  - [H22 — Animaciones propias del prota con paraguas y maletín](#h22--animaciones-propias-del-prota-con-paraguas-y-maletín-propuesto-pedido-por-el-usuario-el-2026-11-22-si-da-tiempo)
  - [H23 — Menús y flujo de partida](#h23--menús-y-flujo-de-partida-propuesto-pedido-por-el-usuario-el-2026-11-22-prioridad-alta)
  - [H24 — Sonido](#h24--sonido-propuesto-2026-11-22-lo-hace-el-compañero)
  - [H25 — Rediseño de la dirección artística](#h25--rediseño-de-la-dirección-artística-propuesto-pedido-por-el-usuario-el-2026-11-24)
  - [H26 — Postproceso y gradación de color](#h26--postproceso-y-gradación-de-color-propuesto-pedido-por-el-usuario-el-2026-11-29)
  - [H27 — Claridad: meta, power-ups y tutorial](#h27--claridad-meta-power-ups-y-tutorial-pedido-por-el-usuario-el-2026-12-03-tras-el-playtest-de-otra-gente)
  - [H28 — Mundo infinito con carga por manzanas](#h28--mundo-infinito-con-carga-por-manzanas-propuesto-el-2026-12-03-sin-confirmar)
  - [H29 — Más caos: coches y torbellino](#h29--más-caos-coches-y-torbellino-pedido-por-el-usuario-el-2026-12-03-después-de-h28)
  - [H30 — Choque de manos con el portador](#h30--choque-de-manos-con-el-portador-pedido-por-el-usuario-el-2026-12-03-para-más-adelante)
- [8. Decisiones confirmadas](#8-decisiones-confirmadas)
- [9. Registro de sesiones](#9-registro-de-sesiones)
- [10. Convenciones técnicas](#10-convenciones-técnicas)
- [11. Preguntas abiertas y backlog (sin decidir)](#11-preguntas-abiertas-y-backlog-sin-decidir)
- [12. Arte (D43–D46; propuesta pendiente de confirmar salvo lo marcado como decisión)](#12-arte-d43d46-propuesta-pendiente-de-confirmar-salvo-lo-marcado-como-decisión)
  - [12.1 Qué se ve desde la cámara](#121-qué-se-ve-desde-la-cámara)
  - [12.2 Unidades y medidas](#122-unidades-y-medidas)
  - [12.3 Pipeline Blender → Unreal](#123-pipeline-blender--unreal)
  - [12.4 Materiales y texturas](#124-materiales-y-texturas)
  - [12.5 Personajes: malla, esqueleto y animaciones](#125-personajes-malla-esqueleto-y-animaciones-d44-d54d57)
  - [12.6 Animación procedural](#126-animación-procedural-animbp)
  - [12.7 Peatones](#127-peatones-d45-d54-d60)
  - [12.8 Ciudad y lista de assets](#128-ciudad-y-lista-de-assets)
  - [12.9 Preguntas abiertas de arte](#129-preguntas-abiertas-de-arte)
  - [12.10 Calendario propuesto](#1210-calendario-propuesto--2-semanas-d46)
  - [12.11 Dirección artística](#1211-dirección-artística-d50-sugerencias-técnicas-la-decisión-es-del-usuario)
- [13. Herramienta de diseño de nivel (D64, H21)](#13-herramienta-de-diseño-de-nivel-d64-h21)

---

## 0. Estado actual

| Campo | Valor |
|---|---|
| Hito activo | **H27 — Claridad: meta, power-ups y tutorial (2026-12-03):** las cinco tareas del agente hechas y vistas en PIE, ya con los dibujos del usuario para la bandera de la meta, la cruz de «vacío», las teclas y los metros a mano; faltan el 0 a mano, los pictogramas de los power-ups y el playtest. La jam está entregada (ULY publicado, build Shipping del 2026-12-01 en `D:\Builds\ULY\ULY`). Después, H28 (mundo infinito, propuesto), H29 (coches y torbellino) y H30 (choque de manos) |
| Proyecto | `ShiftingWinds.uproject` en `C:\Jerónimo\02_Videojuegos\Unreal\ShiftingWinds` |
| Siguiente tarea | **H27:** el usuario prueba en PIE lo hecho el 2026-12-03 (§9): pulsar de verdad clic, clic derecho, espacio y los botones del mando, que el agente no puede simular; tutorial; cruz de «vacío»; cajita y tarjeta de la meta. El usuario dibuja el **0** a mano (el de ahora es un óvalo provisional) y los pictogramas de los power-ups; después, playtest con otra gente. La pantalla de título ya arranca también con clic y espacio. **Resto pendiente post-jam:** (1) **Playtests:** H19, H20 (rampas), H23 con **mando** (sin probar), H24 (oír cada sonido en su momento), H25 (ciudad con el kit y rendimiento, voladores grandes, reloj y cursor de D112) y H26 final. (2) **Sonido H24 (compañero):** definitivos de aleteo, choque del prota, alcantarilla, arrancar mobiliario, UI de partida y los propuestos; notifies `AN_Footstep` en `A_Walk`, `A_Run` y `A_WalkSide` (el 2026-12-03 había cambios sin commit en esas animaciones: comprobar si ya están). (3) **Arte y animación:** H15 (`A_FallManhole`, `A_Victory`, Shift Wind, quitar `BodyMesh`/`UmbrellaMesh`, revisar la caída), H22 (ciclos propios del prota), H25 (remodelar prota y peatones D81, `A_CatchWind` D82, Workers completos, mover `LookTest/` a `Materials/`, optimización), H16/H17 (suelo por zonas, árboles con balanceo, variación de peatones), H23 arte de UI pintado. (4) **Opcionales:** capa estética de H20, postproceso que reacciona al juego (H26), `C_UmbrellaCatch` (H3), mapa más grande por manzanas (D109). **Al hacer una build nueva:** renombrar a mano el lanzador a `ULY.exe` y la carpeta a `ULY` (§9, 2026-12-01). El detalle de cada punto está en las casillas de §7 |
| Bloqueos | Ninguno. El compañero puede clonar el repositorio (`origin` en GitHub) para usar el panel en su ordenador; los `.uasset` van por Git LFS |
| Última actualización | 2026-12-04 (build Shipping con H27 en `C:\Builds\ULY\ULY`) |

---

## 1. Resumen

- **Jam / tema:** game jam con tema *shift*, interpretado como *wind shift* (cambio de viento).
- **Motor:** Unreal Engine 5.8, solo **Blueprints**.
- **Género:** acción/habilidad top-down en 3D.
- **Premisa:** un personaje con un paraguas abierto avanza sin parar hacia donde apunta. Un viento global cambia de dirección sin avisar y empuja el paraguas como si fuera una vela. El jugador tiene que leer el viento y corregir el rumbo para avanzar.
- **Objetivo:** cruzar una gran ciudad moderna hasta la meta antes de que se acabe el tiempo, esquivando edificios, alcantarillas, peatones y objetos que arrastra el viento (D11–D14).
- **Alcance actual:** la mecánica básica está hecha y probada (H0–H5). Siguiente: meta y temporizador, y después la ciudad y sus obstáculos (H6–H11).

## 2. Pilares

1. **Una sola decisión, bien sentida:** el jugador solo elige hacia dónde apuntar. Toda la profundidad sale de cómo interactúa eso con el viento.
2. **El viento se lee:** aunque los cambios no se avisan, el estado actual del viento tiene que entenderse de un vistazo (VFX, SFX y animación).
3. **Adaptarse, no memorizar:** los cambios son aleatorios, así que la habilidad está en reaccionar.

## 3. Controles

| Acción | Teclado + ratón | Mando |
|---|---|---|
| Apuntar / dirección | Posición del cursor proyectada sobre el suelo | Stick izquierdo |
| Usar el power-up guardado (D117, D118) | Pulsar Shift (izquierdo o derecho) | Pulsar X (Xbox; botón izquierdo de la cara) |
| Cerrar el paraguas | Es Shift Wind: al usarlo, el prota cierra el paraguas y apunta durante los 3 s de tiempo bala; con la ráfaga lo abre (D65, D117) | Igual |

- Si el stick está en reposo (dentro de la zona muerta), se **mantiene la última dirección**.
- El personaje **gira hacia la dirección objetivo con una velocidad de giro limitada** (`TurnRate`), así que no hay giros instantáneos.
- Se usa **Enhanced Input** (IA_Aim con dos fuentes; el cambio entre ratón y mando es automático según el último dispositivo usado).

## 4. Mecánica principal

### 4.1 Movimiento constante
- El personaje **siempre avanza** en su dirección de encaramiento (`Facing`) a `BaseSpeed`.
- El paraguas está siempre abierto y apunta en la misma dirección que `Facing`.
- El movimiento ocurre en el plano XY, sin salto ni gravedad relevante.

### 4.2 Viento global
- Hay **un único vector de viento para todo el mapa**: `WindDir` (unitario, XY) × `WindStrength`.
- **Cambios aleatorios sin aviso previo:**
  - El siguiente cambio llega tras un intervalo aleatorio en `[ChangeIntervalMin, ChangeIntervalMax]`.
  - La nueva dirección es aleatoria, pero se aleja al menos `MinAngleChange` grados de la actual, para que el cambio se note siempre.
  - La transición dura `TransitionTime` (corta, ~0.3 s): es brusca pero no instantánea en un frame.
  - `WindStrength` puede variar opcionalmente en `[StrengthMin, StrengthMax]`.
- Se emite el evento `OnWindChanged(NewDir, NewStrength)` para enganchar VFX, SFX, cámara, etc.

### 4.3 Paraguas como vela (modelo de fuerza)
El paraguas recoge viento según su ángulo respecto al viento:

- **Viento por la espalda** (el paraguas apunta en el mismo sentido que el viento): empuje a favor, **aceleras**.
- **Viento de cara:** empuje en contra, **frenas, y si el viento es fuerte retrocedes**.
- **Viento lateral:** el paraguas queda de canto y recoge menos viento, pero **te desvía**.

**Fórmula inicial** (todos los valores son ajustables):

```
d        = Dot(Facing, WindDir)                 // -1 de cara, 0 lateral, +1 por la espalda
Catch    = Lerp(SideCatch, 1.0, Abs(d))         // cuánto viento recoge el paraguas (curva opcional)
WindVel  = WindDir * WindStrength * Catch
Target   = Facing * BaseSpeed + WindVel
Velocity = VInterpTo(Velocity, Target, DeltaTime, Responsiveness)   // inercia
```

- `SideCatch` (p. ej. 0.4) controla cuánto desvía el viento lateral.
- Se puede sustituir `Catch` por un **Curve Float** (`C_UmbrellaCatch`, entrada = ángulo de 0 a 180°) para afinar sin tocar nodos.
- **Implementación recomendada:** asignar la `Velocity` del CharacterMovementComponent en cada Tick con el resultado de arriba, en lugar de `AddForce`, porque así no hay problemas con la fricción del suelo y el ajuste es más predecible. Si da problemas con colisiones, la alternativa es `AddMovementInput(Facing)` + velocidad del viento sumada aparte. La elección final se registra en §8.

### 4.4 Parámetros de ajuste (un solo sitio)
Todos los parámetros viven en un struct o Data Asset (`DA_GameTuning`) para poder ajustarlos en playtest sin buscar por los Blueprints. La columna *Valor actual* refleja el asset (sincronizada al empezar H11, 2026-11-17); los marcados con * los cambió el usuario en playtest.

| Parámetro | Valor actual | Notas |
|---|---|---|
| BaseSpeed | 400 uu/s | Velocidad propia del personaje |
| TurnRate | 270 °/s | Velocidad de giro hacia la dirección apuntada |
| Responsiveness | 4 | Interpolación de la velocidad (inercia) |
| WindStrength | 300 | Fuerza inicial al empezar la partida |
| StrengthMin / Max (ráfaga normal) | 220 / 380 | `StrengthMin`: mínimo de las ráfagas normales. Desde H20 el máximo lo da `RampStrengthMax`; `StrengthMax` solo queda como referencia del temblor del paraguas (H4) |
| *(GustWeakChance / GustStrongChance, sustituidos)* | — | Desde H20: `RampGustWeakChance` / `RampGustStrongChance` (categoría *Caos*, abajo) |
| GustWeakMin / Max | 100 / 180 | Rango de las ráfagas flojas (H11) |
| GustStrongMin | 480 | Umbral de arranque de mobiliario (D36). Desde H20, el rango de las ráfagas fuertes lo dan `RampGustStrongMin` / `RampGustStrongMax` |
| SideCatch | 0,6* | Viento recogido de canto (inicial: 0,4) |
| *(ChangeIntervalMin / Max, sustituidos)* | — | Desde H20: `RampChangeIntervalMin` / `Max` con suelo `ChangeIntervalFloor` |
| MinAngleChange | 60° | |
| TransitionTime | 0,3 s | |
| bVaryStrength | true* | Si está activo, cada cambio elige fuerza en `[StrengthMin, StrengthMax]` (H2) |
| UmbrellaTiltMax | 25° | Inclinación máxima del paraguas hacia el lado del viento (H4) |
| UmbrellaShakeAmp / Freq | 6° / 12 Hz | Temblor del paraguas, escalado por `Catch` × fuerza relativa (H4) |
| TimeLimit | 210 s | Tiempo para llegar a la meta (H11; antes 90, 220 y 300 s). **Provisional (D109):** punto de partida para que se llegue justo jugando bien; se ajusta en el playtest |
| GoalDistanceMin / Max | 70 000 / 80 000 uu | Distancia **en línea recta, sin pasar por los bordes**, de la salida a la meta aleatoria (H11, D22, D109; antes 50 000 / 56 000 y, por error, 500 000) |
| *(ManholeFallRadius, eliminado)* | — | Desde H11 la caída usa el radio visible del disco (`ManholeRadius` = 104 en `BP_CityGenerator`, D69; antes 130), para jugador y peatones (D25) |
| FallDuration / FallRestartDelay | 0,7 s / 1,5 s | Animación de caída y espera hasta el reinicio automático (H8) |
| PushDecay | 3 | Amortiguación del empuje externo `PushVel` del jugador (H9) |
| PedestrianCount | 120 | Peatones que existen a la vez, siempre alrededor del jugador (H11, D23; antes 1000 repartidos por todo el mapa) |
| PedRecycleRadius | 7000 uu | Un peatón a más de esta distancia del jugador se recoloca en una calle entre `PedActiveRadius` y este radio (H11; 2026-11-20, antes 6000) |
| PedWalkSpeed / PedWindFactor | 400* uu/s / 1* | Paseo propio y fracción de la velocidad del viento que arrastra a los peatones (H9; inicial: 120 / 0,6) |
| PedTurnMin / Max | 2 s / 5 s | Cada cuánto cambia de dirección un peatón (H9) |
| PedPushSpeed / PedPushCooldown | 600* uu/s / 0,6 s | Empujón al jugador al chocar y espera entre empujones del mismo peatón (H9; inicial: 450) |
| PedManholeInterval | 0,1 s | Cada cuánto mira un peatón activo si ha pisado una alcantarilla (antes en cada fotograma; rendimiento, H13) |
| PedActiveRadius / PedLODInterval | 4500 uu / 0,25 s | LOD de peatones: solo se simulan (y se ven) los que están en este radio; se revisa cada intervalo (H9; 2026-11-20, antes 3500, porque aparecían de golpe en las esquinas) |
| *(DebrisMaxCount, sustituido)* | — | Desde H20: `RampDebrisMaxCount` con tope `DebrisMaxCountCap`. Los arrancados (H13) se crean aunque se supere, pero cuentan como activos: mientras haya muchos, no aparecen voladores nuevos |
| DebrisInterval | 0,5 s* | Desde H20 solo es la espera hasta el primer intento; después manda `RampDebrisInterval` (H10; inicial: 1,2) |
| DebrisSpawnDistance / DebrisSpread | 3500 / 1500 uu | Aparecen a esta distancia del jugador, en el lado del que sopla el viento, con este desvío lateral (H10; 2026-11-20, antes 2000: aparecían dentro del encuadre) |
| DebrisHeight | 90 uu | Altura de vuelo (la del jugador, fija por el bloqueo al plano XY) (H10) |
| DebrisDespawnDistance / DebrisLifetime | 6000 uu / 40 s | Desaparecen al alejarse esta distancia del jugador o al pasar este tiempo (H10) |
| DebrisWeightLight / Medium / Heavy | 2 / 4 / 6* | Peso de cada tipo; escala el empuje y la masa (H10; inicial: 1 / 2 / 3) |
| DebrisSpeedLight / Medium / Heavy | 1,7 / 1,3 / 1,0* | Velocidad objetivo respecto a la del viento según el tipo (H10; inicial: 1,4 / 1,0 / 0,7). Desde H13, «Heavy» es la tapa de alcantarilla |
| DebrisWindResponse | 1,5 | Lo rápido que el viento lleva a los objetos a su velocidad objetivo (H10) |
| DebrisMaxSpeed | 1200 uu/s* | Velocidad máxima de un objeto (H10; inicial: 900) |
| DebrisMassPerWeight | 10 kg | Masa física por unidad de peso, para los choques entre objetos (H10) |
| DebrisBounce | 0,7 | Restitución del rebote (0 = sin rebote, 1 = rebote perfecto) (H10) |
| DebrisPushPerWeight | 350 uu/s* | Empujón al jugador o a un peatón por unidad de peso (H10; inicial: 250) |
| DebrisHitMinSpeed / DebrisHitCooldown | 100 uu/s / 0,3 s | Velocidad mínima de choque para empujar y espera entre empujones del mismo objeto (H10) |
| *(DebrisHugeChance, sustituido)* | — | Desde H20: `RampDebrisHugeChance`, probabilidad de que un objeto nuevo sea un árbol volador (H11, D26, D39) |
| DebrisHugeRadius | 150 uu | Radio de la esfera física y de la copa del árbol volador (3 m de diámetro, D38); vuela con el centro a radio + 10 (H13; antes 200, el contenedor) |
| DebrisWeightHuge / DebrisSpeedHuge | 10 / 1,0* | Peso (empuje 350 × 10) y velocidad relativa al viento del árbol (H11; inicial: 0,6) |
| DebrisPushHugeMult | 0,6 | Multiplica el empujón del árbol volador: 350 × 10 × 0,6 = 2100 en vez de 3500 (H13, a petición del usuario) |
| DebrisBounceHuge | 1,0 | Restitución del árbol contra los edificios; contra lo demás usa `DebrisBounce` (H13, D40) |
| CoverRollChance | 0,5 | Probabilidad de que una tapa de alcantarilla ruede de canto; si no, gira plana como un disco (H13, D41) |
| UprootRadius | 3500 uu | Solo se arranca el mobiliario a menos de esta distancia del jugador (H13, D36) |
| UprootChanceBin / Mailbox / Sign / Tree | 0,4 / 0,25 / 0,2 / 0,1 | Probabilidad de arranque de cada objeto fijo cercano en una ráfaga fuerte (≥ `GustStrongMin`) o de Shift Wind (H13, D36) |
| DebrisWeightBin / Mailbox / Sign | 4 / 5 / 6 | Peso al volar de lo arrancado; el árbol usa `DebrisWeightHuge` (H13, D39) |
| DebrisSpeedBin / Mailbox / Sign | 1,3 / 1,15 / 1,0 | Velocidad relativa al viento de lo arrancado (H13; elegidas por peso, entre las de 4 y 6) |
| CullDistanceProps / Trees / Buildings | 6500 / 7500 / 8500 uu | Distancia a la cámara a partir de la cual no se dibujan las instancias de mobiliario (papeleras, buzones, alcantarillas, señales, tocones y bases), árboles y edificios. Se aplica en BeginPlay (H13, rendimiento). Con la cámara a 11,2 m (D74; antes 14) y −60° se ve menos que los ~30 m de antes |
| *(PickupChance, sustituido)* | — | Desde H20: `RampPickupChance`, probabilidad de que un peatón (al aparecer o recolocarse) lleve power-up; a mitad, 1 de cada 8 (D63, D68) |
| PickupWeightTime / Shift / Freeze / Push / Light | 1 / 1 / 1 / 1 / 1 | Peso de cada tipo al sortear el power-up de un portador; con todos a 1, 20 % cada uno (H21, D63). Sustituye a `PickupTimeShare` |
| FreezeDuration | 3 s | «Quietos»: peatones y objetos voladores parados; el viento y el jugador siguen (H21, D62) |
| LightDuration / LightWindMult / LightPushMult | 5 s / 2 / 2 | «Ligero»: el viento mueve al jugador el doble y los empujones de peatones y objetos le afectan el doble (H21, D62) |
| PushPowerRadius / PushPowerSpeed | 1000 uu / 2000 uu/s | «Empuje»: aparta peatones y objetos voladores en 10 m con esta velocidad (H21, D62; por probar) |
| GoalWalkInTime | 1,2 s | Tiempo que tarda el prota en llegar andando a la puerta al ganar (H21, D57) |
| PickupTouchRadius | 100 uu | Distancia en planta para coger el power-up de un peatón (H12) |
| TimeBonus / PopupDuration | 15 s / 1,5 s | Tiempo que suma el power-up y duración del número flotante (H12) |
| ShiftSlowMo / ShiftMaxHold | 0,2 / 3 s | Velocidad del mundo en tiempo bala y tiempo máximo de pulsación (real) (H12). La fuerza de la ráfaga final (antes `ShiftGustStrength` 600) es `RampShiftGustStrength` desde H20 (D68) |
| ShiftPlayerSpeedScale | 0,5 | Velocidad del prota mientras mantienes Shift Wind (1 = sin ralentizar). Escala la velocidad objetivo (paso, viento y empujones); el giro va a velocidad normal (D59) |
| ShiftFOVScale / ShiftZoomSpeed | 0,85 / 6 | Zoom de cámara durante Shift Wind: FOV × este factor (90 → 76,5) y rapidez de la transición, en tiempo real |
| LookAheadSide / LookAheadDown / LookAheadSpeed | 330 / 300 / 2 | Cámara adelantada (D92, categoría *Camara*): desplazamiento de `CameraBoom.TargetOffset` hacia los lados y hacia abajo según `TargetDir`, y rapidez con que llega (VInterpTo). Calculados para brazo 1000, pitch −50 y FOV 90, para dejar al prota a 1/3 del borde |
| bRainShowsWind | true | Lluvia que enseña el viento (H18, D53); si es false, vuelven las rayas de viento de H4 |
| RainFallSpeed | 2000* uu/s | Velocidad de caída en el modo vertical (H18). La densidad (antes `RainSpawnRate` 5000) es `RampRainSpawnRate` desde H20 |
| RainWindFactor / RainUpwindShift | 5* / 1 | Cuánto inclina el viento las gotas (×2,5 la velocidad del viento, para que hasta las ráfagas flojas se lean) y cuánto se desplaza la caja de aparición contra el viento (H18) |
| bRainHorizontal / RainHorizontalFall / RainHorizontalLife | true / 300 uu/s / 1,2 s | Modo C: lluvia casi horizontal arrastrada por el viento (desactivado = lluvia vertical) |
| *(RainHorizontalSpeed / RainSplashRate, sustituidos)* | — | Desde H20: `RampRainSpeed` (velocidad de las gotas en el modo C; no depende de la fuerza del viento) y `RampRainSplashRate` (salpicaduras por segundo) |

**Caos (H20, D61, D68).** Cada rampa es un vector: **X = Inicio, Y = Mitad, Z = Final**. Se interpola de X a Y entre el 0 % y el 50 % de `TimeLimit` jugado, y de Y a Z entre el 50 % y el 100 %; después se queda en Z. *Mitad* son los valores de antes de H20.

| Parámetro | Inicio → Mitad → Final | Notas |
|---|---|---|
| ChaosOverride | −1 | Depuración: −1 = desactivado; de 0 a 1 fija la intensidad. **Dejarlo en −1** |
| RampGustWeakChance | 0,25 → 0,15 → 0,10 | Probabilidad de ráfaga floja |
| RampGustStrongChance | 0,05 → 0,15 → 0,30 | Probabilidad de ráfaga fuerte; con ellas suben solos los arranques |
| RampStrengthMax | 340 → 380 → 420 | Máximo de la ráfaga normal (el mínimo es `StrengthMin`) |
| RampGustStrongMin / Max | 480 / 560 → 480 / 600 → 500 / 720 | Rango de la ráfaga fuerte |
| RampChangeIntervalMin / Max | 4 / 11 → 3 / 8 → 1,5 / 4,5 s | Espera entre cambios de viento |
| ChangeIntervalFloor | 1,5 s | Espera mínima entre cambios, pase lo que pase |
| RampDebrisInterval | 1,0 → 0,5 → 0,3 s | Cada cuánto se intenta crear un volador |
| RampDebrisMaxCount / DebrisMaxCountCap | 40 → 80 → 120 / 120 | Voladores activos a la vez y tope absoluto (rendimiento) |
| RampDebrisHugeChance | 0,05 → 0,10 → 0,15 | Árboles voladores |
| RampUprootMult | 0,7 → 1 → 1,3 | Multiplica las `UprootChance*` |
| RampPickupChance | 0,10 → 0,125 → 0,16 | Portadores de power-up (D68) |
| RampShiftGustStrength | 600 → 600 → 720 | Ráfaga de Shift Wind: al final iguala la fuerte más alta (D68) |
| RampRainSpawnRate | 3500 → 5000 → 8000 gotas/s | Lluvia más densa (D68) |
| RampRainSpeed | 1200 → 1500 → 2200 uu/s | Lluvia más rápida en el modo C (D68) |
| RampRainSplashRate | 560 → 800 → 1280 por s | Salpicaduras, proporcionales a la densidad |

**Audio y Música (H24, 2026-11-29).** Categorías *Audio* y *Musica* de `DA_GameTuning`; qué hace cada uno de música, en `ArtSource/Audio/LISTA_SONIDOS.md`.

| Parámetro | Valor | Notas |
|---|---|---|
| SfxHearNear / SfxHearFar / SfxFalloffPower | 500 / 3500 uu / 2 | Los sonidos con posición (choques, gritillos, arrancar) bajan de volumen entre estas distancias al prota, con la caída elevada a `SfxFalloffPower` (2026-11-30; antes 2500 / 6000 en línea recta) |
| SfxVolumeVar / SfxPitchVar | 0,15 / 0,08 | Variación al azar de volumen (hacia abajo) y tono (±) de los que se repiten |
| DebrisSfxMinSpeed / DebrisSfxCooldown | 150 uu/s / 0,25 s | Velocidad mínima del volador para sonar y espera entre sonidos del mismo objeto |
| *(PedScreamChance, borrado)* | — | Era la probabilidad del gritillo de prueba, quitado el 2026-11-30 |
| FlapVolume / RainVolume | 0,5 / 0,45 | Aleteo del paraguas (× fuerza del viento) y lluvia |
| TimerTickSeconds | 10 s | Tic de reloj en los últimos segundos |
| WindTrackFade | 0,75 s | Fundido cruzado al cambiar de pista de viento de fondo (D115) |
| ShiftShakeScale | 1 | Categoría *Camara*: fuerza del temblor direccional al soltar Shift Wind (D116). La forma (30 uu, 8 Hz, 0,6 s) está en `BP_CameraShake_ShiftGust`; el tono (×0,6) y el filtro (1200 Hz) de los efectos en tiempo bala, en `Audio/SCM_SlowMo` |
| MusicBPM / MusicBeatsPerBar | 115 / 4 | Reloj musical Quartz (D114) |
| MusicBlockBars | 8, 16, 16, 16, 16, 16, 16, 16 | Compases de cada bloque, en orden (D114) |
| MusicVolume | 0,8 | Volumen general de la música |
| *(MusicChangeEveryBars, MusicFadeTime, MusicLayersMin, MusicFullChaos, MusicCurvePower, MusicSwapChance, MusicDropChance, MusicStepMax, MusicEarlyPush, MusicEndLayers, borrados)* | — | Eran de la música por capas (D113), sustituida por bloques (D114) |

## 5. Cámara y mundo
- Cámara top-down con ángulo fijo (~-60° de pitch) en SpringArm de 1120 uu (D74), **sin rotación**, para que el jugador tenga referencias de dirección estables. Seguimiento suave (`CameraLag`). **Se adelanta al ir hacia abajo o hacia los lados** (D92) para que se vean dos tercios de pantalla por delante del prota.
- **Mapa de prueba:** plano grande y abierto en todas direcciones, con una cuadrícula o props repetidos para percibir la velocidad y la deriva. Los límites se resuelven más adelante; de momento, paredes invisibles lejanas.

## 6. Legibilidad del viento (crítico, porque no hay aviso)
Al no haber aviso, el jugador tiene que poder ver el viento **en todo momento** y notar el cambio **en el instante**. *(Desde D107 hay un aviso corto de ~1 s en los cambios aleatorios: las rayas de D104 salen antes y el viento cambia cuando pasan por Ito.)*
- **VFX:** partículas o rayas de viento Niagara alrededor de la cámara que se orientan con `WindDir`. Hojas o papeles arrastrados.
- **Personaje:** el paraguas se inclina o tiembla según `Catch` y el lado del viento. Ropa o bufanda ondeando.
- **SFX:** ráfaga (*whoosh*) en `OnWindChanged` y loop de viento cuyo volumen sigue a `WindStrength`.
- **Debug (desde H2):** flecha en el HUD y `DrawDebugArrow` con el viento y la velocidad final. Se decidirá en playtest si alguna versión de la flecha se queda en el juego final.

## 7. Hitos

> Marca `[x]` al completar. Cada hito acaba con una prueba jugable. No avances de hito con el anterior roto.

### H0 — Setup del proyecto
- [x] Proyecto UE 5.8 Blueprint creado (`ShiftingWinds`). Si viene de la plantilla Top Down, hay que quitar el click-to-move.
- [x] Estructura de carpetas (§10) y convenciones de nombres
- [x] Control de versiones (git + LFS local, sin remoto)
- [x] Mapa `L_TestWind`: suelo grande con cuadrícula, iluminación básica
- [x] GameMode `BP_GM_Paraguas` con pawn y controller propios
- **Hecho cuando:** se abre el mapa, se pulsa Play y aparece el pawn con la cámara top-down.

### H1 — Movimiento constante y apuntado
- [x] `BP_PlayerCharacter`: malla placeholder (cápsula) + paraguas placeholder (cono) en la dirección de `Facing`
- [x] Enhanced Input: `IMC_Default`, `IA_Aim` (ratón y stick)
- [x] Apuntado con ratón: proyección del cursor al plano del suelo
- [x] Apuntado con mando: stick con zona muerta; mantiene la última dirección
- [x] Giro limitado por `TurnRate`; avance constante a `BaseSpeed`
- [x] Cámara SpringArm fija con lag
- [x] `DA_GameTuning` creado con los parámetros de §4.4
- **Hecho cuando:** con ratón y con mando, el personaje avanza sin parar y gira con suavidad hacia donde apuntas.

### H2 — Sistema de viento
- [x] `BP_WindManager` (actor único en el nivel, o componente en GameState): dirección, fuerza, temporizador aleatorio, transición
- [x] Cambio aleatorio con `MinAngleChange` y `TransitionTime`
- [x] Evento `OnWindChanged`
- [x] Debug: flecha de viento en HUD y en el mundo; tecla de debug para forzar un cambio
- **Hecho cuando:** el viento cambia solo a intervalos aleatorios y se ve en el debug (todavía no afecta al personaje).

### H3 — Paraguas como vela
- [x] Aplicar el modelo de §4.3 al movimiento del personaje
- [ ] (Opcional) `C_UmbrellaCatch` como curva
- [x] Debug: flechas de `Facing`, `WindVel` y velocidad final
- [x] Decidir y registrar en §8 el método de aplicación (asignar Velocity o alternativa) → D10
- **Hecho cuando:** con el viento a favor se nota la aceleración, de cara se frena o se retrocede, y de lado hay desvío.

### H4 — Legibilidad del viento
- [x] Niagara de rayas de viento ligado a la cámara y orientado con el viento *(va pegado al personaje, que es lo que sigue la cámara)*
- [x] Reacción del paraguas (inclinación o temblor según `Catch`)
- [x] SFX: loop de viento y ráfaga en el cambio *(placeholders generados por código)*
- [x] Pequeño feedback de cámara en el cambio (shake leve), opcional
- **Hecho cuando:** sin el debug, un jugador nuevo sabe hacia dónde sopla el viento y nota cada cambio.

### H5 — Playtest y ajuste (punto de decisión)
- [x] Sesiones de juego con el usuario; ajustar `DA_GameTuning` *(sin cambios: los valores iniciales funcionan)*
- [x] Anotar en §9 qué se siente bien o mal
- [x] **Decisión con el usuario:** ¿la mecánica divierte? → **Sí.** Objetivo y estructura definidos en D11–D14; hitos H6+ abajo.

> **H6+ — propuesta del agente, aceptada por el usuario.** Cada hito acaba con una prueba jugable.

### H6 — Meta, temporizador y reinicio
- [x] `BP_Goal`: zona de meta visible; al entrar, victoria
- [x] Temporizador con tiempo límite (`TimeLimit` en `DA_GameTuning`), visible en el HUD *(dibujado en `BP_HUD_Paraguas` con Canvas, no en un `WBP_HUD`)*
- [x] Pantallas mínimas de victoria y derrota (tiempo agotado), con reinicio del nivel (D13)
- [x] Salida y meta colocadas en `L_TestWind` para probar
- [x] Indicador de meta en pantalla (D18), añadido a petición del usuario
- **Hecho cuando:** se puede ganar llegando a la meta y perder si se acaba el tiempo, y en ambos casos se puede reiniciar.

### H7 — Ciudad: blockout del mapa grande
- [x] Mapa `L_City`: calles en cuadrícula con manzanas de edificios-cubo bajos (D12, D15), salida y meta lejanas
- [x] Bordes envolventes (D17): al salir por un lado se aparece por el contrario, con un muro translúcido que marca el borde
- [x] Obstáculos fijos placeholder: papeleras y buzones *(como instancias del generador, no como `BP_StreetProp`)*
- [x] Comprobar que D10 (asignar `Velocity`) se comporta bien contra paredes (deslizamiento, sin atravesar ni engancharse)
- [x] Comprobar que la cámara sigue viendo al jugador entre edificios *(los edificios son bajos; comprobado con una captura desde el ángulo de juego)*
- **Hecho cuando:** se puede recorrer la ciudad de la salida a la meta con el viento en contra, a favor y de lado.

### H8 — Alcantarillas
- [x] Alcantarilla abierta; si el jugador entra, cae y se reinicia el nivel (D13) *(dentro de `BP_CityGenerator`, no como `BP_Manhole` suelto)*
- [x] Feedback de caída (animación o sonido simple) antes del reinicio
- [x] Colocar alcantarillas en `L_City` donde el viento lateral sea peligroso *(en las calles, al azar con semilla y fuera de las zonas seguras de salida y meta)*
- **Hecho cuando:** dejarse llevar por el viento cerca de una alcantarilla puede costar la partida.

### H9 — Peatones empujados por el viento
- [x] `BP_Pedestrian`: personas que el viento arrastra; al chocar empujan al jugador sin matarlo
- [x] Sistema de **empuje externo** en el jugador, compatible con D10: un término `PushVel` que se suma a la velocidad objetivo y se amortigua con el tiempo
- [x] Parámetros de empuje en `DA_GameTuning`
- **Hecho cuando:** los peatones se mueven con el viento y chocar con ellos desvía al jugador de forma legible.

### H10 — Objetos voladores
- [x] `BP_FlyingDebris`: objetos que el viento lanza por la ciudad (p. ej. cartón, cubo de basura, señal) con distintos pesos
- [x] Al golpear al jugador, empuje proporcional al peso (reusa `PushVel` de H9)
- [x] Spawner que los lanza a favor del viento actual
- **Hecho cuando:** los objetos que vuelan se ven venir y su golpe se nota según el peso.

### H11 — Ajuste y pulido del recorrido
- [x] Primer playtest completo de `L_City` y ajustes pedidos por el usuario (D20–D24): mapa más grande y `TimeLimit` de 220 s, ráfagas en tres niveles, alcantarillas más grandes en las que también caen los peatones, meta aleatoria y más variedad de edificios
- [x] Segundo playtest con los cambios (hecho por el usuario el 2026-11-17, sin ajustes pedidos)
- [x] Anotar en §9 y decidir siguientes pasos con el usuario: H12 (power-ups) y H13 (mobiliario arrancable)

### H12 — Power-ups (añadido a petición del usuario; H11 queda con el segundo playtest pendiente)
- [x] Peatones portadores con la cabeza brillante; al tocarlos coges el power-up (D29)
- [x] Power-up de tiempo: +15 s al instante y un número flotante «+15 s» junto al contador (D27)
- [x] Habilidad Shift Wind: mantener Shift o un gatillo activa el tiempo bala y, al soltar o a los 3 s, el viento gira hacia donde apunta el paraguas con una ráfaga fuerte (D28)
- [x] Icono de la habilidad junto al contador, que encoge mientras la mantienes y muestra el tiempo que queda
- [x] Playtest del usuario: los power-ups funcionan (2026-11-17)
- **Hecho cuando:** se pueden coger los dos power-ups de los peatones, el de tiempo se nota en el contador y Shift Wind permite cambiar el viento a voluntad de forma legible.

### H13 — Mobiliario arrancable y nuevos objetos voladores
- [x] **Árboles fijos** generados por el mapa, en vertical (sustituyen al contenedor como objeto grande, D31)
- [x] **Señales fijas** en la calle, como los árboles (D32)
- [x] **Arrancar mobiliario con ráfagas muy fuertes:** árboles, señales, papeleras y buzones pueden arrancarse del suelo y salir volando como el resto de objetos (D33)
- [x] El objeto volador «señal» actual pasa a ser una **tapa de alcantarilla** (D34)
- [x] Los **objetos grandes rebotan más** contra los edificios (D35)
- [x] Probar en PIE
- [x] Playtest del usuario y ajustes (rendimiento, cantidad de objetos, tronco con colisión y empujón del árbol; confirmado el 2026-11-17)
- **Hecho cuando:** en una ráfaga fuerte se ven árboles, señales, papeleras y buzones arrancarse y volar dejando un tocón o una base, los árboles rebotan sin perder velocidad contra los edificios y las tapas de alcantarilla vuelan girando como un disco o rodando de canto.
- **Especificación (respuestas del usuario, D36–D41):**
  - **Cuándo se arranca:** solo con las ráfagas fuertes de D21 (480–600) y con la ráfaga de Shift Wind (600). Las normales y las flojas nunca arrancan nada.
  - **Qué se arranca:** cada objeto fijo cercano al jugador (unos 35 m, como `PedActiveRadius`) tira según su tipo: papelera 40 %, buzón 25 %, señal 20 %, árbol 10 %.
  - **Qué queda:** un tocón (árbol) o una base (señal, papelera, buzón) pequeños, que se pueden esquivar. Lo arrancado no vuelve a aparecer en la partida.
  - **Árboles y señales:**
    - 1–2 árboles por lado de manzana en la acera, junto a papeleras y buzones.
    - Las plazas (8 % de las manzanas, D24) se llenan de árboles.
    - Una señal en una esquina de la mitad de los cruces.
    - El árbol tiene una copa de unos 3 m de diámetro (media calle, como el contenedor).
  - **Pesos al volar:** papelera 4, buzón 5, señal 6, árbol 10. Los voladores que aparecen solos siguen con caja 2, cubo 4 y tapa 6.
  - **El contenedor desaparece:** el objeto grande pasa a ser el árbol. Siguen apareciendo árboles volando con el viento (10 % de los objetos nuevos, `DebrisHugeChance`), además de los que se arrancan.
  - **Rebote:** los objetos grandes (árbol) rebotan con restitución 1,0 contra los edificios, sin perder velocidad. Contra todo lo demás, y el resto de objetos, siguen con `DebrisBounce` (0,7).
  - **Tapa de alcantarilla:** sustituye a la señal voladora, con peso 6 (el de la señal pesada actual). Al aparecer, 50 % gira en horizontal como un disco plano lanzado y 50 % rueda de canto como una moneda.
- **Notas técnicas para la implementación:**
  - Papeleras y buzones son hoy instancias del ISM (`Bins`, `Mailboxes`) de `BP_CityGenerator`. Para arrancar uno hay que quitar su instancia (`RemoveInstance`) y crear un `BP_FlyingDebris` en su sitio.
  - Con miles de instancias, conviene mirar solo las cercanas al jugador, como `NearbyManholes` (D23), al llegar una ráfaga fuerte (`OnWindChanged`). Árboles y señales se generarían igual, como ISM nuevos en `BuildCityContent`.
  - El rebote ya es por tipo de objeto en `OnComponentHit` (`DebrisBounce`); habría que añadir un rebote propio para los grandes. El rebote refleja `LastVel` con restitución `DebrisBounce` (0,7); con un valor por encima de 1 saldrían con más velocidad de la que traían.
  - El contenedor (tipo 3, `MI_DebrisHuge`, `DebrisHuge*`) se reutilizaría para el árbol volador (tronco más copa) o se sustituiría.

### H18 — Lluvia como indicador del viento (prueba; se puede hacer antes que H14)
> Pedido por el usuario (D53, provisional): probar a quitar las rayas de viento de H4 y que la propia lluvia, inclinada por el viento, enseñe hacia dónde sopla.
- [x] `NS_Rain` pegado al jugador como las rayas de H4 (la cámara lo sigue), con las especificaciones de abajo
- [x] Interruptor `bRainShowsWind` en `DA_GameTuning`: activado, lluvia sin rayas; desactivado, las rayas de H4 como ahora. Así el usuario compara las dos versiones sin rehacer nada
- [x] Parámetros nuevos en `DA_GameTuning` (categoría *Lluvia*) y en §4.4
- [x] Probar en PIE con ráfagas flojas, normales y fuertes (D21) y con Shift Wind *(comprobada la velocidad con varias ráfagas y una captura; falta el playtest del usuario)*
- **Hecho cuando:** sin las rayas, el usuario sabe hacia dónde sopla el viento y nota cada cambio solo con la lluvia; si no, se vuelve a las rayas o se combinan. *(Cerrado el 2026-11-20 con la lluvia casi horizontal, D66)*
- **Especificación:**
  - **Gotas:** sprites finos alineados con su velocidad (*velocity aligned*), estirados según la velocidad, para que la inclinación se vea como rayas.
  - **Velocidad:** caída vertical `RainFallSpeed` + viento × `RainWindFactor`, leído **cada fotograma** de un parámetro de usuario `WindVelocity` (lo pone el personaje o `BP_WindManager`). Las gotas que ya están cayendo también cambian de rumbo durante la transición de 0,3 s; si solo cambiaran las nuevas, el cambio de viento se notaría tarde, y no hay aviso previo (§6).
  - **Exagerar lo horizontal:** desde la cámara (−60°), la caída vertical se ve acortada y lo que se lee es la componente horizontal. `RainWindFactor` puede ser mayor que 1, para que hasta las ráfagas flojas (100–180) inclinen la lluvia de forma clara.
  - **Volumen de aparición:** una caja por encima del jugador que cubre el encuadre, **desplazada contra el viento** según la inclinación, para que la lluvia inclinada no deje huecos en el lado del que viene el viento.
  - **Coordenadas de mundo:** como en el arreglo de H4 (`Rotation Mode = None`), para que la lluvia no gire con el personaje.
  - **Opcional:** salpicaduras en el suelo y sobre el paraguas, y lluvia más densa con ráfagas fuertes.
  - **Rendimiento:** medir con `BP_DebugConsole` (GPU y Niagara) y ajustar `RainSpawnRate`.
  - **Ojo:** con la paleta fría (D50), la lluvia tiene que contrastar con el suelo mojado para leerse. Brillo y opacidad de las gotas, en el material, para que el usuario los ajuste.

### H14 — Arte: prueba del pipeline de punta a punta (cerrado el 2026-11-21)
> Objetivo: descubrir los problemas de Blender → Unreal con un muñeco feo antes de hacer el arte final. El usuario lo hace paso a paso supervisado por el agente con **Blender MCP** (§12.3). Detalle en §12.5.
- [x] **Agente:** medir los placeholders actuales (cápsulas, mobiliario, voladores, tamaños de edificio y de calle) y rellenar la tabla de §12.8
- [x] **Usuario + agente (Blender MCP):** paso a paso, revisando cada uno antes de seguir y guardando el `.blend` antes de cada cambio del agente:
  1. Unidades y orientación de la escena.
  2. `SK_TestHuman`: cuerpo base de cajas con tres loops por articulación y manos de bola.
  3. Rig con los nombres de §12.5 y pesos automáticos; poses de prueba (brazos arriba, zancada, giro de torso) para encontrar deformaciones.
  4. `SK_TestHero`: la armature duplicada y estirada (más alto y delgado), sin renombrar huesos. Prueba el esqueleto compartido con otras proporciones (D55).
  5. `A_Walk` (8–12 fotogramas) y `A_HoldUmbrella` (un fotograma), animadas sobre el peatón (`root`, D67).
  6. `SK_Umbrella`: cúpula + mango con shape keys `Open` y `Closed`, exportado como **skeletal mesh de un hueso** (las mallas estáticas no importan shape keys).
  7. `SM_TestHat`: una caja, para probar el socket de la cabeza.
  8. Exportar con los ajustes de §12.3 a `Content/Paraguas/Meshes/Characters/Test`. *(Pasos 1–8 hechos el 2026-11-20/21.)*
- [x] **Agente:** importar las dos mallas con el mismo `SKEL_Human` y retargeting de traslación (§12.5) *(el retargeting lo puso el usuario: el MCP no puede)*
- [x] **Agente:** `ABP_Human` con el andar y las capas procedurales de §12.6 en `BP_PlayerCharacter`; paraguas en `UmbrellaSocket`; sombrero de prueba en un peatón *(capas 1, 2, 3, 5 (en la rotación del paraguas), 6 y 7 (material); la capa 4 pasa a H15)*
- [x] **Agente:** `MPC_Wind` alimentado por `BP_WindManager` y un material de prueba que se mueva con el viento (`M_Umbrella`)
- **Hecho cuando:** los dos muñecos andan en el juego con sus proporciones, el prota se inclina contra el viento y el paraguas tiembla, gira en su mano y se cierra con la shape key, sin errores de importación.

### H15 — Protagonista final (activo desde el 2026-11-21)
- [ ] **Usuario + agente (Blender MCP):** paso a paso, revisando cada uno y guardando el `.blend` antes de cada cambio del agente. Primero el cuerpo base del peatón y después el prota sacado de él (D72):
  1. **Cuerpo base del peatón** en `ArtSource/Human.blend`, sobre la armature del peatón de prueba (`root`, 160 cm), con `Ref_TestHuman` de guía. Neutro (sin sombrero, moño ni coleta: son accesorios, §12.5), pose A, simétrico, tres loops por articulación.
  2. Pesos automáticos y poses de prueba (axilas, entrepierna, cuello). *(Pasos 1–2 hechos el 2026-11-21: `SK_Human`.)*
  3. Ciclos de piernas compartidos sobre el base (D67, D73): `A_Walk` nuevo con esfuerzo y `A_Run` (viento a favor), los dos sin patinar *(hechos el 2026-11-22)*. Sin `A_Brace`.
  4. **Prota** en `ArtSource/Hero.blend`: copia del base ajustada a `HeroRig` (180 cm), con chaqueta, bufanda, pelo, orejas, nariz y maletín (D75). Colores planos por zona (D71). *(Hecho el 2026-11-22: `SK_Hero` en el juego. Faltan los colores finales del usuario.)*
  5. Paraguas final: diseño de la parte de arriba (lo que más se ve), conservando la shape key `Closed` y el hueso `umbrella`; `Inverted` opcional.
  6. Animaciones del prota (§12.5): **`A_ShiftAim`** (una sola pose, D79); si sobra tiempo, `A_FallManhole` y `A_Victory`. `A_HoldUmbrella` se reutiliza. *(2026-11-23: `A_ShiftAim` hecha por el usuario y montada en el juego.)*
  7. Exportar con los ajustes de §12.3 (base, prota, paraguas y animaciones).
- [x] **Agente:** bufanda que se mueve con el viento *(con huesos y cadena procedural en `ABP_Human`, D75; 2026-11-22)*
- [ ] **Agente:** animaciones de Shift Wind, caída y victoria conectadas (cuando existan, paso 6)
- [ ] **Agente:** sustituir los placeholders `BodyMesh` y `UmbrellaMesh`; ajustar la cápsula al modelo; caída (D13) con la malla nueva *(malla `SK_Hero` puesta y cápsula sin cambios, 2026-11-22; `BodyMesh`/`UmbrellaMesh` siguen ocultos calculando y falta revisar la caída)*
- [x] **Agente:** capa 4 de §12.6 con el prota final: brazo derecho con Two Bone IK hacia el paraguas, y el viento desplazando el paraguas según `Catch` (pasa de H14 a H15, 2026-11-21) *(hecho el 2026-11-23; el usuario lo da por bueno)*
- **Hecho cuando:** el protagonista final se juega igual que el placeholder (misma colisión) y se lee el viento en su cuerpo y en el paraguas.

### H16 — Ciudad: suelo, edificios, árboles y mobiliario (propuesto)
- [ ] **Agente:** `M_Ground` por posición de mundo (calzada, acera, bordillo, pasos de cebra, interior de manzana) sobre el plano actual
- [ ] **Usuario:** texturas de suelo; kit de edificios; árbol (tronco + copa + tocón); mobiliario y voladores (§12.8)
- [x] **Agente:** desvanecido de edificios y alturas nuevas (D47, D51, D80) *(hecho el 2026-11-24 con las cajas actuales: `M_Building` + `MPC_Buildings`, desvanecido del edificio entero y zócalo; probado por el usuario, salvo el edificio de la meta y el rendimiento)*
- [ ] **Agente:** `BP_CityGenerator` usa las piezas del kit y coloca los decals (D48), sin cambiar la colisión; desde D84 los tamaños en planta se redondean al módulo del kit (se hace en H25); color por instancia; árboles con balanceo por `MPC_Wind`
- **Hecho cuando:** la ciudad se ve con el arte nuevo, el rendimiento se mantiene (medido con `BP_DebugConsole`) y todo se juega igual.

### H17 — Peatones (propuesto)
- [ ] **Usuario:** ~~malla de peatón y ciclos de piernas~~ (pasan a H15, D72); quizá una segunda malla «ancha», accesorios (sombreros, moño, coleta, melena…), poses de torso `A_CoverHead` y `A_HoldHat`, ropa como el plumífero y paletas de color
- [ ] **Agente:** `BP_Pedestrian` con malla, escala de huesos, colores (Custom Primitive Data) y accesorios al azar; nuevo sorteo en `RecyclePedestrian`; brillo de portador (D29) por el material de la cabeza
- [ ] **Agente (opcional, D60):** caída y resbalón estéticos
- **Hecho cuando:** los 120 peatones se ven variados, corren o andan con esfuerzo según el viento, se tapan la cabeza o se sujetan el sombrero y los portadores se distinguen, sin bajar el rendimiento.

### H19 — Meta en una puerta y tiempo bala (propuesto)
- [x] **Meta = puerta (D58):** `BP_Goal` pasa a ser una puerta en una fachada que dé a una calle, con un área de victoria delante. La colocación aleatoria de D22 busca un edificio con fachada a calle a 500–560 m. El indicador de meta (D18) apunta a la puerta. *(Hecho en H21. Con el desvanecido (D80), el edificio de la meta puede desvanecerse si tapa al prota, pero la puerta es un actor aparte y se sigue viendo; falta verlo en el playtest)*
- [x] **Victoria (D57):** al entrar en el área, se quita el control y el prota anda hacia la puerta *(hecho en H21 con un movimiento simple; cerrar el paraguas y la animación, cuando existan, §12.5)*
- [x] **Tiempo bala (D59):** *(hecho el 2026-11-20 con `ShiftPlayerSpeedScale` = 0,5 y zoom por FOV, ver §9)* parámetro `ShiftPlayerSpeedScale` en `DA_GameTuning` (1 = como ahora, 0,2 = como el mundo) que escala la velocidad de movimiento del prota durante Shift Wind; `TurnRate` sin cambios. Comprobar que el viento y los empujones sobre el jugador también se sienten coherentes en ese tiempo
- [ ] Playtest del usuario
- **Hecho cuando:** se gana entrando en el área de la puerta y el tiempo bala se nota también en el movimiento del prota sin perder control del giro.

### H20 — Escalada de caos con el tiempo (propuesto; cuando el arte esté implementado o en proceso)
> Última feature grande (D61). La partida se vuelve más difícil y caótica según avanza el tiempo. **El balance actual es el punto medio:** se alcanza a mitad de `TimeLimit` y después sigue subiendo. Cambio moderado, no exagerado. Sensación buscada: un día de lluvia fuerte que acaba en una locura de cosas volando y gente patinando. Los valores de la tabla son una propuesta para el primer playtest.
> **Implementado el 2026-11-21** (jugabilidad, depuración y lluvia; D68). Cómo quedó, en §9.
- [x] **Intensidad (`Chaos`, 0 → 1):** `BP_GM_Paraguas.GetChaos()` = tiempo de juego / `TimeLimit`, limitado a 0–1. *Sin curva `C_Chaos`:* las herramientas MCP no crean curvas ni structs, así que la intensidad es lineal y la forma la da cada rampa (dos tramos con pendiente propia).
  - Se cuenta el **tiempo jugado**, no el que queda: los +15 s (D27) no bajan el caos; si la partida pasa de `TimeLimit`, se queda en 1.
  - Se usa el tiempo de juego del mundo (`GetGameTimeInSeconds`), que el tiempo bala ralentiza igual que al contador (D28); al reiniciar el nivel vuelve a 0.
- [x] **Rampas:** vectores en `DA_GameTuning` (categoría *Caos*), X = Inicio, Y = Mitad, Z = Final, en vez del struct `S_Ramp`. `BP_GM_Paraguas.Ramp(R)` interpola X → Y de 0 a 0,5 y Y → Z de 0,5 a 1. **Mitad = el valor de antes**. Los escalares sustituidos se borraron del tuning; tabla en §4.4.
- [x] **Consulta, sin eventos:** cada sistema pide el valor cuando lo usa:
  - `BP_WindManager.ChangeWind` / `ScheduleNextChange`: probabilidades y rangos de las ráfagas, y el intervalo hasta el siguiente cambio.
  - `BP_CityGenerator.SpawnDebris` y nuevo `DebrisTimer`: intervalo, máximo de activos y probabilidad de árbol.
  - `UprootFurniture` (H13): multiplicador de las probabilidades de arranque.
  - `RollPickup` (al aparecer o recolocar peatones): probabilidad de portador (H12).
  - `BP_PlayerCharacter.ShiftRelease`: fuerza de la ráfaga de Shift Wind (D68).
- [ ] **Capa estética** (sensación sin subir la dificultad): ~~densidad de lluvia~~ (hecha: densidad, velocidad y salpicaduras, D68), amplitud del ondeo por `MPC_Wind` (bufanda, copas), volumen del loop de viento, temblor de cámara suave y luz algo más oscura. Opcional: un trueno al 50 % y otro al 80 % para marcar el cambio. *Queda para más adelante, a petición del usuario.*
- [x] **Límites fijos:** `DebrisMaxCountCap` (120) y `ChangeIntervalFloor` (1,5 s). `ChangeWind` no cambia el viento durante el tiempo bala (dilatación global < 1): lo reprograma. Pendiente: medir el rendimiento con 120 voladores en `BP_DebugConsole`.
- [x] **Depuración:** `ChaosOverride` en `DA_GameTuning` (−1 = desactivado; 0–1 fija la intensidad); «Caos N» (porcentaje) en el HUD cuando `bShowDebug` está activo.
- [ ] Playtest del usuario y ajuste de las rampas
- **Hecho cuando:** al principio la partida es algo más tranquila que ahora, a mitad se juega como hoy y al final hay claramente más ráfagas, más fuertes y más seguidas, más objetos volando y algo más de pickups, sin caídas de rendimiento ni situaciones injugables.
- **Rampas propuestas (Inicio → Mitad (actual) → Final):**

| Parámetro | Rampa | Notas |
|---|---|---|
| `GustWeakChance` | 0,25 → 0,15 → 0,10 | Menos ráfagas flojas al final |
| `GustStrongChance` | 0,05 → 0,15 → 0,30 | Más ráfagas fuertes; con ellas suben solos los arranques (≥ `GustStrongMin`, D36) |
| `StrengthMin / Max` (normal) | 220 / 340 → 220 / 380 → 220 / 420 | El rango se abre por arriba |
| `GustStrongMin / Max` | 480 / 560 → 480 / 600 → 500 / 720 | El mínimo no baja de 480, para no cambiar el umbral de arranque |
| `ChangeIntervalMin / Max` | 4 / 11 s → 3 / 8 s → 1,5 / 4,5 s | Con suelo de 1,5 s |
| `DebrisInterval` | 1,0 → 0,5 → 0,3 s | |
| `DebrisMaxCount` | 40 → 80 → 120 | Medir rendimiento con 120 |
| `DebrisHugeChance` | 0,05 → 0,10 → 0,15 | Más árboles volando al final |
| `UprootChance*` (multiplicador) | ×0,7 → ×1 → ×1,3 | Opcional |
| `PickupChance` | 0,065 → 0,083 → 0,11 | Sube menos que los obstáculos, para que el caos no se compense |
| `PedestrianCount` | 120 fijo | No se escala (rendimiento); la «gente patinando» sale del resbalón de D60 con más viento. Si hace falta, `PedWindFactor` 0,9 → 1 → 1,15 |

- ~~**Pregunta para el usuario:** con ráfagas fuertes de hasta 720 al final, ¿la de Shift Wind se queda en 600 o sube?~~ Sube (D68). La rampa de `PickupChance` de la tabla es anterior a D63; la que se usa es 0,10 → 0,125 → 0,16 (D68).

### H21 — Power-ups nuevos, meta en puerta y herramienta de diseño de nivel (pedido por el usuario el 2026-11-20)
- [x] **Quietos** (D62): al coger el power-up, peatones y objetos voladores se paran 3 s (`FreezeDuration`); el viento y el jugador no
- [x] **Empuje** (D62): habilidad que se guarda y se lanza con Shift o un gatillo, como Shift Wind; aparta peatones y voladores en 10 m. Solo se lleva una habilidad a la vez; icono naranja en el HUD
- [x] **Ligero** (D62): al cogerlo, durante 5 s el viento y los empujones afectan al prota el doble
- [x] Cinco tipos de portador al 20 % y portadores 1 de cada 8 (D63)
- [x] **Meta en puerta** (D58, D57): lo que tocaba de H19
- [x] **Herramienta de diseño de nivel** (D64): panel `Tools/EUW_LevelDesign`, guía en §13
- [x] Probar en PIE
- [x] Playtest del usuario (2026-11-20): funciona; se pidieron más distancia de aparición, atajos de debug 1–5 y el tiempo bala de D59. Falta que el compañero pruebe el panel
- **Hecho cuando:** los tres power-ups nuevos se cogen de los peatones y se notan, se gana entrando por una puerta a 500–560 m y el compañero puede cambiar la ciudad, el tamaño del mobiliario, el tiempo y la distancia de la meta desde el panel sin ayuda del agente.

### H22 — Animaciones propias del prota con paraguas y maletín (propuesto, pedido por el usuario el 2026-11-22; si da tiempo)
> Hoy el prota usa los ciclos compartidos del peatón (`A_Walk`, `A_Run`) con dos poses de brazo encima: `A_HoldUmbrella` (brazo derecho) y `A_HoldBriefcase` (brazo izquierdo, mezclada al 75 % con el ciclo para que no quede quieto). Este hito los sustituye por ciclos hechos para él.
- [ ] **Usuario:** `A_HeroWalk` y `A_HeroRun` animados sobre `HeroRig`, con el paraguas en alto y el maletín en la mano (balanceo del maletín incluido)
- [ ] **Agente:** exportar e importar; en `ABP_Human`, el prota usa sus ciclos en vez de los compartidos y se quitan (o se bajan) las capas de los brazos; medir la zancada para `WalkRefSpeed` / `RunRefSpeed` del prota
- **Hecho cuando:** el prota anda y corre con paraguas y maletín sin brazos rígidos ni maletín atravesando la pierna, y los pies no patinan.

### H23 — Menús y flujo de partida (propuesto, pedido por el usuario el 2026-11-22; prioridad alta)
> Objetivo: un ciclo completo título → menú → partida → final (victoria o derrota) → volver a jugar, **sin salir nunca del nivel**. Decisiones en D76–D78. Sustituye las pantallas mínimas de victoria y derrota de H6.
- **Principios (D76):**
  - Los menús se ven **sobre el propio nivel en marcha**, con la **misma cámara de juego** en su encuadre de partida (sin transición de cámara al pulsar Play). Peatones andando y lluvia activa; **sin prota en escena y sin viento** hasta que empieza la partida.
  - **Todos los textos en inglés.**
  - Widgets UMG (`WBP_`) navegables con **ratón, teclado y mando**; cada pantalla con un botón con foco por defecto; Esc / B = atrás en submenús.
- [x] **Ráfagas en los menús de inicio (D77):** solo en Menú 0, Menú 1 y Opciones abierto desde el Menú 1 (no en pausa ni en victoria o derrota). Al **pulsar un botón** o **cambiar de menú** (no al pasar el ratón o el foco por encima) se lanza una ráfaga corta que empuja a los peatones.
  - Función reutilizable en `BP_WindManager`: `TriggerGust(Dirección, Fuerza, Duración)`, que sube la fuerza y la devuelve a cero con una curva; independiente del viento de partida. Los peatones ya reaccionan al viento (H9), así que se reutiliza ese empuje.
  - Dirección aleatoria o ligada a la transición (el menú sale hacia la izquierda → ráfaga hacia la izquierda). La lluvia (D66) se inclina con la ráfaga y suena un golpe de viento (SFX) cuando haya sonido.
  - Cooldown corto (~0,3 s, en `DA_GameTuning`) para que pulsar rápido o arrastrar los sliders no encadene ráfagas.
- [x] **Menú 0 — Título:** **WIND SHIFT** en grande y **«Press Shift to start»**. Si se detecta mando, el texto cambia a **«Press any button»** y vale cualquier botón. → Menú 1.
- [x] **Menú 1 — Principal:** **Play**, **Options**, **Quit** (cierra el juego). Play → secuencia de inicio.
- [x] **Menú 2 — Opciones:** sliders **Master**, **Music** y **Effects**; **Back** (y Esc / B) vuelve al menú desde el que se abrió (Menú 1 o pausa).
  - Sound Classes (Master / Music / SFX) + Sound Class Mix; todos los sonidos del juego llevan su Sound Class (tenerlo en cuenta al hacer el sonido).
  - Valores guardados en un SaveGame y cargados al arrancar.
- [x] **Secuencia de inicio (al pulsar Play):**
  1. Mensaje **«Your shift starts in [TimeLimit]. Get to work!»**.
  2. Desaparecen las letras y el **timer sube a su posición en el HUD** (hoy el timer se dibuja con Canvas en `BP_HUD_Paraguas`: interpolar su posición ahí o pasarlo a un widget).
  3. Aparece el **indicador de meta (D18) parpadeando**.
  4. El **prota entra desde el borde de la pantalla**.
  5. **Empieza el viento.**
  - Input del jugador bloqueado hasta el final de la secuencia; el timer (y el caos de H20) empiezan a contar cuando el jugador recibe el control.
- [x] **Menú 3a — Victoria:** el prota entra en el edificio (D57) → **iris** (máscara negra circular) que se cierra hacia la puerta de la meta → **«Congratulations!»** y **«You made it with [m:ss] to spare»** → botón **Play again**.
- [x] **Menú 3b — Derrota (tiempo agotado):** se quita el control y se para el viento → iris que se cierra hacia el prota → **«You're late!»** → botón **Play again**.
- [x] **Menú 4 — Pausa:** Esc (teclado) o Start (mando) durante la partida; pausa el juego. Botones **Resume**, **Restart**, **Options** (su Back vuelve a la pausa) y **Main menu**. Salir del juego solo desde el Menú 1.
- [x] **Reinicio (D78):** recargando el nivel, con fundido a negro y de negro a imagen. Un flag en un **GameInstance** nuevo dice qué mostrar tras la recarga:
  - Play again / Restart → se salta título y menú y arranca **directamente la secuencia de inicio**.
  - Main menu → Menú 1.
  - Arranque normal del juego → Menú 0.
  - El volumen sobrevive a la recarga.
- [ ] Probar en PIE con teclado y ratón y con mando — teclado probado por el agente (2026-11-23); **mando sin probar**
- [ ] Playtest del usuario
- **Propuestas del agente pendientes de confirmar** (no están en §8): pausa también con **P** (en PIE, Esc cierra la sesión); atrás también con **Retroceso**; `Start` deja de reiniciar (ahora es pausa; R sigue reiniciando en partida); dirección de las ráfagas al azar; durante el mensaje de inicio el timer se ve grande en el centro y de ahí sube; estilo de los menús provisional (Roboto, botones oscuros) hasta que el usuario decida el arte (D52).
- [ ] **Arte de UI pintado (D94–D96; esperar a que el usuario diga cuándo):** fotos de las piezas en `ArtSource/Paintings/Reference/UI/` (mejor si el usuario las escanea a 300 ppp, de frente).
  - Recortar con alfa (quitar el papel crema y corregir la luz), como la tapa (`maketex_manhole.py`): cifras 0–9 y `:`, mano, mano con rayitas (las rayitas están separadas del dedo y se pueden recortar aparte), flecha amarilla, reloj y flecha azul por separado. Importar como texturas de UI (`TC_UserInterface2D`, sin mips).
  - Temporizador y distancia con las cifras en casillas de ancho fijo (`BP_HUD_Paraguas` dibuja con Canvas).
  - Indicador de meta: reloj + flecha giratoria por el borde y encima de la meta cuando se ve, distancia debajo sin «m».
  - Cursores por software: mano en menús (con mando, salta a la opción con foco), rayitas al hacer clic; flecha amarilla en partida; sin cursor en partida con mando.
  - [x] **Recorte e importación (2026-11-28):** 40 texturas en `/Game/Paraguas/UI/Textures` (`T_UI_*`; iconos en tiras de 3 fotogramas, cifras en casillas de ancho fijo, reloj y flecha centrados en el mismo punto, `T_UI_BoilBG` en atlas 2×2). Scripts en `ArtSource/Paintings/Tools/ui_*.py` (Blender en segundo plano). Material `M_UI_Boil` (+ 25 `MI_UI_*`): hierve a `MPC_UI.BoilFPS` (6), recorta con `Fill` (barra de la cajita) y llena la boca del slider con `MPC_UI.SliderMaster/Music/Sfx`.
  - [x] **Menús con iconos (2026-11-28):** `WBP_Menu` sin textos salvo el logo provisional del título; botones en fila (play/engranaje/puerta; play/repetir/engranaje/casa; repetir/casa en el final, con `B_EndHome` nuevo); sliders = boca + cremallera; tecla Shift o botón de mando bajo el título. **Cualquier tecla o clic** arranca desde el título (`OnKeyDown`/`OnMouseButtonDown` en `WBP_Menu`). Visto en PIE el menú principal; **opciones, pausa y cualquier-tecla sin probar** (el MCP no puede pulsar en el juego).
  - [x] **HUD (2026-11-28, `BP_HUD_Paraguas`):** `DrawDigits` (cifras pintadas en casillas, también «:» y «+», array `DigitTex`) y `TimerText` (m:ss). Timer arriba en el centro; **cajita** siempre visible debajo (vacía, o con Shift Wind/Empuje; la barra de colores se vacía mientras dura el tiempo bala); **Quietos y Ligero** en cajitas al lado con la barra vaciándose; aviso **«+15»** que vuela al timer y se desvanece. **Reloj de meta** (D94): por el borde (margen 150 px) con la flecha girando hacia la meta, o encima de la meta con la flecha hacia abajo cuando se ve; metros debajo sin «m». Visto en PIE: timer, cajita vacía y reloj con flecha y distancia. **Sin probar:** cajita con power-ups y el «+15» (hace falta coger power-ups).
  - [x] **Secuencia de inicio (D98, 2026-11-28):** `DrawIntro` reescrito. Pantalla negra = `M_UI_Iris` dibujado por el HUD, con las rayas de `T_UI_BoilBG` hirviendo en la parte negra (también en los finales). Reloj grande vibrando en el centro → a `IntroTextTime` (1,2 s) el reloj escupe el timer, que **ya cuenta** (`IntroTimerTick` en `BP_GM_Paraguas` suma `IntroTimeBonus` = 5 s y arranca el tiempo) → 0,8 s después se abre el círculo desde el reloj (0,9 s) → el reloj se encoge y viaja a su sitio → sale la flecha desde dentro (0,3 s) → el prota entra por el borde (`IntroFlyTime` 2,5 s). Funciones nuevas en el HUD: `GoalPos`, `DrawClockAt`.
  - [x] **Finales (D100, 2026-11-28):** en `P_End` de `WBP_Menu`, `EndClock` (reloj) y `Row_EndTime` con las cifras pintadas (`M_UI_Digit` + `T_UI_DigitAtlas`, valores en `MPC_UI.EndD0–2`); en la derrota marca 0:00 y vibra (`bEndLost`, en el *Tick*). Botones repetir y casa con los colores invertidos (`MI_UI_*_Inv`, parámetro `Invert` de `M_UI_Boil`) porque sobre negro no se veían. **Sin sonido** (H24).
  - [x] **Cursores (D95, 2026-11-28):** `WBP_CursorArrow` (flecha amarilla, partida) y `WBP_CursorHand` (mano, menús; las rayitas salen al hacer clic o pulsar, con `BP_GI_Paraguas.ClickTime`), puestos con `SetMouseCursorWidget` al construir `WBP_Menu`. La raíz de `WBP_Menu` fuerza el cursor mano; en partida, cursor flecha, oculto si se juega con mando; **con mando en los menús, el ratón salta al botón o slider con foco** (`CursorToFocus`/`MoveCursorTo`).
  - Probado en PIE: secuencia (pantalla negra con reloj vibrando; timer 5:01 al empezar; reloj de meta y cajita de Ligero en partida) y derrota (0:00, reloj vibrando, casa). **Sin probar:** victoria, iris abriéndose y viaje del reloj en movimiento (solo capturas fijas), cursores (no salen en la captura del editor), mando, opciones, pausa, cualquier tecla.
  - [x] **Correcciones del usuario (2026-11-28):** flecha del reloj recortada de nuevo sin los trozos del borde del reloj (`T_UI_GoalPointer`; `T_UI_GoalArrow` queda sin usar) y metida un 14 % del tamaño bajo el reloj; en los menús el cursor «Default» también es la mano (`WBP_Menu` cambia el widget de cursor al entrar y salir de partida); **iris también al caer por la alcantarilla** (`EndTick` de `BP_PC_Paraguas` reescrito: se cierra hacia el prota a los 0,15 s, sin pantalla final, y recarga como antes); exposición de la UI ×1,3 (`MPC_UI.UIExposure` en `M_UI_Boil` y `M_UI_Digit`; tinte 1,3 en las texturas del HUD); `DrawDigits` ignora lo que no sea cifra, «:» o «+» (salían ceros con los avisos de texto de otros power-ups); Quietos y Ligero sin caja, icono que se desvanece.
  - **Propuestas del agente pendientes de confirmar:** con la meta a la vista, la flecha del reloj apunta hacia abajo; las rayitas de la mano salen también al pulsar cualquier tecla en los menús; tiempos de la secuencia (1,2 + 0,8 + 0,9 + 0,8 + 0,3 s) y bonus de 5 s; el título sigue con el texto «WIND SHIFT» hasta que haya logo.
  - **Juego sin palabras (D97–D100):** cambiar todos los textos de `WBP_` y `BP_HUD_Paraguas` por iconos y cifras pintadas; nueva secuencia de inicio con el reloj (D98); cajita de power-ups y sustitución (D99); finales con el reloj (D100).
  - **Piezas que pinta el usuario** (hoja con huecos y casillas: `ArtSource/Paintings/Reference/UI/UI_PiezasPorPintar.html`, publicada como artefacto privado): logo; teclas/botones (Shift y un botón de mando); play, engranaje, puerta, casa, repetir; altavoz, nota musical, explosión, flecha curva (atrás); cajita blanca; un icono por power-up (tiempo, Shift Wind, Quietos, Empuje, Ligero); «+» (y «s»); fondos de botón y marca de foco si se quieren.
  - **Por decidir:** qué hace la flecha del reloj cuando la meta está en pantalla (¿apunta hacia abajo a la meta o se esconde?); si el aviso «+15 s» de los power-ups usa también las cifras pintadas (faltarían «+» y «s»); resto del pack de menús (logo, fondos de botón, marca de foco, sliders, panel, fuente).
- **Fuera de alcance por ahora (si sobra tiempo):** indicación de controles en pantalla y créditos.
- **Caída por alcantarilla (D78):** reinicia como Play again, directo a la secuencia de inicio, sin pantalla propia.
- **Hecho cuando:** se puede arrancar el juego, pasar por título, menú y opciones con ráfagas que mueven a los peatones, jugar, ganar o perder con su pantalla, pausar y volver a jugar, todo con ratón, teclado o mando y sin salir del nivel.

### H24 — Sonido (propuesto, 2026-11-22; lo hace el compañero)
> Lista de sonidos hecha por el usuario y su compañero. **El compañero crea los sonidos**; el agente los importa y los conecta en los Blueprints. Todos llevan su Sound Class (Master / Music / SFX) para los sliders de opciones de H23. Carpeta `Content/Paraguas/Audio`, prefijo `SFX_`.
- [ ] **Compañero:** sonidos de la lista
  - **Música:** un tema en loop (Sound Class Music).
  - **Ambiente:** viento ambiente (loop), ráfaga de viento (cambio de viento, Shift Wind y ráfagas de los menús de H23), lluvia (loop).
  - **Prota:** aleteo del paraguas; choque del prota; caída por una alcantarilla.
  - **Peatones:** gritillos de la gente.
  - **Choques de voladores:** caja, buzón / papelera, tapa de alcantarilla, señal, árbol y peatón. Contra un edificio no hay sonido propio: si es el prota quien choca, suena solo el choque del prota
  - **Arrancar mobiliario (H13):** árbol, buzón / papelera y señal.
  - **Coger power-up:** Shift Wind, Tiempo, Ligero (peso), Quietos (stop) y Empuje (onda expansiva).
  - **Lanzar Empuje:** onda expansiva.
  - **UI:** pulsar botón, atrás / salir, empezar partida, victoria, derrota por tiempo y derrota por alcantarilla.
- [x] **Agente:** Sound Classes y Sound Class Mix (Master / Music / SFX); importar y conectar cada sonido en su evento; volumen y tono algo variados en los que se repiten mucho (choques, gritillos) y límite de sonidos a la vez para que no se saturen *(2026-11-29: 44 placeholders con su nombre definitivo, conectados; lista para el compañero en `ArtSource/Audio/LISTA_SONIDOS.md`; detalle en §9)*
- [x] **Agente:** música en `BP_MusicManager` *(2026-11-29: primero por capas con placeholders, luego con los 12 stems (D113) y al final **por bloques encadenados con Quartz** (D114), con los 8 bloques del músico)*
- [ ] **Compañero / músico:** sustituir los placeholders (reimportar encima, ver la lista) *(2026-11-29: música hecha, 8 bloques. 2026-11-30: viento, lluvia, choques, power-ups (coger y usar), paraguas y pasos hechos; quedan aleteo, choque del prota, alcantarilla, arrancar mobiliario, UI de partida y los propuestos)*
- [ ] **Usuario:** colocar los notifies `AN_Footstep` en `A_Walk`, `A_Run` y `A_WalkSide` (el MCP no puede, ver la lista)
- [ ] Playtest del usuario y del compañero (oír que cada sonido sale en su momento; el agente no puede oír)
- **Hecho cuando:** todos los sonidos de la lista suenan en su momento, los sliders de opciones los controlan y no se satura con muchos choques a la vez.

### H25 — Rediseño de la dirección artística (propuesto, pedido por el usuario el 2026-11-24)
> Personajes más cartoon, animación de coger el viento, materiales con los cuadros del usuario y kit de edificios por piezas (D81–D84). Cambia partes de H15, H16 y H17.
- [ ] **Usuario + agente:** *(montada el 2026-11-24 en `L_LookTest` con ruido procedural; falta la opinión del usuario y las texturas de cuadros)* **prueba de look** en una escena pequeña antes de rehacer nada: un trozo de fachada con ventana, suelo mojado con charco, una textura de cuadro con su normal y el prota con la ropa en *boiling* y la piel iluminada
- [ ] **Usuario:** fotos de los cuadros (con luz rasante si se quiere relieve real), texturas repetibles y normales
- [ ] **Agente:** materiales: `M_Character` con ropa *unlit* y *boiling* y piel iluminada (D83); `Wetness` en un MPC, charcos en `M_Ground`, texturas de los cuadros en coordenadas de mundo; ~~LUT sacado de un cuadro~~ (pasa a H26)
- [x] **Usuario:** concepts del prota (Ito) y de los peatones (Workers: dos cuerpos, cinco cabezas, corbata opcional y tres colores por traje y cabeza, D88) *(2026-11-25)*
- [x] **Agente:** tapa de alcantarilla con la cara pintada del usuario (D87) *(2026-11-25; falta verla jugando)*
- [x] **Agente:** planos de referencia de los concepts en `Ito.blend` y `Worker.blend` *(hecho el 2026-11-25)*
- [ ] **Agente:** Workers en Unreal: cuerpo, cabeza, corbata y colores al azar en `BP_Pedestrian` (y en `RecyclePedestrian`) (D88) *(2026-11-26: montado con el primer cuerpo y la primera cabeza; faltan el cuerpo estrecho, las otras cuatro cabezas y los colores definitivos)*
- [ ] **Usuario:** remodelar el prota y los peatones (D81) y volver a pesarlos; el agente prepara los pesos con Data Transfer y revisa huesos, *roll* y nombres antes de exportar
- [ ] **Agente:** reajustar lo que depende de las proporciones: `A_HoldUmbrella`, `A_HoldBriefcase` y `A_ShiftAim` (que no atraviesen el cuerpo), IK de la capa 4, `UmbrellaSocket`, cadena de la bufanda y patinaje de pies
- [ ] **Usuario:** reanimar lo que no encaje (sobre todo peatones) y la animación de coger el viento (nombre provisional `A_CatchWind`, D82)
- [ ] **Agente:** conectar `A_CatchWind` en `ABP_Human` (ráfaga fuerte + viento por la espalda, con histéresis) y la elevación de la malla
- [ ] **Usuario:** piezas del kit de edificios con el módulo elegido (D84) y la puerta de la meta
- [ ] **Agente:** `BP_CityGenerator` con módulo y piezas (ISM por pieza), desvanecido por edificio con todas sus piezas, puerta de meta; medir el rendimiento con `BP_DebugConsole` *(2026-11-25: módulo, piezas por manzanas alrededor de la cámara y desvanecido en GPU hechos, D86; 2026-11-29: puerta de meta con el kit, D110; faltan playtest y rendimiento)*
- [x] **Agente:** meta en una puerta del kit iluminada con destellos (D110), borde como pared brillante que frena (D111) y meta a 750–850 m en línea recta (D109) *(2026-11-29; falta el playtest del usuario)*
- **Hecho cuando:** los personajes nuevos se juegan igual (mismas cápsulas) y leen el viento, el mundo se ve mojado y táctil con los cuadros del usuario, los edificios tienen esquinas, ventanas y puertas, y el rendimiento se mantiene.

### H26 — Postproceso y gradación de color (propuesto, pedido por el usuario el 2026-11-29)
> Controlar la luz y el color de la imagen final, **después** de las luces y los materiales de la escena. El usuario no conoce el postproceso: el agente explica cada ajuste y lo enseña con capturas antes/después; **el usuario decide el aspecto** (D50, §12.11). Se parte de `PP_Look` en `L_City` (sin límites: saturación 0,95, sombras hacia violeta, viñeta 0,55, grano 0,25; `M_PickupOutline` en *Weighted Blendables*). Recoge el «LUT sacado de un cuadro» de H25. El contorno de tinta (`M_LT_Ink`) ya se probó y se descartó (§9).
- [x] **Agente:** inventario: todos los ajustes activos de `PP_Look`, si hay otros `PostProcessVolume` (también en `L_LookTest` y los niveles de menú de H23) y lo que viene de Project Settings (autoexposición, *Bloom*, *Motion Blur*, *Lens Flares*, *Local Exposure*). Apuntarlo aquí. *(2026-11-29)*
  - **Volúmenes:** en `L_City` solo `PP_Look` (`PostProcessVolume_0`, *Unbound*, prioridad 0, peso 1). Los menús de H23 están en `L_City`: no hay niveles de menú. `L_LookTest` y `L_TestWind` son de prueba y no se han revisado.
  - **Overrides activos de `PP_Look`:** saturación global 0,95; gamma de sombras (0,95; 0,90; 1,12) y ganancia de sombras (0,95; 0,90; 1,10), que llevan las sombras hacia violeta; viñeta 0,55; grano 0,25; *blendable* `M_PickupOutline` (peso 1). Desde 2026-11-29, también la exposición (abajo).
  - **Lo que viene del proyecto o del motor** (sin override): autoexposición por histograma con compensación 1 (`r.DefaultFeature.AutoExposure.Bias`) y rango extendido; *Local Exposure* bilateral con contraste 0,8 en luces y sombras (`DefaultEngine.ini`); *Bloom* activo (método SOG, intensidad 0,675, umbral −1); *Motion Blur* desactivado (`r.DefaultFeature.MotionBlur=False`); *Lens Flares* desactivados (`r.DefaultFeature.LensFlare` 0); tonemapper *Filmic* por defecto; aberración cromática 0; *Depth of Field* sin efecto (distancia focal 0); nitidez 0.
- [x] **Agente:** **exposición fija**: medir la exposición que usa ahora la partida y fijarla en `PP_Look` a ese mismo valor (*Manual*, o Min = Max), para que la imagen no cambie a la vista y deje de adaptarse sola al pasar por zonas claras u oscuras. **Ojo:** los materiales *unlit* (`M_LT_BoilFlat` y sus hijas, ropa de Ito × 0,085, `M_UmbrellaBoil`) están compensados para la exposición actual; comprobarlos después. Quitar *Motion Blur* si está activo (con la cámara cenital emborrona el suelo y la lluvia). *(2026-11-29)*
  - **Medida** con `show VisualizeHDR` en PIE: EV100 medio de la escena −3,27 y −3,36 en dos puntos del recorrido.
  - **Aplicado** en `PP_Look`: `AutoExposureMinBrightness` = `AutoExposureMaxBrightness` = **−3,3**. Con la compensación 1 de siempre, la exposición final queda en −4,3.
  - **Comprobado:** captura antes/después en la misma vista congelada, iguales (`HighresScreenshot00035–36`). En una vista más oscura (media −3,64) la exposición se queda en −4,3, en vez de bajar a −4,64. Como la exposición no cambia, los materiales *unlit* siguen bien compensados.
  - *Motion Blur* ya estaba desactivado.
- [x] **Agente + usuario:** **sesión guiada de ajustes** en un punto fijo de `L_City` (PIE congelado con `slomo`, método de §9 del 2026-11-28). Una tanda de capturas por grupo, cada una con 2–3 variantes, y el usuario elige:
  - balance de blancos (temperatura y tinte);
  - *Color Grading* por zonas: saturación, contraste, gamma y ganancia en sombras, medios y luces;
  - *Bloom* (halo de farolas, ventanas encendidas, acentos);
  - viñeta y grano (revisar los valores actuales);
  - *Depth of Field* suave de tipo *tilt-shift* (efecto maqueta), si encaja con la cámara;
  - aberración cromática (probablemente no, o muy poca).
  El agente apunta aquí los valores elegidos.
  *(2026-11-29: hecha. Capturas en `Saved/Screenshots/WindowsEditor/H26_*`. Elegido por el usuario y aplicado en `PP_Look`:)*
  - **Balance de blancos:** temperatura 6500 (neutra) y **tinte +0,15** (magenta).
  - ***Color Grading*:** **saturación global 1,1** (antes 0,95) y **ganancia de luces (1,06; 1,0; 0,9)**, luces algo cálidas. Se mantienen la gamma y la ganancia de sombras violeta.
  - ***Bloom*:** **intensidad 4 con umbral 1**: solo brillan las ventanas, el rayo del viento y los reflejos fuertes; el resto no cambia.
  - **Viñeta 0,45** (antes 0,55) y **grano 0,6** (antes 0,25).
  - ***Depth of Field* tipo maqueta:** distancia focal **1000** (el brazo de la cámara), **f/0,85**, ancho de sensor **200**. Ito nítido y la parte de arriba de la pantalla desenfocada. **Coste medido: ~0,33 ms de GPU** (pase `DOF`, ~4 % de un fotograma de ~8 ms en esa vista; 3 muestras con `ProfileGPU`). **Ojo:** el foco va fijo a 1000 cm; si cambia `CameraBoom.TargetArmLength` hay que cambiarlo también. También desenfoca la lluvia cercana a la cámara.
  - **Aberración cromática:** no (0).
  - **Probado jugando por el usuario el 2026-11-29: visto bueno.**
- [x] **Usuario:** **LUT pintado**: el agente saca una captura del juego con la tira de LUT neutra (256 × 16) pegada en una esquina. El usuario la corrige en Photoshop o Krita como una foto (curvas, equilibrio de color, o llevándola a la paleta de un cuadro suyo) y exporta solo la tira, sin redimensionar. *(2026-11-29: preparado por el agente en `ArtSource/LUT/`: `LUT_Captura.png` (captura de 1290 × 928 con el look aprobado y la tira neutra abajo a la derecha, en x 1018, y 896) y `LUT_Neutro.png` (la tira sola, de referencia). Formato de Unreal: 16 cuadros de 16 × 16; dentro de cada cuadro el rojo crece a la derecha y el verde hacia abajo, y el azul crece de un cuadro al siguiente. El usuario la retocó: `LUT_Captura_edit.png` y la tira `LUT_Ajustado.png`, que oscurece los medios tonos (gris 136 → ~116, un poco verde) y da algo más de contraste; el negro y el blanco no cambian)*
- [x] **Agente:** importar el LUT (`T_LUT_Look`: sin mipmaps, grupo *ColorLookupTable*, sin compresión) y ponerlo en *Color Grading LUT* de `PP_Look`, con la intensidad que elija el usuario. Comprobar que no se aplica dos veces con el *Color Grading* de la sesión anterior. *(2026-11-29: `/Game/Paraguas/Materials/T_LUT_Look` desde `ArtSource/LUT/LUT_Ajustado.png`: grupo *ColorLookupTable*, sin mipmaps, sin compresión (`TC_VectorDisplacementmap`), sRGB desactivado, como los LUT del motor (`/Engine/MapTemplates/lut/`), filtro bilineal y *Clamp*. En `PP_Look` con **intensidad 1,0** (elegida por el usuario entre 0, 0,5 y 1). **Comprobado:** aplicando la tira a mano a una captura sin LUT sale lo mismo que la captura con LUT de Unreal (error medio 1,7/255; el LUT cambia la imagen ~18/255), así que la orientación es correcta y no se aplica dos veces)*
- [x] **Agente (opcional, si el usuario lo quiere):** **filtro propio** en un Post Process Material (`M_PP_Canvas`): textura de lienzo o de un cuadro del usuario superpuesta a toda la pantalla (multiplicar u *overlay*, poca intensidad, con *boiling* a 12 fps como el resto) y/o un posterizado suave que reduzca la paleta. Orden en los *blendables*: `M_PickupOutline` encima, para que el contorno de los portadores no se ensucie. *(2026-11-29: **probado y descartado por el usuario**, «casi no lo noto». Se hizo `M_PP_Canvas`: material de postproceso en `BL_SceneColorAfterDOF` con prioridad −1, antes del contorno. Usaba el relieve de los `T_Paint_*_N` fijo en pantalla, iluminado en diagonal, multiplicando la imagen y con salto a 12 fps. Se probó con pared 0,15 y 0,35, pinceladas 0,3 y suelo 0,3: cambiaba la imagen 6–9/255 de media, pero las baldosas lo tapan. Material e instancia borrados. Sin posterizado)*
- [ ] **Agente (opcional, si el usuario lo quiere):** **postproceso que reacciona al juego**: oscurecer o desaturar un poco con la escalada de caos (capa estética de H20) y un pulso de viñeta en el aviso de ráfaga (D107), con parámetros en un MPC.
- [x] **Agente:** comprobar la legibilidad (acentos cálidos de §12.11: paraguas, portadores con su outline, meta, alcantarillas), que menús y HUD de H23 se vean igual, y medir el coste de GPU con el método de §9 (2026-11-28). *(2026-11-29)*
  - **GPU** (PIE congelado, visor 1290 × 928, `ProfileGPU`): con el look completo, 7,23 / 7,22 / 7,34 ms; sin `PP_Look`, 6,74 ms. Hubo otras dos muestras sin el volumen de 40–47 ms, descartadas: picos al desactivarlo de golpe. El look completo cuesta **~0,5 ms**, la mayor parte el desenfoque (0,33 ms). No se ha medido a 1920 × 1080.
  - **Legibilidad** (`H26_FIN_1–3`): el paraguas naranja, Ito, las alcantarillas y el contorno de los portadores se leen bien, también arriba con el desenfoque.
  - **Ojo, desenfoque cercano:** lo que queda muy cerca de la cámara sale como una mancha grande y borrosa: fachadas junto a Ito que no lo tapan (y por eso no se desvanecen) y copas de árbol altas. Se ve en `H26_FIN_1–2`, donde ocupan media pantalla. Si molesta jugando, se puede limitar el desenfoque de primer plano (`r.DOF.Kernel.MaxForegroundRadius`) sin tocar el de fondo. **Decidido por el usuario: limitarlo.** `Config/DefaultScalability.ini`, `[PostProcessQuality@3]` y `[PostProcessQuality@Cine]`: `r.DOF.Kernel.MaxForegroundRadius=0.012`, el valor del nivel alto del motor; antes 0,025 por la escalabilidad épica. El radio máximo del desenfoque cercano baja de ~32 a ~15 px en un visor de 1290 px. El de fondo (`MaxBackgroundRadius` 0,025) y el aspecto de arriba de la pantalla no cambian. **Sin comprobar con capturas:** en las tres pruebas (`H26_NEAR_*`) no había nada pegado a la cámara. **Probado por el usuario jugando el 2026-11-29: «está genial».**
  - **Menús y HUD:** no se pudieron capturar (con la ventana del editor sin foco, la captura del editor falla y `shot showui` captura el visor del editor). La UI se dibuja después del postproceso y no le afecta; solo cambia la ciudad que se ve detrás. Queda para el playtest del usuario.
- [ ] Playtest del usuario
- **Hecho cuando:** la exposición no cambia sola, la imagen final tiene la paleta que ha elegido el usuario (con su LUT), lo jugable sigue destacando, la UI se ve como antes y el coste de GPU está medido.

### H27 — Claridad: meta, power-ups y tutorial (pedido por el usuario el 2026-12-03, tras el playtest de otra gente)
> Lo que no entendieron los jugadores: dónde está la meta y qué son y cómo se usan los power-ups. Primero el tutorial (D125).
- [x] **Agente:** varias teclas para el power-up (D122): clic izquierdo, clic derecho, espacio y A/B/X/Y en el mando *(2026-12-03; el icono bajo la cajita sigue siendo Shift o el botón del mando hasta tener los dibujos)*
- [x] **Agente:** tutorial del primer power-up (D125), con placeholders hasta los dibujos del usuario *(2026-12-03; falta el pictograma de cada power-up)*
- [x] **Agente:** respuesta al pulsar sin power-up (D123): temblor, color, icono de vacío y sonido placeholder *(2026-12-03; cruz roja dibujada hasta el icono del usuario)*
- [x] **Agente:** cajita con movimiento mientras hay power-up (D126) *(2026-12-03)*
- [ ] **Usuario:** icono nuevo de la meta, icono de «vacío», pictogramas de los cinco power-ups y la fuente de los metros *(2026-12-03: entregados la bandera de la meta en 3 fotogramas, la cruz roja, las teclas (espacio, botón del mando y ratón, sin y con chispas) y las cifras 1–9 y «m» a mano; faltan el **0** y los pictogramas)*
- [x] **Agente:** indicador de la meta nuevo (D124, D126), separado del reloj *(2026-12-03, con la puerta del menú como placeholder)*
- [ ] **Agente:** cambiar los placeholders por los dibujos y la fuente del usuario cuando lleguen *(2026-12-03: bandera, cruz, teclas y cifras metidos y vistos en PIE; el 0 es un óvalo provisional y quedan los pictogramas)*
- [ ] Playtest del usuario y de otra gente
- **Hecho cuando:** alguien que no ha jugado encuentra la meta y usa su primer power-up sin que se lo expliquen.

### H28 — Mundo infinito con carga por manzanas (propuesto el 2026-12-03; sin confirmar)
> Cada manzana sale de sus coordenadas y una semilla; se crea al acercarse y se libera al alejarse (colisión, piezas, hierba, mobiliario). La meta puede ir a cualquier distancia y se quita la pared del borde (D111). Quita el límite de pasos de Blueprint de D109.
- [ ] **Agente:** preparar el proyecto mixto (D131): carpeta `Source/`, módulo de juego, compilación y cómo lo abre el compañero; comprobar que la build con `RunUAT` sigue funcionando
- [ ] **Agente:** revisar en el editor si los peatones usan navmesh, cómo se coloca la hierba y qué usa el panel de diseño (D64); proponer el diseño antes de rehacer `BP_CityGenerator` (en C++, D131)
- [ ] **Agente:** movimiento de los peatones a C++ (D131); medir el hilo de juego antes y después
- [ ] Ciudad y meta al azar en cada intento (D130); idea: manzanas diseñadas a mano que el generador mezcla

### H29 — Más caos: coches y torbellino (pedido por el usuario el 2026-12-03; después de H28)
- [ ] **Agente:** coches desde la mitad del tiempo, con aviso; si te atropellan, mueres y se reinicia el nivel (D128)
- [ ] **Agente:** torbellino que atrapa unos segundos y lanza en la tangente (D129)
- [ ] **Usuario:** malla del coche y aspecto del torbellino
- [ ] Playtest del usuario

### H30 — Choque de manos con el portador (pedido por el usuario el 2026-12-03; para más adelante)
- [ ] **Usuario:** animación de chocar la mano (prota y peatón) y pose de mano extendida
- [ ] **Agente:** manos que se extienden al acercarse, animación al entrar en rango y pequeño zoom de cámara (D127)

## 8. Decisiones confirmadas

| # | Fecha | Decisión |
|---|---|---|
| D1 | 2026-11-16 | UE 5.8, solo Blueprints, top-down *(desde H28, mixto con C++: D131)* |
| D2 | 2026-11-16 | Movimiento constante hacia la dirección apuntada; el paraguas apunta en la misma dirección |
| D3 | 2026-11-16 | Viento global único para todo el mapa |
| D4 | 2026-11-16 | Interacción de tipo **vela**: a favor acelera, de cara frena o empuja atrás, lateral desvía |
| D5 | 2026-11-16 | Control: **ratón (cursor) + stick de mando**, con velocidad de giro limitada |
| D6 | 2026-11-16 | Cambios de viento **aleatorios y sin aviso previo** (con transición corta) |
| D7 | 2026-11-16 | **Cerrar el paraguas queda para más adelante**, fuera de la mecánica básica |
| D8 | 2026-11-16 | Mapa abierto de prueba; el objetivo de partida se decidirá tras el playtest |
| D9 | 2026-11-16 | Control de versiones: git + Git LFS local (`.uasset`, `.umap` y binarios fuente en LFS), sin remoto por ahora |
| D10 | 2026-11-16 | El modelo de vela (§4.3) se aplica **asignando `Velocity`** al CharacterMovementComponent en cada Tick, con fricción y frenado a 0. Se revisará si da problemas con colisiones cuando haya obstáculos |
| D11 | 2026-11-16 | Tras el playtest de H5, la mecánica divierte. **Objetivo de partida:** llegar a la meta antes de que se acabe un tiempo límite |
| D12 | 2026-11-16 | **Ambientación:** gran ciudad moderna. Obstáculos: **edificios** (cubos de 5 a 10 veces el tamaño del jugador), **alcantarillas** en las que se puede caer, **peatones** arrastrados por el viento (empujan, no matan), **objetos voladores** que empujan con más o menos fuerza según su peso, y **mobiliario urbano fijo** (papeleras, buzones…) |
| D13 | 2026-11-16 | **Fallo:** caer en un peligro (alcantarilla) o agotar el tiempo **reinicia el nivel** |
| D14 | 2026-11-16 | **Estructura:** un único mapa grande |
| D15 | 2026-11-16 | **Edificios:** planta de 5 a 10 veces el ancho del jugador (≈ 340–680 uu de lado; la cápsula mide 68 uu) y **bajos, como un corte en sección**, para no tapar al jugador con la cámara |
| D16 | 2026-11-16 | Los edificios **no hacen de escudo** contra el viento; el viento sigue siendo global (D3). Se replantea si queda mal |
| D17 | 2026-11-16 | *(Sustituida por D111 el 2026-11-29)* **Bordes del mapa:** al llegar a un borde, el jugador aparece en el borde contrario (mapa envolvente) |
| D19 | 2026-11-17 | **Objetos voladores a la altura del jugador, con física:** no se rompen; rebotan contra edificios, mobiliario, peatones, el jugador y entre sí. Al golpear al jugador o a un peatón lo empujan según su peso y cambian de rumbo. Motivo: en el futuro habrá edificios grandes que la cámara atraviese con un shader, así que no pueden volar por encima de los tejados |
| D20 | 2026-11-17 | **Partidas de 3 a 5 minutos:** el mapa pasa de 10×10 a 36×36 manzanas (1152 m de lado, con el borde envolvente de D17) y `TimeLimit` a 220 s. Motivo: con 90 s el recorrido se quedaba corto, aunque el equilibrio entre llegar justo y no llegar estaba bien |
| D21 | 2026-11-17 | **Ráfagas en tres niveles:** en cada cambio de viento, 15 % flojas (100–180), 70 % normales (220–380) y 15 % fuertes (480–600). Las fuertes superan `BaseSpeed` y, de cara, te hacen retroceder. Flojas y fuertes tienen la misma probabilidad |
| D22 | 2026-11-17 | **Meta aleatoria en cada partida:** al empezar, la meta se coloca en una calle al azar a 500–560 m en línea recta de la salida, para obligar a rutas distintas. Se quitan las alcantarillas cercanas a la meta |
| D23 | 2026-11-17 | **Alcantarillas más peligrosas y peatones que caen:** agujero de radio 130 (antes 80) y caída a 100 uu del centro (antes 55). Los peatones también caen (misma animación) y reaparecen lejos, fuera de la vista. Para mantener la densidad en un mapa tan grande, los peatones ya no se reparten por todo el mapa: hay 120, siempre alrededor del jugador, y se recolocan al alejarse |
| D24 | 2026-11-17 | **Variedad de edificios** (amplía D15): plantas rectangulares; alturas más variadas (80–300, la mayoría bajas); por manzana, 8 % plazas vacías, 12 % un único edificio grande (60–95 % de la manzana, 240–400 de alto), 15 % dos bloques alargados y el resto celdas normales. Los edificios grandes superan el tamaño de D15 a petición del usuario |
| D25 | 2026-11-17 | **La caída en alcantarilla usa el tamaño del disco negro:** se cae si el centro del jugador o del peatón está dentro del disco visible (radio 130). Motivo: con una detección menor parecía que pasabas por encima sin caer |
| D26 | 2026-11-17 | **Cuarto objeto volador, el contenedor:** muy grande (unos 3,6 × 2,2 m, media calle de ancho), peso 10 (frente a 2/4/6), más lento que el viento (0,6) y raro (10 % de los objetos). Gira solo en horizontal |
| D27 | 2026-11-17 | **Power-up de tiempo:** suma 15 s al contador al instante y muestra «+15 s» junto al tiempo |
| D28 | 2026-11-17 | **Habilidad Shift Wind:** mientras se mantiene Shift o un gatillo, tiempo bala (el mundo va al 20 % y el jugador a velocidad normal). Al soltar, o a los 3 s reales, el viento cambia a la dirección del paraguas con una ráfaga de 600, que dura hasta el siguiente cambio normal. El contador también se ralentiza durante el tiempo bala. Solo se puede llevar una habilidad a la vez |
| D29 | 2026-11-17 | **Portadores:** 1 de cada 12 peatones lleva un power-up (mitad tiempo, mitad Shift Wind); se ve porque le brilla la cabeza (dorada o cian). Se coge al tocarlo. Si ya llevas Shift Wind, el peatón conserva la suya *(lo de que el peatón conserva su habilidad cambia con D99: la nueva sustituye a la que llevas)* |
| D30 | 2026-11-17 | **Power-ups como hito propio (H12)**, por delante del segundo playtest de H11 |
| D31 | 2026-11-17 | **Los objetos grandes serán árboles:** colocados de forma fija por el mapa, en vertical, que pueden salir volando (H13). Sustituyen al contenedor de D26 como objeto grande |
| D32 | 2026-11-17 | **Señales fijas** en la calle, como los árboles, que también pueden salir volando (H13) |
| D33 | 2026-11-17 | **Mobiliario arrancable:** si la ráfaga es muy fuerte, árboles, señales, papeleras y buzones pueden arrancarse del suelo y salir volando como el resto de objetos (H13; umbral y probabilidades por decidir) |
| D34 | 2026-11-17 | **El objeto volador «señal» actual pasa a ser una tapa de alcantarilla** (H13) |
| D35 | 2026-11-17 | **Los objetos grandes rebotan más** contra los edificios (H13) |
| D36 | 2026-11-17 | **Arranque solo con ráfagas fuertes** (D21, 480–600) **y con la de Shift Wind**. Probabilidad por objeto fijo cercano (~35 m), según el peso: papelera 40 %, buzón 25 %, señal 20 %, árbol 10 % |
| D37 | 2026-11-17 | **Lo arrancado deja un tocón o una base** pequeños y esquivables, y no vuelve en la partida |
| D38 | 2026-11-17 | **Colocación:** 1–2 árboles por lado de manzana en la acera; las plazas se llenan de árboles; una señal en una esquina de la mitad de los cruces. Copa de unos 3 m |
| D39 | 2026-11-17 | **Pesos al volar:** papelera 4, buzón 5, señal 6, árbol 10. El árbol sustituye al contenedor (D26 queda reemplazada) y sigue apareciendo también como volador espontáneo (10 %) |
| D40 | 2026-11-17 | **Rebote de los grandes:** restitución 1,0 solo contra edificios; contra lo demás, 0,7 como el resto |
| D41 | 2026-11-17 | **Tapa de alcantarilla** (sustituye a la señal voladora): peso 6; al aparecer, 50 % gira en horizontal como un disco y 50 % rueda de canto como una moneda |
| D42 | 2026-11-17 | **Mitad de árboles** (modifica D38, por rendimiento): en la acera, cada uno de los dos huecos por lado tiene un 37,5 % de árbol (0,75 por lado de media, antes 1–2); las plazas llevan 3×3 árboles en vez de 4×4. Quedan 5023 (antes 9660) |
| D18 | 2026-11-16 | **Indicador de meta en pantalla:** flecha en el borde que apunta a la meta cuando está fuera de pantalla, y marcador sobre ella cuando se ve; los dos con la distancia en metros. Apunta **en línea recta**, sin tener en cuenta el atajo por los bordes envolventes (cambio pedido por el usuario; interruptor `bMarkerUsesWrap` en `BP_HUD_Paraguas`, apagado) *(se sustituirá por el reloj de D94 cuando el usuario lo pida)* |
| D43 | 2026-11-17 | **Arte propio en Blender:** el usuario modela el protagonista, los peatones y el kit de edificios, y hace las texturas y los materiales. Los agentes montan materiales, AnimBP y Blueprints en Unreal |
| D44 | 2026-11-17 | **Animación con rig y capas procedurales:** un esqueleto propio con pocas animaciones hechas a mano (sobre todo el andar) y, encima, capas procedurales en el AnimBP que reaccionan al viento (inclinación, brazo del paraguas, temblor) |
| D45 | 2026-11-17 | **Peatones generados al azar:** por piezas intercambiables y/o colores al azar, lo que resulte más fácil. Propuesta en §12.7: mismo esqueleto que el protagonista |
| D46 | 2026-11-17 | **Plazo:** quedan unas 2 semanas de jam (desde el 2026-11-17) para el arte y el resto del pulido |
| D47 | 2026-11-17 | **Edificios altos que se desvanecen** (sustituye a la altura baja de D15 y D24; los tamaños en planta no cambian): los edificios actuales no son los definitivos. Serán altos, y cuando se interpongan entre la cámara y el jugador se desvanecen con un shader en vez de recortarse. Así lo había previsto D19. Rango de alturas por decidir (A5) |
| D48 | 2026-11-17 | **Kit de edificios por piezas**, con decals de normales para ventanas, puertas y otros detalles. Si no da tiempo, se queda en buenos materiales sin piezas (plan B de §12.8) |
| D49 | 2026-11-17 | **Los peatones no llevan paraguas:** van corriendo, tapándose la cabeza o sujetándose el sombrero |
| D50 | 2026-11-17 | **Estilo visual:** día muy lluvioso y de tormenta; paleta reducida y fría; ni iluminación ni materiales realistas, pero tampoco low poly del todo. Referencia: *Inside*, un poco más caricaturizado. Las texturas importan mucho, para que las cosas parezcan táctiles en un juego de físicas. Si encaja, se usan cuadros del usuario como textura (§12.11) |
| D51 | 2026-11-17 | **Alturas:** en general, edificios de 5 a 10 plantas, con algunos más bajos de 2 a 4 (concreta D47) |
| D53 | 2026-11-17 | *(Confirmada el 2026-11-20, ver D66)* **La lluvia sustituye a las rayas de viento de H4:** cae inclinada por el viento alrededor de la cámara y enseña su dirección. Se prueba con un interruptor para comparar (H18) |
| D54 | 2026-11-18 | **Personajes de una sola malla** (modifica D45 y la propuesta de piezas de §12.7): cada tipo de personaje es una malla con un rig y pesos automáticos de Blender. La variedad de peatones sale de color, escala de huesos y accesorios estáticos enganchados a sockets. Manos de bola (esferas emparentadas al hueso de la mano) |
| D55 | 2026-11-18 | **Prota más alto y delgado que los peatones**, con el mismo esqueleto (mismos huesos y nombres, otras proporciones). **Diseño:** chaqueta corta, manos de bola, paraguas sujeto en alto con el brazo extendido y **bufanda que ondea al viento** |
| D56 | 2026-11-18 | **Animaciones** (lista y prioridad en §12.5): peatones corriendo o andando con esfuerzo contra el viento, con poses de cabeza o sombrero; prota andando, con esfuerzo o corriendo según el viento, Shift Wind (cierra el paraguas, apunta y suelta la ráfaga), caída por la alcantarilla y victoria |
| D57 | 2026-11-18 | **Victoria:** el prota cierra el paraguas y entra andando en el edificio donde trabaja |
| D58 | 2026-11-18 | **Meta = puerta de un edificio** (modifica D22 y sustituye a `BP_Goal`): entrar en el área alrededor de la puerta cuenta como victoria. Sigue siendo aleatoria a 500–560 m |
| D59 | 2026-11-18 | *(Hay que probarlo)* **Tiempo bala más marcado** (modifica D28): durante Shift Wind el prota también se mueve más lento; solo el giro (`TurnRate`) se mantiene a velocidad normal |
| D60 | 2026-11-18 | *(Opcional, solo estético)* **Peatones que caen y resbalan:** por encima de cierta velocidad caen y resbalan por el suelo, y se levantan al frenar. No cambia su comportamiento ni su colisión |
| D61 | 2026-11-18 | **Escalada de caos con el tiempo** (H20; última feature grande, para cuando el arte esté implementado o en proceso): la partida se vuelve más difícil y caótica según avanza el temporizador. El rango de fuerza del viento se amplía, los cambios de ráfaga llegan cada menos tiempo, aparecen más objetos y también más pickups. El balance actual es el punto medio, a mitad del tiempo; después, más caótico. Cambio moderado; sensación de día de lluvia que se convierte en una locura de cosas volando y gente patinando. Las rampas concretas de H20 son una propuesta pendiente de playtest |
| D62 | 2026-11-20 | **Tres power-ups nuevos** (amplía D27–D29): **Quietos** (al cogerlo, peatones y objetos voladores se paran 3 s; el viento y el jugador no), **Empuje** (habilidad que se lanza con Shift, como Shift Wind; aparta los objetos móviles en unos 10 m, por probar) y **Ligero** (al cogerlo, 5 s con la mitad de peso: el viento y los empujones le afectan el doble). **Solo se lleva una habilidad de activación a la vez**, como en Mario Kart; cada una con su color en el HUD |
| D63 | 2026-11-20 | **Reparto de portadores:** los cinco tipos (tiempo, Shift Wind, Quietos, Empuje, Ligero) al 20 % y más portadores, 1 de cada 8 (antes 1 de cada 12), para que los de antes no salgan menos |
| D64 | 2026-11-20 | **Herramienta de diseño de nivel sin agente:** un compañero trabaja desde su ordenador. Panel de parámetros (Editor Utility Widget) que regenera la ciudad en el editor: distribución y tamaño de edificios y mobiliario (árboles, señales, buzones y papeleras), tiempo de la cuenta atrás y distancia de la meta. No hay colocación pieza a pieza |
| D65 | 2026-11-20 | **Cerrar el paraguas es Shift Wind** (resuelve D7): no hay acción aparte. Mientras mantienes Shift Wind, el prota cierra el paraguas y apunta; al soltar lo vuelve a abrir con la ráfaga. Visualmente, con la shape key `Closed` de `SK_Umbrella` y la animación de Shift Wind (§12.5) |
| D66 | 2026-11-20 | **Lluvia casi horizontal** (concreta D53, H18): las gotas se arrastran con el viento casi en horizontal, siempre a la misma velocidad (`RainHorizontalSpeed`); solo se lee la dirección del viento, no su fuerza. Con salpicaduras en el suelo y fundido por edad. Se descartan la lluvia vertical (por la perspectiva, las gotas parecen converger en un punto) y la que cae en el plano de la cámara (con viento norte solo cae más lenta) |
| D67 | 2026-11-20 | **Ciclos de piernas compartidos entre prota y peatones** (modifica D56 y la tabla de §12.5): `A_Walk` (viento de lado o flojo; con viento de cara, la inclinación procedural de §12.6 hace de esfuerzo) y `A_Run` (a favor), animados una vez sobre el cuerpo del peatón y usados por los dos gracias a `SKEL_Human` con retargeting de traslación. Encima, poses de torso propias: `A_HoldUmbrella` (prota), `A_CoverHead` y `A_HoldHat` (peatones). `A_Brace` (que sustituye a `A_Struggle`) solo si en el juego la inclinación no basta |
| D68 | 2026-11-21 | **Detalles de la escalada de caos** (concreta D61, H20): la ráfaga de Shift Wind sube con el caos (600 → 600 → 720) para igualar al final a la fuerte más alta; portadores de power-up 0,10 → 0,125 → 0,16 (la rampa del GDD era anterior a D63); la lluvia se vuelve más densa y más rápida con el caos. El resto de la capa estética (ondeo, sonido, cámara, luz, truenos) queda para más adelante |
| D69 | 2026-11-21 | **Alcantarillas un 20 % más pequeñas y tapas del mismo tamaño** (pedido por el usuario al ver los personajes en el juego): `ManholeRadius` 130 → 104, que sigue siendo el radio de caída (D25), así que caer es algo más difícil. La tapa voladora (tipo 2) pasa a Ø 208 (escala 2,08) con colisión de radio 85 (con 104 se clavaba en el suelo: los voladores van a `DebrisHeight` 90). **Papeleras un 20 % más pequeñas** (`BinScale` 1,5 → 1,2). El resto de tamaños de §12.8, confirmados por el usuario |
| D70 | 2026-11-21 | **Andar de lado por el viento, primero procedural:** cuando el viento desvía el movimiento respecto a donde mira el personaje, la cadera y las piernas giran hacia el movimiento real (hasta 70°) y el torso se contragira para seguir mirando al frente, con el mismo `A_Walk`. Si el viento le lleva hacia atrás, el ciclo va al revés. Un ciclo de *strafe* (de un lado, con el otro en espejo, compartido como D67) solo si en el juego no basta |
| D71 | 2026-11-21 | **Protagonista con colores planos** (H15): sin textura pintada; un material por zona (chaqueta, piel, bufanda…) o color de vértice. El prota no usa la máscara RGB de `M_Character` (§12.4), que queda para los peatones (H17). Se modela en `ArtSource/Hero.blend` sobre la armature de `SK_TestHero` (`HeroRig`), paso a paso con el agente como en H14 |
| D72 | 2026-11-21 | **Primero el cuerpo base del peatón, y el prota sale de él** (propuesto por el usuario, reordena H15 y H17): el cuerpo base del peatón, sus pesos y los ciclos de piernas compartidos (D67) se hacen al principio de H15. El prota es una copia del base ajustada a las proporciones de `HeroRig` (D55), con la misma topología, y piezas aparte (chaqueta, bufanda, orejas, nariz) con pesos copiados del base. Así las piernas se animan sobre la malla final y los errores salen en el personaje menos importante |
| D73 | 2026-11-21 | **`A_Walk` con esfuerzo y `A_Run` con viento a favor** (concreta D67; elección del usuario tras ver su `A_Walk`): `A_Walk` es el andar inclinado y con los brazos encogidos, y se usa con viento de cara y de lado. Con viento a favor, `A_Run`. No hace falta `A_Brace`. Inclinación procedural (§12.6, capa 3): de lado, contra el viento como ahora (hasta 12°); de cara, solo unos 5° extra sobre la de la animación |
| D74 | 2026-11-22 | **Cámara un 20 % más cerca** (pedido por el usuario tras ver los modelos nuevos a escala): `CameraBoom.TargetArmLength` 1400 → 1120 uu, mismo ángulo (−60°) y FOV. Se ve menos ciudad alrededor, así que hay algo menos de tiempo para reaccionar; se valora en el playtest |
| D75 | 2026-11-22 | **Bufanda que se mueve con el viento** (elección del usuario: la tira rígida rompía la inmersión): cinco huesos `scarf_01–05` colgando de `neck_01`, movidos por una cadena procedural en `ABP_Human` (solo en el prota) que sigue al viento, cae un poco, se queda atrás al moverse, ondea y no se mete en el cuerpo. El intento con física (RigidBody) se descartó: la cadena colapsaba dentro del cuello. **Maletín agarrado:** va fijo en la mano izquierda con una pose de brazo animada a mano, `A_HoldBriefcase` (como `A_HoldUmbrella`); el intento de giro por código se descarta |
| D79 | 2026-11-23 | **Shift Wind con una sola pose** (propuesta del usuario; sustituye `A_ShiftAim` + `A_ShiftRelease` de §12.5): mientras se mantiene Shift, el prota apunta hacia delante con el paraguas cerrado como si fuera una varita mágica (`A_ShiftAim`, un fotograma). Al soltar, vuelve rápido a la pose normal, y esa vuelta hace de «lanzamiento». Durante Shift el paraguas sigue a la mano en vez de su rotación calculada |
| D80 | 2026-11-24 | **Desvanecido del edificio entero** (elección del usuario, concreta D47 y sustituye al cilindro alrededor de la línea cámara → jugador de §12.8, porque los obstáculos y los peatones también tienen que verse): cada edificio que tapa cualquier punto del suelo en un cuadrado de unos 10 m alrededor del punto al que mira la cámara se desvanece entero con dither (queda un rastro tenue, `FadedOpacity` 0,15, valor provisional para el playtest) en 0,3 s, y vuelve igual cuando deja de tapar. Las sombras no se desvanecen. **Pie del edificio** (pedido por el usuario, para que no resulte raro chocar con algo invisible): debajo de cada edificio hay un zócalo sólido de 1 m con techo, que se ve cuando el edificio se desvanece. **Alturas** (concreta D51, reparto elegido por el usuario): por plantas enteras de 3 m; en celdas y bloques alargados, el 75 % de 5 a 10 plantas y el 25 % de 2 a 4; los edificios grandes de manzana, de 6 a 10 |
| D52 | 2026-11-17 | **Dirección de arte del usuario:** el usuario decide y desarrolla el apartado artístico. Los agentes ayudan en lo técnico y sugieren formas más fáciles u óptimas de hacerlo, sin tomar decisiones estéticas por su cuenta |
| D76 | 2026-11-22 | **Menús sobre el juego en marcha** (H23): título, menú principal, opciones de volumen, pausa y pantallas de victoria y derrota se ven sobre el nivel con la misma cámara de juego, con peatones y lluvia pero sin prota ni viento hasta empezar. Textos en inglés. Navegables con ratón, teclado y mando («Press any button» con mando). Pausa: Resume, Restart, Options, Main menu. Derrota cuando se acaba el tiempo con «You're late!»; victoria con el tiempo sobrante. Al pulsar Play, secuencia de inicio («Your shift starts in…»), timer al HUD, indicador de meta parpadeando, el prota entra por el borde y empieza el viento *(los textos, las pantallas de victoria y derrota y la secuencia de inicio cambian con D97–D100)* |
| D77 | 2026-11-22 | **Ráfagas en los menús de inicio** (H23): al pulsar un botón o cambiar de menú (no al pasar por encima), una ráfaga corta empuja a los peatones. Solo antes de la partida; no en pausa ni en las pantallas finales |
| D78 | 2026-11-22 | **Reinicio recargando el nivel** (H23, concreta D13): con fundido a negro; un flag en el GameInstance decide si tras la recarga sale el título, el menú principal o directamente la secuencia de inicio. Caer por una alcantarilla reinicia como Play again (directo a la secuencia de inicio) |
| D81 | 2026-11-24 | **Personajes más cartoon** (H25, elección del usuario): el prota y los peatones se remodelan con más personalidad y otras proporciones; los peatones son los que más cambian. Siguen siendo simples y low poly, con **los mismos huesos y nombres de `SKEL_Human`** y sin huesos nuevos. En Blender se mueven las articulaciones en Edit Mode **sin cambiar el *roll*** de los huesos, y se vuelven a pesar las mallas (con Data Transfer desde las actuales como punto de partida). Las animaciones se reutilizan; si alguna no encaja con las proporciones nuevas, el usuario la vuelve a animar (sobre todo las de peatones). Las cápsulas de colisión no cambian |
| D82 | 2026-11-24 | **Coger el viento de espaldas** (H25, elección del usuario): con una ráfaga fuerte (≥ `GustStrongMin`) y el viento casi por la espalda (ángulo pequeño, unos 25°, provisional), el prota pasa a una animación propia que hace el usuario (paraguas tirando hacia delante y arriba, cuerpo estirado) y **la malla se eleva un poco del suelo**, sin mover la cápsula. **Solo visual: sin extra de velocidad.** Entra y sale con umbrales distintos para que no parpadee. Con ráfagas flojas o normales sigue lo de ahora (`A_Run` y la capa 4 de §12.6) |
| D83 | 2026-11-24 | **Look de personajes y mundo** (H25, elección del usuario; modifica D71): **la ropa de los personajes se dibuja plana, sin sombreado, con una textura de ruido animada a saltos (*boiling*, como en *Ape Out*)**; las manos y la cabeza van iluminadas, y se prueba cómo queda la mezcla antes de aplicarlo a todos. **El mundo sí va iluminado:** texturas y colores de los cuadros del usuario, normales sacadas de fotos de los cuadros, y aspecto mojado (rugosidad baja, charcos, luces que se reflejen) aunque el día sea nublado (§12.11). Materiales no realistas, pero táctiles |
| D84 | 2026-11-24 | **Kit de edificios por piezas con módulo fijo** (H25, elección del usuario; concreta D48 y sustituye las ventanas como decals de normales): esquinas, muros con ventana, muros lisos y, en planta baja, muros con puerta (y escaparates), además de cornisa y techo. `BP_CityGenerator` redondea los lados de los edificios a múltiplos del módulo (**200 cm**, elegido por el usuario para no cargar el rendimiento con más instancias) para que las piezas no se estiren; las alturas ya van por plantas de 300 (D80). La colisión sigue siendo la caja actual. El desvanecido (D80) se adapta para que actúe sobre todas las piezas de un edificio. **La puerta de la meta** (D58) es una variante del muro con puerta |
| D85 | 2026-11-24 | **Edificios brutalistas cartoon y paleta más colorida** (H25, elección del usuario; modifica la «paleta reducida y fría» de D50 y concreta D84): edificios de hormigón brutalista con un aire cartoon, **aristas algo deformadas** y **ventanas de distintos tamaños y formas**, no en cuadrícula (referencia: foto de maqueta brutalista que pasó el usuario). **Suelo y edificios** en tonos claros de azul, verde y amarillo. **Efectos atmosféricos** (niebla, lluvia, luz) en azul, violeta y verde. El juego es colorido y bonito sin perder el día lluvioso. **Los peatones son lo más oscuro** y **el prota destaca con colores propios** |
| D86 | 2026-11-25 | **Kit en el generador por manzanas y desvanecido en GPU** (H25, propuesta del agente aceptada por el usuario; concreta D84 y modifica D80). La ciudad tiene unos 7–8 mil edificios: montar todas las piezas serían más de un millón de instancias. Por eso: (1) **las cajas actuales siguen, invisibles**, para la colisión, la meta y lo demás, con los lados redondeados a módulos de 200; (2) **las piezas solo se montan en las manzanas alrededor del jugador** (unas 5×5), en «ranuras» que se reutilizan al moverse, de forma determinista y repartiendo el trabajo en varios fotogramas; (3) **el desvanecido lo calcula el material**: cada pieza lleva los datos de su edificio (posición, tamaño, altura y color) y el generador solo publica el punto al que mira la cámara. Misma regla de D80, pero **gradual con la distancia** en vez de animado en 0,3 s, y con una **trama de puntos fija en pantalla (halftone)** en vez del dither temporal, que se emborronaba al moverse (`MPC_Buildings.DotSize`). El pie del edificio (por debajo de `FadeBaseHeight`) no se desvanece y hace de zócalo |
| D87 | 2026-11-25 | **Tapa de alcantarilla con la cara pintada** (H25, elección del usuario): la tapa voladora (D34) lleva en sus dos caras planas el cuadro del usuario de una cara redonda (`T_Paint_Manhole_BC/_N`). **El agujero sigue siendo un disco negro** sin reflejos (D25, D69), para que se lea como peligro. Los trazos del fondo del cuadro quedan disponibles por si hacen falta en otro sitio |
| D88 | 2026-11-25 | **Diseño de personajes** (H25, concepts del usuario en `ArtSource/Reference/Characters/`; concreta D81 y sustituye a los peatones del boceto anterior de §12.5 y §12.7). **Prota, Ito** (`ArtSource/Ito.blend`): cabeza de estrella naranja con gafas redondas y cejas, bufanda rosa, chaleco acolchado a rayas, mangas largas celestes, manoplas naranjas y piernas largas azul marino. **Peatones, Workers** (`ArtSource/Worker.blend`): hombres de traje con **dos cuerpos** (ancho de hombros cuadrados, `Body_Wide`, y estrecho acampanado, `Body_Flared`) y **cinco cabezas** (sombrero con antifaz, sombrero con cara y orejas caídas, calva de ojos grandes y nariz, gafas asomando por el cuello alto, orejas de conejo). **Altura de los Workers: 145 cm con sombrero** frente a los 180 cm de Ito (hasta la punta de la estrella), entre la proporción del concept (unos 130 cm) y la anterior (160 cm); elección del usuario del 2026-11-26. **El sombrero lleva el color del traje** (elección del usuario del 2026-11-26). **La corbata se pone o no.** **Tres colores para el traje y tres para cada cabeza.** Cuerpo, cabeza, corbata y colores **se sortean** en cada peatón. El usuario modela y el agente prepara las referencias, revisa, pesa y exporta |
| D89 | 2026-11-26 | **La bufanda de Ito gira entera alrededor del cuello** (H25, elección del usuario; concreta D75 para el diseño nuevo de D88): en reposo, la cola cuelga por delante como en el concept; con viento, **el nudo y la cola dan la vuelta al cuello hasta quedar a favor del viento** (con viento de cara, la cola pasa a la espalda) y desde ahí ondea con la cadena procedural de D75. Sin huesos nuevos: `scarf_01` pasa a ser una palanca desde el centro del cuello hasta el nudo y gira en torno al cuello, y `scarf_02–05` forman la cola. **Maletín:** se reutiliza `SM_Briefcase` en la mano izquierda con `A_HoldBriefcase` (D75), aunque el concept no lo lleve |
| D90 | 2026-11-27 | **Hierba alta en 3D que se mueve con el viento** (H25, elección del usuario; concreta lo que §9 dejaba «para cuando el look pase a `L_City`»): matas en las **juntas de las baldosas**, en los **huecos de losas que faltan**, a **parches en la calzada** y en las **plazas**. **Las plazas pasan a ser de césped entero**, sin baldosas ni adoquín (cambia la parte de D24 y D38/D42 que las llenaba de baldosas y de 3×3 árboles), con **un número de árboles al azar**. La hierba **comparte la lectura del viento con la lluvia** (dirección y fuerza), así que la lluvia ya no tiene que llevar todo el peso. Técnica propuesta por el agente: **matas modeladas y opacas** (3–4 modelos de 6–12 hojas, 30–60 triángulos; mejor que siluetas con transparencia), en un **campo fijo de instancias que sigue a la cámara**. Cada mata evalúa en la GPU **el mismo cálculo de zonas y baldosas que el suelo** y se encoge donde no toca hierba; el viento la dobla con `MPC_Wind`, a saltos de 12 fps |
| D91 | 2026-11-27 | **Hierba densa y de movimiento fluido, al estilo de *Breath of the Wild*** (H25, elección del usuario; cambia D90): el viento mueve la hierba **de forma continua, sin saltos**, con **ráfagas que recorren el campo como olas** en la dirección del viento. Donde hay hierba de verdad (plazas, parches de calzada y huecos de losa) forma **una alfombra tupida**; en las juntas de las aceras siguen las matas sueltas. **La hierba se aparta alrededor del prota** al pasar (los peatones, de momento no) |
| D92 | 2026-11-27 | **La cámara se adelanta hacia donde vas** (pedido por el usuario: al ir hacia abajo el prota quedaba pegado al borde inferior). Al moverte **hacia abajo o hacia los lados**, la cámara se desplaza para que el prota quede **a un tercio del borde del que viene** y se vean **dos tercios de pantalla por delante**. Hacia arriba no se desplaza: la inclinación ya deja ver lo de delante. Sigue la dirección que elige el jugador (`TargetDir`), no la velocidad, para que el viento no la haga bailar; la transición es suave |
| D93 | 2026-11-27 | **Volando no se cae en las alcantarillas** (pedido por el usuario; amplía D82): mientras Ito está cogiendo el viento (`A_CatchWind`), pasa por encima de las alcantarillas abiertas sin caer. Cuenta como volando desde que entra en el estado (`bCatch`) hasta que la mezcla baja de la mitad (`CatchAlpha` < 0,5) |
| D94 | 2026-11-27 | **Indicador de meta con reloj pintado** (pieza del usuario en `ArtSource/Paintings/Reference/UI/UI_Cursors_GoalClock.jpg`; cambia D18 cuando se implemente): un **reloj octogonal** y una **flecha con contorno azul** (el azul es intencionado). Van en **dos capas**: la flecha debajo, **girando alrededor del centro del reloj** para apuntar a la meta, con su parte delgada escondida detrás del reloj; el reloj encima, que **se mueve pero no gira**. Fuera de pantalla, el reloj va por el borde como la flecha de D18; **cuando la meta se ve, el reloj se queda encima de ella**. **La distancia va debajo del reloj con los números pintados de D96, sin «m»** |
| D95 | 2026-11-27 | **Cursores pintados** (piezas del usuario en `UI_Cursors_GoalClock.jpg`): **mano** para los menús; **con mando, la mano salta a la opción que tiene el foco**. Al hacer clic (en una opción o en cualquier sitio) aparecen las **rayitas de pulsado** alrededor del dedo. **Flecha amarilla** para la partida: el cursor que marca **hacia dónde apunta el personaje**. **Con mando, en partida no hay cursor.** Implementación propuesta por el agente: cursores por software (widget), con el punto activo en la punta de la flecha y en la yema del dedo **Concretado (2026-11-28):** en los menús, cualquier cursor es la mano; la flecha amarilla solo en partida |
| D96 | 2026-11-27 | **Números pintados para el contador** (piezas del usuario en `ArtSource/Paintings/Reference/UI/UI_Digits.jpg`): cifras **0–9 y dos puntos** de cera con contorno negro, cada una de su color. Se usan en el **temporizador** (`m:ss`) y en la **distancia del reloj de meta** (D94). Cada cifra se centra en una **casilla de ancho fijo** para que el número no baile al cambiar (propuesta del agente) |
| D97 | 2026-11-27 | **Juego sin palabras** (elección del usuario; cambia «textos en inglés» de D76): ni menús ni HUD llevan texto; todo son **iconos pintados** y las cifras de D96. **Título:** el logo pintado (es el nombre, cuenta como imagen) y debajo el **icono de la tecla Shift latiendo** (o un botón de mando si hay uno conectado). **Menú principal:** jugar (play), opciones (engranaje) y salir (puerta). **Opciones:** slider general (altavoz, confirmado por el usuario), de música (nota musical) y de efectos (explosión). **Pausa:** seguir (play), reiniciar (repetir), opciones (engranaje) y menú principal (casa). **Atrás** en opciones: flecha curva |
| D98 | 2026-11-27 | **Secuencia de inicio con el reloj** (elección del usuario; sustituye a la de D76/H23 con «Your shift starts in…»): **pantalla negra con *boiling* de líneas azul y verde oscuro**; en el centro, **el reloj de meta (D94) vibrando**. El reloj **escupe el timer hacia arriba hasta su sitio, ya en marcha**, mientras la pantalla sigue negra (**el tiempo empieza a contar antes de ver el juego**). Después **se abre un círculo desde el reloj** que revela el juego (el iris de la victoria al revés). El reloj **se encoge y viaja a su sitio** (borde de pantalla o encima de la meta) y, al llegar, **sale la flecha azul desde dentro**. Después **el prota entra por el borde** y recibe el control al acabar. **El timer cuenta durante toda la animación a propósito, para meter urgencia**; para compensar, el tiempo de partida suma esos segundos (`TimeLimit` + duración de la secuencia, calculado o como parámetro `IntroTimeBonus` en `DA_GameTuning`) |
| D99 | 2026-11-27 | **Power-ups sin nombre** (elección del usuario; cambia D29 y los textos de D62): **iconos sin nombre**, el jugador descubre qué hace cada uno. Las habilidades que se guardan (Shift Wind, Empuje) van en una **cajita blanca debajo del timer**, como en Mario Kart, y **la nueva sustituye a la que llevas**. Las que actúan al cogerlas: **Quietos y Ligero** muestran su icono junto a la cajita con **un círculo que se vacía** mientras duran; el **tiempo** saca un **«+15» con las cifras pintadas que salta al timer** (hacen falta **«+»**, y **«s»** si se quiere el segundo) **Cambio del usuario (2026-11-28):** la barra de colores de la cajita sustituye al círculo; **Quietos y Ligero no llevan caja**: solo su icono junto a la cajita, que **pierde opacidad** según se acaba |
| D100 | 2026-11-27 | **Finales sin texto** (elección del usuario; cambia H23): **victoria**: suena la victoria, se cierra el iris hacia la puerta de la meta y sale el **reloj con el tiempo sobrante en cifras pintadas**, con los iconos **repetir** y **casa** debajo. **Derrota por tiempo**: se cierra el iris hacia el prota, el **reloj aparece en el centro marcando 0:00 y vibra como un despertador**, suena la derrota y salen **repetir** y **casa** |
| D102 | 2026-11-28 | **Pack de iconos digital del usuario** (concreta D94–D100; láminas en `ArtSource/Paintings/Reference/UI/`): **contorno negro en 3 fotogramas** (`UI_Icons_Line_F1–F3`) y **relleno blanco o de color en uno fijo** (`UI_Icons_Fill`); **fondo negro de la secuencia de inicio en 4 fotogramas** (`UI_BoilBG_F1–F4`). La UI «hierve» como la ropa; **velocidad por probar, 4 o 6 fps** (parámetro). Asignación: **paraguas cerrado amarillo = Shift Wind**, **pluma = Ligero**, **cara roja enfadada = Empuje**, **mano amarilla = Quietos**, **cronómetro con cara = tiempo**. **Slider = boca**: cerrada es el carril vacío, abierta con dientes es el lleno, y **la cremallera es el asa**. El cuadrado negro con hueco redondo es el **borde del iris**. **El título se arranca con cualquier tecla o botón**, no solo con Shift (cambia D97); el logo se añade cuando el usuario lo decida |
| D101 | 2026-11-27 | **La hierba la coloca el generador de la ciudad** (elección del usuario tras quitar el campo que seguía a la cámara; sustituye la técnica de D90/D91, que siguen como objetivo de aspecto): **las plazas se llenan de césped** con **unas pocas calvas grandes** (1–3 por plaza); en la **calzada** salen **montones compactos con algunas matas sueltas alrededor** y matas desperdigadas; también en el **borde entre calzada y acera** y en los **huecos entre adoquines**. Técnica: **parches prefabricados** con las matas del usuario (alfombra de 2 × 2 m y montón de ~80 cm) para que haya pocas piezas, y matas sueltas de una en una. Hierba quieta de momento; viento y rendimiento, en pasos siguientes |
| D103 | 2026-11-28 | **Ráfaga visible al cambiar el viento** (pedido por el usuario, para que se vea hacia dónde sopla el viento nuevo): cuando el viento cambia, **una franja de viento fuerte cruza la hierba en la nueva dirección**, como una ola grande que nace a barlovento de Ito, pasa por debajo y se pierde al otro lado en unos 2–3 s. Solo en los cambios de viento; el resto del tiempo, las olas normales de D91 |
| D104 | 2026-11-28 | **Rayas de viento en ráfaga al cambiar el viento** (pedido por el usuario; refuerza D103 y §6): en cada cambio de viento, **una sola ráfaga de rayas alargadas de colores (rosa, celeste y amarillo, los de la lluvia) cruza la pantalla de lado a lado en la dirección nueva** en ~1,5 s y se apaga. No hay rayas el resto del tiempo |
| D105 | 2026-11-28 | **Portadores con outline en vez de esfera** (pedido por el usuario; cambia D29): se quita la esfera brillante de la cabeza. El portador lleva un **contorno brillante solo de la silueta exterior** (no cada borde de la malla) que **cambia rosa → celeste → amarillo a 12 fps**, **todos los portadores sincronizados**, y **se ve a través de edificios y obstáculos**. El color **no dice qué power-up lleva**: el jugador lo descubre al cogerlo |
| D106 | 2026-11-28 | **Alcantarilla como pozo falso** (elección del usuario; concreta D25, D69 y D87): el agujero sigue siendo el disco plano de radio 104, pero su material dibuja **un tubo que baja** (paralaje según la cámara, *interior mapping* de un cilindro): **ladrillos en el morado de la paleta del suelo** que se oscurecen con la profundidad hasta **negro en el fondo**. **Sin escalera** (se probaron peldaños y el usuario los quitó). El contorno sigue siendo el radio de caída y el centro se sigue leyendo como negro, sin reflejos |
| D107 | 2026-11-28 | **Las rayas avisan del cambio de viento** (pedido por el usuario; cambia el «sin aviso» de §6 y concreta D104): en los cambios aleatorios, **las rayas salen ~1 s antes** y **todo el cambio llega cuando cruzan la mitad de la pantalla** (por Ito): la fuerza del viento nuevo, el sonido, el temblor de cámara y la ola de la hierba (D103). El Shift Wind del jugador sigue siendo instantáneo y sin rayas |
| D108 | 2026-11-29 | **Colores del mobiliario y los voladores** (elección del usuario): **varias zonas de color por objeto** (p. ej. cuerpo y tapa de la papelera, poste y placa de la señal). Cada zona es un material propio en Blender y tiene su color en Unreal, **sobre la textura pintada y el mojado de `M_LT_Prop`**, como el resto de la ciudad (no colores planos). **Los colores concretos los da el usuario** |
| D109 | 2026-11-29 | **Meta a 750–850 m en línea recta y tiempo ajustado** (elección del usuario; cambia D22): la meta se coloca a esa distancia **sin dar la vuelta por los bordes**, y el reloj marca la distancia y la dirección reales. La tensión de llegar justo sale de `TimeLimit` (210 s provisional), no de alejar la meta. **Mapa más grande con carga por manzanas cercanas:** se quiere, pero queda para más adelante (rehacer `BP_CityGenerator`; con 78 manzanas el generador actual pasa el límite de 1 000 000 de pasos de Blueprint) |
| D110 | 2026-11-29 | **Meta = puerta del kit iluminada** (pedido por el usuario; concreta D58): la puerta es `SM_Bld_Ground_Door`, **ocupa su propio módulo del kit** en la fachada (el generador no pone la pieza que había), con el **interior encendido** y **destellos** que suben, los dos con los colores y el ritmo del contorno de los portadores (rosa → celeste → amarillo a 12 fps, D105). La puerta lleva también ese **contorno** (se ve a través de los edificios). Se quitan el poste y la plataforma provisionales |
| D113 | 2026-11-29 | *(Sustituida por D114 el mismo día.)* **Música con los 12 stems del compañero** (pedido por el usuario): 115 BPM, 4/4, 16 compases. **`AMB` suena siempre** de base; el resto entra y sale al azar cada 4 compases. El máximo de pistas a la vez crece con el tiempo de partida y **al 50 % ya pueden sonar todas**; no se van sumando sin más: el número sube y baja al azar (±2 por cambio, con un empujón hacia arriba antes del 50 %) y desde el 50 % entra y sale al azar. **`KICK_BASS_01` y `KICK_BASS_02` nunca suenan a la vez** (como mucho 11 pistas). En menús y finales, `AMB` + una pista al azar. Sustituye a la propuesta de «capa base y capas que se suman» de H24 |
| D114 | 2026-11-29 | **Música por bloques** (pedido por el usuario; sustituye a D113): trozos completos del tema que se encadenan sin corte en el cambio de compás. **Bloque 0** en el menú principal (se repite); al pulsar Play sigue hasta acabar y entra el **bloque 1**; después, **al azar entre el 2 y el 7, sin repetir el mismo seguido** (2026-11-30: los dos primeros tras el 1 salen solo del 3, el 5 o el 7, sin repetir). Los bloques pueden durar distinto, siempre en compases enteros al mismo BPM (ahora 115: el 0, 8 compases; del 1 al 7, 16). **Al reiniciar** (Play again, Restart, alcantarilla) se empieza en el bloque 1. Se quitan las capas y el caos deja de afectar a la música |
| D116 | 2026-11-29 | **Shift Wind se oye y se siente** (pedido por el usuario): mientras dura el tiempo bala, **todos los efectos de sonido van más graves y con filtro**; la música solo con filtro y algo más baja, sin cambiar el tono, para no romper el ritmo; al soltar, la cámara **tiembla en la dirección de la ráfaga** |
| D131 | 2026-12-03 | **Proyecto mixto Blueprints + C++ desde H28** (propuesta del agente aceptada por el usuario; cambia D1): **solo lo pesado pasa a C++**: el generador de la ciudad (que se rehace para el mundo infinito) y el movimiento de los peatones, como clases base o funciones que los Blueprints heredan o llaman. **El resto sigue en Blueprints**, y H27 se hace en Blueprints. Hace falta Visual Studio 2022 con C++; al empezar H28 se decide cómo trabaja el compañero (compilar él o binarios en el repositorio) |
| D130 | 2026-12-03 | **Prioridad post-jam: primero arreglar lo que hay, después añadir** (dicho por el usuario): H27 va antes que H28–H30. **La ciudad y la meta siguen saliendo al azar en cada intento**; idea para más adelante: **manzanas diseñadas a mano** que el generador mezcla con las aleatorias. Coche y torbellino se diseñan cuando toque |
| D129 | 2026-12-03 | **Torbellino** (elección del usuario entre las propuestas del agente; segundo elemento de caos): un torbellino que se mueve por la ciudad; si te pilla, **te atrapa unos segundos** dando vueltas y **te lanza en la tangente** del punto del giro en el que estés, según cómo te haya pillado. Cuándo aparece, cuántos hay y cómo se mueve: se diseña cuando toque |
| D128 | 2026-12-03 | **Coches a partir de la mitad del tiempo** (pedido por el usuario): empiezan a aparecer a mitad de la partida y circulan por las calzadas. **Si te atropellan, mueres y se reinicia el nivel.** Avisan antes de llegar (propuesta del agente: claxon y faros por delante) para que se puedan leer |
| D127 | 2026-12-03 | **Choque de manos con el portador** (pedido por el usuario; **para más adelante**, después del tutorial de D125): al acercarte a un peatón con power-up, **las manos de los dos ya se extienden**; al entrar en rango se reproduce la **animación de chocar la mano** (la anima el usuario) con un **pequeño zoom** de cámara para que se vea si encaja. La palmada es el sonido de coger que ya existe |
| D126 | 2026-12-03 | **HUD con movimiento** (pedido por el usuario): la **cajita llama la atención mientras tiene un power-up** (rebote al llegar, contorno con los colores de los portadores y sacudida cada pocos segundos; detalle propuesto por el agente) y el **indicador de la meta** también se mueve (latido y más grande al acercarse) |
| D125 | 2026-12-03 | **Tutorial visual del power-up la primera vez que se coge uno** (pedido por el usuario; **prioridad** sobre el choque de manos): sin palabras. Propuesta del agente: cámara lenta, el icono vuela del peatón a la cajita, la tecla grande latiendo sobre ella y un pictograma de lo que hace; la cámara lenta sigue hasta que el jugador pulsa. Sale **la primera vez de cada partida** (dicho por el usuario el mismo día) |
| D124 | 2026-12-03 | **Indicador de la meta nuevo** (pedido por el usuario tras el playtest de otra gente: la meta no es clara; cambia D112): el reloj con los metros debajo no indica la meta. **Icono nuevo y otra fuente para los metros**, los dos del usuario. Propuesta del agente: el reloj solo marca el tiempo; la meta tiene su propio indicador, pegado al borde de la pantalla y apuntando a ella cuando está fuera, y encima de la puerta cuando se ve |
| D123 | 2026-12-03 | **Pulsar sin power-up da respuesta** (pedido por el usuario): la cajita **tiembla y cambia de color** un instante y sale un **icono de «vacío»** (lo pinta el usuario; el juego no usa palabras, D94–D102). Propuesta del agente: parpadea también la tecla de debajo, sonido hueco (placeholder hasta el del compañero) y una pequeña espera para que machacar la tecla no lo repita en bucle |
| D122 | 2026-12-03 | **El power-up se usa con varias teclas** (pedido por el usuario; cambia D117 y D118): **clic izquierdo, clic derecho y espacio**; en el mando, **los cuatro botones de la derecha** (A, B, X, Y). **Shift sigue sirviendo** (dicho por el usuario el mismo día). **La pantalla de título también arranca con clic y espacio** (dicho por el usuario el mismo día). El icono de tecla bajo la cajita (D118) tendrá que reflejarlo |
| D121 | 2026-12-01 | **Sin cambio de viento a mano en la build** (pedido por el usuario): se quitan las teclas de debug F y Back (mando) de `IA_DebugWindChange`. El viento solo cambia solo |
| D120 | 2026-12-01 | **El prota se llama Uly**, como el juego (dicho por el usuario). «Ito» queda como nombre antiguo en el código y en este documento; en lo que se publica (README, textos) se usa Uly |
| D119 | 2026-12-01 | **Logos de la empresa y del juego** (pedido por el usuario, con sus dibujos): al abrir el juego sale el logo de **Gente del Mar** (la empresa) sobre negro durante **5 s** y luego la pantalla de inicio. Solo la primera vez por sesión: al reiniciar o volver al menú no sale. El título de la pantalla de inicio pasa a ser el logo **ULY** (nombre del juego): una versión con desenfoque detrás todo el rato y las letras encima, que «hierven» con sus 3 fotogramas |
| D118 | 2026-11-30 | **Habilidad con la X del mando y su tecla bajo la cajita** (pedido por el usuario): en el mando, la habilidad pasa de los gatillos a la **X de Xbox** (`Gamepad_FaceButton_Left`), la tecla que se ve en el icono pintado. Justo debajo de la cajita del HUD se dibuja el icono de **Shift** o, con mando, el del **botón X**; **al 35 % de opacidad cuando no hay habilidad guardada** y opaco cuando la hay |
| D117 | 2026-11-30 | **Todos los power-ups se guardan y se usan con Shift** (pedido por el usuario; cambia D27, D28, D62 y D99): **ninguno actúa al cogerlo**; los cinco (Tiempo, Shift Wind, Quietos, Empuje y Ligero) van a la cajita y se lanzan con Shift o el gatillo del mando. **Solo se lleva uno** y **no se puede coger otro hasta usarlo** (el portador conserva el suyo). **Shift Wind ya no se mantiene:** al pulsar empieza el tiempo bala y la ráfaga sale al acabar los 3 s. **Empuje = estornudo:** suena el estornudo y el empujón sale hacia la mitad del sonido. Sonidos: uno al **coger** (que sustituye al golpe de peatón al quitárselo a un portador) y otro distinto al **usar** cada uno; abrir/cerrar paraguas con Shift Wind y también como clic y atrás de los menús; pasos por notifies de animación. **Solo los golpes de voladores y de peatones se espacializan** respecto a Ito |
| D115 | 2026-11-29 | **Efectos del compañero con variantes** (pedido por el usuario): cada sonido con variantes suena **una al azar y con un cambio leve de tono** cada vez. «Papelera estática» es la papelera de la calle (cuando vuela arrancada); «papelera volando», el cubo que aparece ya volando. El viento tiene dos sonidos: la **ráfaga** (12 variantes) y el **viento de fondo**, que suena siempre con **5 pistas: en cada cambio de viento pasa a otra, sin repetir la misma seguida**. La lluvia suena de fondo siempre |
| D112 | 2026-11-29 | **Reloj de meta y cursor nuevos** (dibujos del usuario; cambia D94 y D95): el reloj tiene **esfera con su fondo de color y agujas sueltas que marcan el tiempo que queda** (la larga, los segundos, de 6° en 6°; la corta, los minutos como las horas de un reloj); la flecha que señala la meta es un **triángulo** que gira por fuera del reloj (hacia abajo con la meta en pantalla). Todo «hierve» con sus 3 frames. **El cursor es solo la mano amarilla, en menús y en partida** (se quita la flecha amarilla); al pulsar, la mano pulsando con sus rayitas |
| D111 | 2026-11-29 | **Borde del mapa = pared brillante que frena** (elección del usuario; **sustituye a D17**): el prota ya no aparece por el lado contrario; el borde es una pared sólida que cambia rosa → celeste → amarillo como el contorno de los portadores |

## 9. Registro de sesiones
> Formato: fecha — qué se hizo — problemas — siguiente paso.

- **2026-11-16** — Creación del GDD y decisiones D1–D8. — Siguiente paso: H0.
- **2026-11-16** — H0 completado vía Unreal MCP:
  - Carpetas `Content/Paraguas/*`.
  - `BP_PlayerCharacter` (Character): `CameraBoom` (SpringArm, 1400 uu, pitch -60°, rotación absoluta, lag 5, sin collision test) + `TopDownCamera`. Cápsula visible en juego como placeholder temporal.
  - `BP_PC_Paraguas` (PlayerController) y `BP_GM_Paraguas` (GameModeBase) que los usa.
  - `L_TestWind`, duplicado de la plantilla Basic del motor: suelo `Floor_Grid` escalado a 1000×1000 m con `MI_ProcGrid` (cuadrícula procedural del motor), luz direccional, cielo, niebla y PlayerStart. GameMode override en World Settings.
  - Project Settings > Maps: `L_TestWind` como mapa de inicio del editor y del juego, y `BP_GM_Paraguas` como GameMode global.
  - Git + LFS iniciado (D9).
  — Problemas: `StartPIE` del MCP informa "PIE ended before warmup" aunque la sesión sigue activa (el editor en segundo plano corre a 3 FPS); se verificó con `IsPIERunning`. No se pudo capturar la vista de la cámara de juego, solo el viewport del editor. Los valores de cámara son números fijos en el BP; cuando exista `DA_GameTuning` (H1) se puede decidir si moverlos allí.
  — Siguiente paso: H1.
- **2026-11-16** — H1 implementado vía Unreal MCP:
  - Tuning: `Data/BP_GameTuning` (PrimaryDataAsset con los 11 parámetros de §4.4, por categorías) y `Data/DA_GameTuning` con los valores iniciales. El personaje lo referencia en la variable `Tuning`.
  - Input:
    - `IA_Aim` (Axis2D, `Gamepad_Left2D` con DeadZone radial 0.2).
    - `IA_AimMouse` (Axis2D, `Mouse2D`): solo sirve para detectar que se ha movido el ratón y pasar a modo cursor. Es un cambio de implementación respecto a §3, que hablaba de un único `IA_Aim` con dos fuentes; el cambio automático entre dispositivos se mantiene.
    - `IMC_Default`: lo añade `BP_PC_Paraguas` en BeginPlay; el controller además muestra el cursor.
  - Placeholders: `BodyMesh` (cilindro con tamaño de cápsula) y `UmbrellaMesh` (cono con la punta hacia delante), ambos sin colisión. La cápsula de colisión vuelve a estar oculta en juego.
  - Lógica en el Tick de `BP_PlayerCharacter`:
    - Si el stick supera la zona muerta, `TargetDir` = dirección del stick (arriba = +X del mundo) y se pasa a modo mando. Si se mueve el ratón, modo cursor.
    - En modo cursor, el ratón se proyecta al plano horizontal a la altura del personaje y `TargetDir` apunta hacia ese punto.
    - Si no hay entrada, se mantiene la última `TargetDir`.
    - El personaje gira hacia `TargetDir` con `RInterpTo_Constant` a `TurnRate` °/s y avanza con `AddMovementInput(Forward)`; `MaxWalkSpeed` = `BaseSpeed` en BeginPlay.
    - Desactivados `bUseControllerRotationYaw` y `bOrientRotationToMovement`.
  - Verificado en PIE: avanza a ~400 uu/s y gira 180° en ~0,66 s (≈270°/s), sin errores de Blueprint.
  — Problemas: no se puede simular ratón ni mando desde el agente, así que el apuntado real está sin probar. El movimiento usa `AddMovementInput` por ahora; el método definitivo se decide en H3 (§4.3).
  — Siguiente paso: prueba manual del usuario con ratón y mando; después, H2.
- **2026-11-16** — El usuario confirma que H1 funciona con ratón y mando. H2 implementado vía Unreal MCP:
  - `BP_WindManager` (Actor colocado en `L_TestWind` como `WindManager`; se eligió actor en vez de componente en GameState por sencillez). Lee `DA_GameTuning`. Expone `WindDir` (unitario XY) y `WindStrength`.
    - `ScheduleNextChange`: temporizador `ChangeWind` a un tiempo aleatorio en `[ChangeIntervalMin, ChangeIntervalMax]`.
    - `ChangeWind`: nuevo yaw = actual + desplazamiento aleatorio en `[MinAngleChange, 360 − MinAngleChange]`, así que el cambio siempre es de al menos `MinAngleChange`. Lanza `OnWindChanged(NewDir, NewStrength)` y programa el siguiente cambio. Si se llama desde fuera, reinicia el temporizador.
    - `UpdateTransition` (Tick): interpola el yaw por el camino corto y la fuerza en `TransitionTime`.
    - Fuerza: nuevo parámetro `bVaryStrength` en `DA_GameTuning` (por defecto **desactivado**, viento fijo a `WindStrength`; activado, la fuerza nueva es aleatoria en `[StrengthMin, StrengthMax]`).
  - Debug:
    - En el mundo: `DrawDebugArrow` azul sobre el jugador, con longitud = fuerza × 0,5. Se desactiva con `bShowDebug` en la instancia.
    - En el HUD: `BP_HUD_Paraguas`, asignado en `BP_GM_Paraguas`, dibuja una flecha arriba a la izquierda, orientada como en pantalla (arriba = +X del mundo), y el número de la fuerza.
    - `IA_DebugWindChange` (**F** en teclado, **View/Back** en mando): `BP_PC_Paraguas` llama a `ChangeWind` al pulsar, con detección de flanco.
  - Verificado en PIE: cambios a los ~6 s y ~8 s, giros de −167°, −147° y +96° (siempre ≥ 60°), transición completada en ~0,3 s, HUD enlazado al WindManager, sin errores de Blueprint.
  — Problemas: la tecla F y el aspecto visual de las flechas no se pueden comprobar desde el agente.
  — Siguiente paso: el usuario revisa las flechas y la tecla F; después, H3.
- **2026-11-16** — El usuario confirma que H2 va bien. H3 implementado vía Unreal MCP:
  - En el Tick de `BP_PlayerCharacter` se aplica la fórmula de §4.3 tal cual:
    - `Catch = Lerp(SideCatch, 1, |Dot(Facing, WindDir)|)`
    - `WindVel = WindDir × WindStrength × Catch` (se guarda en la variable `WindVel`)
    - `Target = Facing × BaseSpeed + WindVel`
    - `Velocity = VInterpTo(Velocity, Target, dt, Responsiveness)`
  - El resultado se asigna a la `Velocity` del CharacterMovementComponent (el método recomendado en §4.3). Para que el CMC no la frene, `GroundFriction`, `BrakingDecelerationWalking` y `BrakingFrictionFactor` están a 0. Ya no se usa `AddMovementInput`.
  - El personaje busca el `BP_WindManager` en BeginPlay; si no hay ninguno, el viento vale 0.
  - Debug, desde 100 uu por encima del personaje y activable con `bShowDebug`: flecha verde = `Facing` (150 uu), cian = `WindVel` × 0,5, amarilla = velocidad final × 0,5. `TargetDir` y `bShowDebug` son ahora editables por instancia.
  - Verificado en PIE con fuerza 300: a favor, 700 uu/s; de cara, 100 uu/s hacia delante (frena; con fuerza > 400 retrocedería, pero `bVaryStrength` está desactivado); lateral, 400 hacia delante + 120 de deriva (418 uu/s). Sin errores de Blueprint.
  - `C_UmbrellaCatch` (opcional) no se ha hecho; `Catch` usa el Lerp lineal.
  — Problemas: ninguno técnico. La sensación de juego queda para el playtest del usuario.
  — Siguiente paso: el usuario prueba H3 y confirma el método de aplicación (asignar `Velocity`) para registrarlo como D10; después, H4.
- **2026-11-16** — El usuario confirma el método de aplicación: registrado como D10. H3 cerrado (queda sin hacer la curva opcional `C_UmbrellaCatch`). — Siguiente paso: H4.
- **2026-11-16** — H4 implementado vía Unreal MCP:
  - **Rayas de viento:** `VFX/NS_WindStreaks`, a partir de la plantilla de emisor `BlowingParticles`.
    - Simulación en CPU. Unas 200 partículas/s nacen en una caja de 24×24×3 m alrededor del personaje y viven 1–2 s.
    - Al nacer reciben `User.WindVelocity` mediante `AddVelocity`; se quitaron gravedad, colisión, drag y `WindForce`.
    - Sprites finos y largos (3–5 × 60–140 uu), alineados con la velocidad, blancos con alfa 0,35 y el material por defecto.
    - Componente `WindStreaksFX` en `BP_PlayerCharacter`, que actualiza `User.WindVelocity` = `WindDir × WindStrength` en cada frame.
  - **Paraguas:** `UmbrellaMesh` gira cada frame.
    - Yaw = lado del viento (`Dot(Right, WindDir)` × fuerza / `StrengthMax`) × `UmbrellaTiltMax`, más un temblor senoidal de amplitud `UmbrellaShakeAmp` × `Catch` × fuerza relativa, a `UmbrellaShakeFreq`.
    - Nuevos parámetros en `DA_GameTuning` (ver §4.4).
  - **SFX:** `Audio/SFX_WindLoop` (6 s, en bucle) y `Audio/SFX_WindGust` (1,4 s).
    - Son ruido filtrado generado por un script de PowerShell; los `.wav` fuente quedan en `Content/Paraguas/Audio`. El usuario los importó desde el aviso del editor.
    - Componente `WindAudio` (2D, sin espacializar) con volumen = fuerza / `StrengthMax`, a través de la función `UpdateWindAudio`. Se hizo con un nodo creado a mano porque el DSL elegía la versión de `SetVolumeMultiplier` de SynthComponent.
  - **Ráfaga y shake:** `BP_PlayerCharacter` se suscribe a `OnWindChanged` en BeginPlay y lo atiende con la función `HandleWindChanged`, que reproduce `SFX_WindGust` con pitch aleatorio entre 0,9 y 1,1 y lanza `BP_CameraShake_WindGust` (Perlin: ±6 uu y ±0,6°, 0,4 s).
  - Verificado en PIE:
    - El paraguas se inclina unos ±13° según el lado del viento y tiembla.
    - Tras un cambio de viento, la inclinación pasa al otro lado.
    - El volumen del loop queda en 0,55 (300/550).
    - Sin errores de Blueprint, Niagara ni audio.
  — Problemas: desde el agente no se puede ver ni oír el resultado. Para evaluar el criterio de H4 (sin debug) hay que desactivar `bShowDebug` en el personaje y en el WindManager; el HUD de debug no tiene interruptor (se puede quitar del GameMode).
  — Siguiente paso: el usuario lo prueba y ajusta; después, H5.
- **2026-11-16** — Correcciones de H4 tras la prueba del usuario:
  - Las rayas no seguían al viento: `AddVelocity` tenía `Rotation Mode = Default` y giraba la velocidad con la rotación del componente, que va pegado al personaje. Se cambió a `None`; ahora la velocidad es la del viento en coordenadas de mundo.
  - Debug desactivado por defecto: `bShowDebug = false` en `BP_PlayerCharacter`, `BP_WindManager` (CDO e instancia del mapa) y en el nuevo interruptor `bShowDebug` de `BP_HUD_Paraguas`. Los tres son editables por instancia para volver a encenderlos.
  — Siguiente paso: el usuario comprueba las rayas; después, H5.
- **2026-11-16** — El usuario confirma H4 (las rayas ya siguen al viento). Empieza H5: playtest del usuario. — Siguiente paso: recoger impresiones y ajustes.
- **2026-11-16** — H5 cerrado. Veredicto del usuario: **la mecánica es divertida**, sin cambios de tuning. Decisiones D11–D14 (objetivo con tiempo límite, ciudad moderna con sus obstáculos, reinicio al fallar, un mapa grande). El agente propone los hitos H6–H11 en §7, pendientes de confirmar el orden. — Siguiente paso: confirmar el plan y empezar H6.
- **2026-11-16** — El usuario acepta el plan y aclara los edificios y los bordes (D15–D17). H6 implementado vía Unreal MCP:
  - `BP_GM_Paraguas`:
    - Lleva `Tuning`, `RemainingTime` (empieza en `TimeLimit` = 90 s), `bGameOver` y `bWon`.
    - En el Tick descuenta el tiempo y, al llegar a 0, llama a `EndGame(false)`.
    - `EndGame(bWin)` congela al jugador: desactiva su Tick y su movimiento con `DisableMovement`. No se usa `CustomTimeDilation` porque no tiene setter para otro actor.
    - `GoalReached()` = `EndGame(true)`.
  - `BP_Goal`: trigger `GoalTrigger` (caja de 400×400×300) + `GoalPad` (disco) + `GoalPole` (poste de 6 m), con `Materials/MI_Goal` en verde (instancia de `BasicShapeMaterial`). Al solaparse con el pawn del jugador, llama a `GoalReached`. Colocada en `L_TestWind` en (8000, 3000).
  - `BP_HUD_Paraguas`: tiempo restante (redondeado hacia arriba) centrado arriba. Al terminar, "META ALCANZADA" (verde) o "SE ACABO EL TIEMPO" (rojo), y "Pulsa R o Start para reiniciar". El debug del viento sigue tras `bShowDebug`.
  - `IA_Restart` (**R** / **Start**) en `IMC_Default`: `BP_PC_Paraguas` recarga el nivel actual con `OpenLevel(GetCurrentLevelName)`. Funciona en cualquier momento, no solo al terminar.
  - Verificado en PIE:
    - Derrota: con 1 s restante, `bGameOver` = true, `bWon` = false y el jugador queda congelado.
    - Victoria: teletransportado a la meta, `bWon` = true con 88 s restantes.
    - Sin errores de Blueprint. El reinicio con tecla no se ha podido pulsar desde el agente.
  - `RemainingTime` es editable por instancia (se usó para la prueba).
  — Siguiente paso: el usuario prueba H6; después, H7 (blockout de la ciudad).
- **2026-11-16** — Indicador de meta (D18) en `BP_HUD_Paraguas`, función `DrawGoalMarker`:
  - Busca la `BP_Goal` en BeginPlay (`GoalRef`).
  - Proyecta un punto 6,5 m por encima de la meta con `ProjectWorldToScreen`.
    - Si cae dentro de la pantalla (con un margen de 60 px), dibuja un triángulo amarillo encima.
    - Si no, dibuja una flecha amarilla en el borde, en la dirección jugador → meta pasada a pantalla (la cámara no gira: arriba = +X del mundo), recortada a un rectángulo a 70 px del borde.
  - Los dos muestran la distancia en metros.
  - Verificado con captura de pantalla en PIE: flecha arriba a la derecha con "79 m", temporizador y rayas visibles, sin errores. Desde ahora `CaptureEditorImage` funciona durante PIE y sirve para comprobaciones visuales.
  — Siguiente paso: el usuario prueba; después, H7.
- **2026-11-16** — H7 implementado vía Unreal MCP:
  - `Maps/L_City`, duplicado de `L_TestWind` (suelo, luces, WindManager, meta). Ahora es el mapa por defecto del editor y del juego.
  - `BP_CityGenerator`, colocado en el origen, genera la ciudad en su Construction Script a partir de una semilla.
    - Parámetros editables (categoría *Ciudad*): `Seed` 7, `Blocks` 10, `Pitch` 3200, `StreetWidth` 800, `CellsPerSide` 3, `MinSide`/`MaxSide` 340/680 (D15), `MinHeight`/`MaxHeight` 120/260, `EmptyChance` 0,2, `PropsPerSide` 3, `PropInset` 70.
    - Resultado: ciudad de 320×320 m con 10×10 manzanas de 24 m y calles de 8 m, incluidas las de los bordes, para que el envolvente caiga en mitad de una calle.
    - Cada manzana tiene 3×3 celdas; cada celda tiene un edificio-cubo con un 80 % de probabilidad, con lado, altura y desplazamiento aleatorios. Sale un color al azar entre 3 (`MI_BuildingA/B/C`).
    - En las aceras: papeleras (`Bins`, cilindros verdes) y buzones (`Mailboxes`, cajas amarillas). Todo son InstancedStaticMesh con colisión.
    - Recuento con semilla 7: 696 edificios, 537 papeleras y 314 buzones.
    - `Hash01(A,B,C)` = `Frac(|sin(...)·43758,5453|)`. Lleva valor absoluto porque `Fraction` de UE devuelve negativos con entradas negativas; sin él se perdía la mitad de los edificios.
  - Salida en (−9600, −9600) y meta en (6400, 6400): están a media ciudad en cada eje, así que el envolvente no da atajo.
  - **Bordes envolventes (D17):**
    - `BP_GM_Paraguas` lee `GetHalfSize` del generador (`WrapHalfSize` = 16000; si no hay generador, no envuelve).
    - En el Tick, si el jugador pasa de ±16000 en X o Y, lo teletransporta al lado contrario y llama a `BP_PlayerCharacter.OnWrapped`, que apaga el lag de cámara 0,05 s (`ReenableCameraLag`) para que la cámara no haga un barrido por el mapa.
  - El indicador de meta (D18) usa la distancia más corta teniendo en cuenta el envolvente.
  - Verificado en PIE:
    - Contra la pared de un edificio, el jugador se para a 34 uu (radio de la cápsula), sin atravesar ni engancharse, y el viento lateral lo hace deslizar a lo largo de la pared y rodear la esquina. **D10 se comporta bien con colisiones.**
    - Al cruzar x = 16000 aparece en x ≈ −15800 y el lag de cámara se reactiva.
    - Sin errores de Blueprint.
  — Problemas:
    - Cerca del borde se ve el final de la ciudad (no hay copias al otro lado), así que el envolvente es visible.
    - La meta podría quedar dentro de un edificio si se cambia la semilla (ahora está en un cruce).
    - `TimeLimit` = 90 s sin ajustar para la ciudad.
  — Siguiente paso: el usuario recorre la ciudad; después, H8.
- **2026-11-16** — Valoración del usuario: la ciudad se juega bien; de momento el tiempo y el tamaño están bien. El teletransporte sin referencia visual resultaba raro, así que se añade un muro en los bordes:
  - `Materials/M_BorderWall`: translúcido, unlit y de dos caras. Parámetros `Color` (azul claro) y `Opacity` (0,25).
  - `BP_CityGenerator.BorderWalls`: 4 instancias de cubo justo en ±`HalfSize`, sin colisión ni sombra. Parámetros nuevos `BorderWallHeight` (400) y `BorderWallThickness` (10).
  - Hubo que recolocar el generador en `L_City` (`BP_CityGenerator_C_1`) porque la instancia antigua no recogía el componente nuevo.
  - Verificado con captura (franja azul translúcida en el borde) y en PIE: el jugador atraviesa el muro y aparece al otro lado, sin errores.
  — Siguiente paso: H8.
- **2026-11-16** — A petición del usuario, el indicador de meta deja de usar el atajo por los bordes y apunta en línea recta (D18 actualizado). Interruptor nuevo `bMarkerUsesWrap` (false) en `BP_HUD_Paraguas`. Verificado con captura en PIE desde (−15000, 6400): flecha hacia +X con "210 m", en lugar de unos 106 m por el borde. — Siguiente paso: H8.
- **2026-11-16** — H8 implementado vía Unreal MCP:
  - **Colocación**, en `BP_CityGenerator`:
    - Componente ISM `Manholes`: discos de `MI_Manhole` (casi negro), sin colisión.
    - Array `ManholeLocations`.
    - Parámetros de la categoría *Ciudad*: `ManholeChance` 0,25, `ManholeRadius` 80, `ManholeEdgeMargin` 120, `ManholeSafeRadius` 800.
    - Por cada tramo de calle interior, en las dos orientaciones y sin contar la línea del borde, hay un 25 % de probabilidad de alcantarilla: posición aleatoria a lo largo del tramo y desviada del centro de la calle hasta `StreetWidth/2 − 120`.
    - Se descartan las que caen a menos de 800 uu de la PlayerStart o de la meta, que el script de construcción busca con `GetActorOfClass`.
    - Con semilla 7 salen 48 alcantarillas.
    - El script de construcción se dividió en `BuildCity` / `BuildCityContent` para poder buscar antes la salida y la meta.
  - **Caída:**
    - En el Tick del generador, si el centro del jugador queda a menos de `ManholeFallRadius` (55) de una alcantarilla, se llama a `BP_GM_Paraguas.PlayerFell` y el generador anima al jugador: baja 2,5 m hacia el centro y se encoge a 0,3 en `FallDuration` (0,7 s).
    - `PlayerFell` = `EndGame(false)` + `bFell` + sonido de ráfaga con pitch 0,45 + temporizador `RestartLevel` (`FallRestartDelay` 1,5 s), que recarga el nivel solo.
  - **HUD:** "TE HAS CAIDO" en rojo, sin pista de reinicio porque el reinicio es automático.
  - Se volvió a recolocar el generador (`BP_CityGenerator_C_2`) para que la instancia recogiera el material del componente nuevo.
  - Verificado en PIE:
    - Caminando hacia una alcantarilla, cae a 50 uu del centro y termina en z = −249 con escala 0,3.
    - Captura con "TE HAS CAIDO".
    - A los ~2 s el nivel se reinicia con el tiempo de nuevo a 87 s.
    - Sin errores de Blueprint.
  — Problemas: añadir componentes al generador deja la instancia del mapa sin el material nuevo; hay que recolocarla (le pasó a `BorderWalls` y a `Manholes`).
  — Siguiente paso: el usuario prueba; después, H9.
- **2026-11-17** — Valoración del usuario: las alcantarillas funcionan, pero hay pocas y están muy pegadas a los edificios. Ajuste en `BP_CityGenerator` (CDO e instancia):
  - `ManholeChance` 0,25 → 0,6.
  - `ManholeEdgeMargin` 120 → 300, que limita la desviación a ±100 uu del centro de la calle.
  - Resultado: 118 alcantarillas (antes 48), con una desviación máxima de 99 uu. Comprobado con captura cenital.
  — Siguiente paso: el usuario prueba; después, H9.
- **2026-11-17** — El usuario da el visto bueno a H8. H9 implementado vía Unreal MCP:
  - **Empuje externo** en `BP_PlayerCharacter`:
    - Variable `PushVel` y función `ApplyPush(Impulse)`, que suma el impulso (solo en XY) a `PushVel` y también directamente a la `Velocity` del CMC para que el golpe se note al instante.
    - En el Tick: `Target = Facing·BaseSpeed + WindVel + PushVel`, y después `PushVel` se amortigua hacia 0 con `VInterpTo(PushDecay)`. Es compatible con D10 y se reutilizará en H10.
    - Al reescribir el EventGraph hay que reconectar a mano el `CreateEvent` → `HandleWindChanged`; el DSL no lo deja conectado.
  - **`BP_Pedestrian`** (Character):
    - Cápsula de 30×80, cuerpo cilíndrico y cabeza esférica con `MI_Pedestrian` (morado), sin colisión en las mallas.
    - CMC sin fricción ni frenado, con `bRunPhysicsWithNoController` y sin controlador (`AutoPossessAI` = Disabled).
    - En el Tick: cambia de dirección al azar cada 2–5 s y su velocidad se interpola hacia `WalkDir·PedWalkSpeed + WindDir·WindStrength·PedWindFactor`. Mira hacia donde se mueve.
    - Si el jugador está a menos de 85 uu en planta y ha pasado el cooldown, llama a `ApplyPush` con la dirección peatón → jugador × `PedPushSpeed`.
    - Envuelve en los bordes igual que el jugador.
  - **Aparición:** `BP_CityGenerator` crea `PedestrianCount` peatones en BeginPlay, en posiciones aleatorias sobre las líneas de calle interiores (desviadas hasta ±2 m) y a más de `ManholeSafeRadius` de la salida. Los peatones no caen en las alcantarillas.
  - Verificado en PIE:
    - Aparecen 40 peatones.
    - Uno se desplaza unos (−273, −275) en 1,5 s con el viento a −161° y fuerza 328.
    - En 2 de 3 contactos forzados, el peatón registra el empujón y el jugador sale desplazado.
    - Sin errores de Blueprint.
    - Con el editor en segundo plano a 3 FPS, `PushVel` vuelve a 0 en un solo frame (VInterpTo con dt·velocidad ≥ 1); a 60 FPS dura unos 0,3 s.
  — Siguiente paso: el usuario prueba; después, H10.
- **2026-11-17** — Valoración del usuario: con 1000 peatones (y `PedWindFactor` = 1) es muy divertido, pero afecta al rendimiento. **LOD de peatones por distancia:**
  - `BP_Pedestrian`:
    - `ApplyActiveState(bNewActive)`: activa o desactiva el Tick del actor y del CMC, la visibilidad y la colisión, y guarda `bActive`.
    - `LODUpdate(PlayerLoc, Radius, Offset)`: activo si está a menos de `Radius` en planta. Si está inactivo, se desplaza con `Offset` sin barrido y envuelve en los bordes, para que no se amontone en el límite de la zona activa.
    - La función se llamó primero `SetActive`, pero chocaba con el setter de `bActive`; se renombró.
  - `BP_CityGenerator`:
    - Guarda los peatones creados en el array `Pedestrians` y tiene la referencia `WindRef`.
    - `UpdatePedestrianLOD` se ejecuta en BeginPlay y luego con un temporizador cíclico cada `PedLODInterval` (0,25 s). Calcula `DriftOffset` = viento × `PedWindFactor` × intervalo y llama a `LODUpdate` en cada peatón con `PedActiveRadius` (3500).
  - Verificado en PIE con `PedestrianCount` = 1000: se crean 997. En una muestra de 60, los 3 que están a menos de 35 m están activos y visibles, y los 57 lejanos inactivos y ocultos. Uno inactivo se desplazó (−123, −293) en 1,5 s. Sin errores.
  - Por densidad salen unos 37 activos a la vez. **No se ha podido medir la mejora real de FPS**: el editor en segundo plano va limitado a 3 FPS.
  — Siguiente paso: el usuario comprueba el rendimiento; después, H10.
- **2026-11-17** — El usuario confirma que el rendimiento va bien con el LOD. Al empezar la sesión, `unreal-mcp` no conectaba (la sesión arrancó antes que el servidor del editor); se arregló reconectando con `/mcp`. H10 implementado vía Unreal MCP:
  - **`BP_FlyingDebris`** (Actor):
    - Raíz `HitSphere` (r = 40, oculta y sin colisión) y malla `DebrisMesh`.
    - `Setup(Type)` configura el tipo:
      - 0 = caja de cartón (`MI_DebrisLight`, peso 1, `DebrisSpeedLight`).
      - 1 = cubo de basura (`MI_DebrisMedium`, peso 2, `DebrisSpeedMedium`).
      - 2 = señal (`MI_DebrisHeavy`, roja, peso 3, `DebrisSpeedHeavy`).
    - Gira con una rotación aleatoria.
    - En el Tick: la velocidad se interpola hacia `WindDir·WindStrength·SpeedFactor` (sigue los cambios de viento) y se mueve sin barrido. Si queda a menos de `DebrisHitRadius` del jugador en planta, llama a `ApplyPush(dirección de vuelo × DebrisPushPerWeight × peso)` y desaparece. También desaparece al pasar `DebrisLifetime`.
  - **Spawner** en `BP_CityGenerator.SpawnDebris`, con temporizador cíclico `DebrisInterval` desde BeginPlay. Crea un objeto de tipo aleatorio a `DebrisSpawnDistance` en el lado del que sopla el viento, con un desvío lateral de ±`DebrisSpread` y a `DebrisHeight`. No crea objetos con la partida terminada.
  - **Cambio respecto a la primera versión (pendiente de confirmar con el usuario):**
    - En la primera prueba, a 1,2 m de altura, casi ningún objeto llegaba: chocaban con edificios, mobiliario y peatones, y los pesados morían por tiempo antes de llegar.
    - Ahora **vuelan por encima de los tejados** (2,8 m; los edificios llegan a 2,6 m), golpean por distancia en planta y su vida es de 14 s. Encaja con los edificios en corte de sección (D15), y la sombra en el suelo ayuda a verlos venir.
  - Verificado en PIE con `DebrisSpread` = 0 temporal y el jugador congelado: hasta unos 10 objetos a la vez, a z = 280. Los pesados (210 uu/s) llegan, y el `PushVel` del jugador sube en cada golpe (1195 → 1254 → 1358). Sin errores. `DebrisSpread` se restauró a 1500.
  — Siguiente paso: el usuario prueba y confirma el vuelo por encima de los tejados; después, H11.
- **2026-11-17** — El usuario **no** quiere que vuelen por encima de los tejados (D19): deben ir a la altura del jugador, no romperse, rebotar con edificios, peatones, el jugador y entre sí, y empujar a peatones igual que al jugador. También pide una tabla para ajustar velocidad, empuje y número de objetos; es `DA_GameTuning`, categoría *Objetos*. Rehecho:
  - **`BP_FlyingDebris` con física:**
    - `HitSphere`: perfil `PhysicsActor`, simula física sin gravedad, `DOFMode` = XYPlane (bloqueado a la altura de aparición), CCD y *Simulation Generates Hit Events*.
    - `Setup` ajusta el radio de la esfera (35/40/60), la masa (peso × `DebrisMassPerWeight`) y la velocidad inicial.
    - En el Tick:
      - Guarda `LastVel`, la velocidad antes de la física del frame.
      - Limita la velocidad a `DebrisMaxSpeed`.
      - Aplica una aceleración `(objetivo − vel) × DebrisWindResponse`, con objetivo = `WindDir·WindStrength·SpeedFactor`.
      - Hace girar solo la malla, porque el cuerpo físico no puede rotar en X/Y.
      - Desaparece a más de `DebrisDespawnDistance` del jugador o al superar `DebrisLifetime`.
    - **`OnComponentHit`:**
      - Normal = centro de la esfera − punto de impacto.
      - Si `LastVel` iba contra la superficie, refleja la velocidad con restitución `DebrisBounce`.
      - Si choca a más de `DebrisHitMinSpeed` y ha pasado `DebrisHitCooldown`, empuja con dirección de vuelo × `DebrisPushPerWeight` × peso: al jugador con `ApplyPush` y al peatón con el nuevo `BP_Pedestrian.ApplyPush`, que suma el impulso a la velocidad de su CMC. Los dos rebotan igual.
    - Los pesos de cada tipo salen ahora del tuning (`DebrisWeightLight/Medium/Heavy`).
  - **Spawner:**
    - Solo crea un objeto si hay menos de `DebrisMaxCount`.
    - Lo crea a `DebrisHeight` (90).
    - Antes comprueba con un barrido de esfera (r = 70, canal Visibility) que el punto no esté dentro de un edificio o del mobiliario. Así se evita que un objeto salga despedido: en la primera prueba uno llegó a 1642 uu/s.
  - Verificado en PIE con el jugador congelado:
    - Todos vuelan a z = 90, se acumulan hasta 14 sin destruirse y ninguno pasa de 900 uu/s.
    - 3 objetos registraron empujones y el jugador recibió un golpe.
    - Sin errores.
    - Con la dispersión a 0, muchos quedan apretados por el viento contra las paredes de los edificios que hay entre el punto de aparición y el jugador, que es lo esperable con física real.
  — Siguiente paso: el usuario prueba; después, H11.
- **2026-11-17** — El usuario confirma H10 ("se sienten genial"). H10 cerrado; el hito activo pasa a H11. El usuario continúa en otra sesión.
  - Notas para la siguiente sesión:
    - `unreal-mcp` solo conecta si el editor ya está abierto cuando arranca la sesión; si no, hay que reconectar con `/mcp`.
    - Los ajustes se hacen en `DA_GameTuning`.
    - Al reescribir el EventGraph de `BP_PlayerCharacter` hay que reconectar el `CreateEvent` → `HandleWindChanged`.
    - Al añadir componentes a `BP_CityGenerator` hay que recolocar su instancia en `L_City`.
  — Siguiente paso: H11.
- **2026-11-17** — Inicio de H11 (preparación del playtest, sin cambios en el proyecto):
  - Tabla §4.4 sincronizada con `DA_GameTuning`: el usuario había cambiado en playtest `StrengthMax` (400), `SideCatch` (0,6), `bVaryStrength` (true), peatones (velocidad 400, empujón 600) y casi todos los valores de objetos (más, más rápidos y más pesados).
  - Datos del recorrido en `L_City` (semilla 7, 10×10 manzanas de 3200 uu, mapa de 32 000 uu): salida (−9600, −9600), meta (6400, 6400). Distancia en línea recta: 226 m; **por el borde envolvente es exactamente la misma** (16 000 uu en cada eje), así que el wrap no da atajo. A 400 uu/s sin viento neto son ~57 s; con `TimeLimit` = 90 s queda un ~60 % de margen para rodeos, viento de cara y empujones.
  - Observación: con `StrengthMax` = 400 = `BaseSpeed`, el viento de cara como mucho te para, nunca te hace retroceder (§4.3 decía que sí con viento fuerte).
  — Siguiente paso: el usuario juega varias partidas completas y cuenta cuánto tarda, qué le hace perder y qué sobra o falta.
- **2026-11-17** — Resultado del primer playtest de H11. El equilibrio entre llegar justo y no llegar está muy bien, pero la partida es corta (quiere 3–5 min). Quiere algunas ráfagas fuertes que te empujen hacia atrás y otras flojas con la misma probabilidad. Las alcantarillas apenas hacen perder. Peatones y objetos, bien. Los edificios resultan repetitivos. Quiere que los peatones caigan en las alcantarillas y que la meta sea aleatoria. Confirmadas D20–D24. Implementado vía Unreal MCP:
  - **`DA_GameTuning`** (`BP_GameTuning`): nuevas `GustWeakChance/StrongChance`, `GustWeakMin/Max`, `GustStrongMin/Max` (Viento), `GoalDistanceMin/Max` (Partida) y `PedRecycleRadius` (Peatones). Valores en §4.4.
  - **`BP_WindManager.ChangeWind`:** si `bVaryStrength`, tira un número (`GustRoll`, guardado en una variable para que la misma tirada sirva para las dos comparaciones) y elige rango flojo, normal o fuerte.
  - **`BP_CityGenerator`:**
    - `BuildCityContent` reescrito. Cada manzana elige modo con un hash (`PlazaChance` 0,08, `BigChance` 0,12, `HalvesChance` 0,15). La nueva función `AddRectBuilding` coloca un edificio de planta rectangular dentro de un rectángulo, con tamaño, desplazamiento, altura (hash², así hay más bajos que altos) y material deterministas. Mobiliario y alcantarillas, como antes.
    - Nuevas variables de instancia (Ciudad): `BigMinFrac/MaxFrac` (0,6/0,95), `HalvesMinFrac/MaxFrac` (0,55/0,9) y `BigMinHeight/MaxHeight` (240/400). Cambiadas en `L_City`: `Blocks` 36, `ManholeRadius` 130, `MinHeight/MaxHeight` 80/300. Resultado: 1551 alcantarillas.
    - `RandomStreetPoint(Center, RMin, RMax, Jitter)`: punto aleatorio uniforme en un anillo, envuelto al mapa (`WrapPoint`) y llevado a la línea de calle más cercana (nunca la del borde), con desvío lateral opcional.
    - `PlaceGoal` (BeginPlay): mueve `BP_Goal` a `RandomStreetPoint(salida, GoalDistanceMin, GoalDistanceMax)` y borra las alcantarillas a menos de `ManholeSafeRadius`.
    - **Peatones reciclados:** en BeginPlay crea `PedestrianCount` alrededor de la salida. `UpdatePedestrianLOD` (cada 0,25 s) rellena `NearbyManholes` (alcantarillas a menos de `PedRecycleRadius` del jugador) y recoloca con `RecyclePedestrian` a los peatones que están a más de `PedRecycleRadius`.
    - La caída del jugador ya solo mira `NearbyManholes`, no las 1551.
  - **`BP_Pedestrian`:** el Tick se dividió en funciones (`TurnTick`, `MoveTick`, `PushTick`, `WrapTick`, `ManholeTick`, `FallTick`), porque el DSL no encadena bien instrucciones después de un `IsValid`. Además:
    - `StartFall` quita la colisión y el movimiento.
    - `FallTick` hunde y encoge al peatón durante `FallDuration` y luego llama a `RecyclePedestrian`.
    - `ResetFall` restaura escala, colisión y modo `Walking`.
    - Solo caen los peatones activos (cerca del jugador).
  - **`L_City`:** suelo escalado ×1,3 (±650 m) para cubrir el mapa nuevo.
  - Verificado en PIE:
    - Meta a 541 m en la primera partida y en otro sitio (511 m) tras reiniciar.
    - 120 peatones y 12 alcantarillas cercanas.
    - Un peatón colocado sobre una alcantarilla cae y reaparece a ~55 m, inactivo.
    - El jugador colocado a 90 uu de una alcantarilla cae (antes no habría caído).
    - Sin errores de Blueprint. Captura aérea con plazas, edificios grandes, bloques alargados y plantas rectangulares.
  - Sin verificar:
    - Rendimiento real (el editor en segundo plano va a 3 FPS).
    - Si 220 s es justo para 500–560 m. El ritmo es el mismo que antes (~245 uu/s de distancia recta por segundo de límite), pero en una meta alineada con una calle el recorrido es más fácil que en diagonal.
  - Notas:
    - El temblor del paraguas se escala con `StrengthMax` (380): en ráfagas fuertes tiembla más de lo que temblaba antes al máximo.
    - El `BP_Goal` colocado en el nivel sigue en (6400, 6400) en el editor; en juego se mueve.
  — Siguiente paso: segundo playtest del usuario con los cambios.
- **2026-11-17** — El usuario da por buenos los cambios, con dos peticiones (D25, D26):
  - **Detección de alcantarilla = disco:** la caída del jugador (`BP_CityGenerator` Tick) y la de los peatones (`BP_Pedestrian.ManholeTick`) usan `ManholeRadius` (130). Se eliminó `ManholeFallRadius` de `BP_GameTuning`, para que no puedan volver a desajustarse.
  - **Contenedor (tipo 3 de `BP_FlyingDebris`):**
    - `Setup`: cubo de radio × (1,8 / 1,1 / 0,8) con `MI_DebrisHuge` (verde, duplicado de `MI_DebrisHeavy`). La malla se baja 0,65 × radio para que apoye en el suelo y la esfera física tiene radio `DebrisHugeRadius` (200). Peso `DebrisWeightHuge` (10), velocidad `DebrisSpeedHuge` (0,6) y giro solo en yaw (±40 °/s).
    - `SpawnDebris` reescrito:
      - Elige el tipo primero (`DebrisHugeChance`; si no, 0–2 al azar).
      - El contenedor aparece a una altura de radio + 10, para que la esfera no toque el suelo con el bloqueo al plano XY.
      - El barrido para comprobar que el hueco está libre usa su radio.
      - De paso se corrigió un fallo antiguo: el desvío lateral usaba dos números aleatorios distintos para X e Y; ahora se guarda en `SpreadRoll`.
  - Verificado en PIE con `DebrisHugeChance` = 1 temporal (restaurado a 0,1):
    - Los contenedores aparecen con peso 10, radio 200, z = 210 y velocidad ~100–190 uu/s.
    - Registran choques.
    - El jugador, sin input, cae varias veces en alcantarillas.
    - Sin errores de Blueprint.
  - No verificado: cómo se siente un golpe de contenedor. Con `DebrisPushPerWeight` = 350 el empujón es de 3500 uu/s, el doble que el de la señal; si es excesivo, se baja `DebrisWeightHuge`.
  — Siguiente paso: segundo playtest del usuario.
- **2026-11-17** — El usuario pide power-ups. Se crea el hito H12 y se confirman D27–D30. Implementado vía Unreal MCP:
  - **Tuning (categoría PowerUps):** `PickupChance`, `PickupTimeShare`, `PickupTouchRadius`, `TimeBonus`, `ShiftSlowMo`, `ShiftMaxHold`, `ShiftGustStrength` y `PopupDuration` (§4.4).
  - **Materiales:**
    - `M_PickupGlow`: parámetros `Color` e `Intensity` (8); el color va a BaseColor y, multiplicado por la intensidad, a Emissive.
    - `MI_PickupTime` (dorado) y `MI_PickupShift` (cian).
  - **`BP_Pedestrian`:**
    - `PickupType` (0 = nada, 1 = tiempo, 2 = Shift Wind).
    - `SetPickup(Type)` cambia el material de `HeadMesh` y lo agranda de 0,4 a 0,55.
    - `PickupTick` (en el Tick, solo si está activo): si toca al jugador, llama a `BP_PlayerCharacter.TryPickup`; si devuelve true, se queda sin power-up.
  - **`BP_CityGenerator.RollPickup(Ped)`:** se llama al crear y al recolocar cada peatón.
  - **`BP_PlayerCharacter`:**
    - `TryPickup(Type)`:
      - Tiempo: llama a `BP_GM_Paraguas.AddTime` y a `BP_HUD_Paraguas.ShowPopup("+15 s")`.
      - Shift Wind: solo la coge si no lleva ya una.
    - `ShiftStart`: `SetGlobalTimeDilation(ShiftSlowMo)` y `CustomTimeDilation` = 1/`ShiftSlowMo` en el jugador, para que vaya a velocidad normal.
    - `ShiftRelease(bApplyWind)`: restaura las dos dilataciones, gasta la habilidad y llama a `BP_WindManager.ForceWind(forward del jugador, ShiftGustStrength)`.
    - `ShiftUpdate`: suelta al llegar a `ShiftMaxHold` medido en tiempo real (`GetRealTimeSeconds`), o sin cambiar el viento si la partida termina.
    - `bHasShift`, `bShiftActive` y `ShiftStartTime` son editables por instancia, para poder probarlas.
  - **`BP_WindManager.ForceWind(Dir, Strength)`:** transición corta normal hacia la dirección y fuerza dadas, emite `OnWindChanged` (suena la ráfaga) y reprograma el siguiente cambio aleatorio.
  - **Input:**
    - `IA_ShiftWind` (bool, duplicado de `IA_Restart`) en `IMC_Default` con LeftShift, RightShift, Gamepad_LeftTrigger y Gamepad_RightTrigger.
    - `BP_PC_Paraguas`: el Tick lee la acción con `ReadShiftInput` y `HandleShift` detecta pulsar y soltar.
    - Truco: el nodo de una acción recién creada no aparece en el catálogo hasta que el editor lo refresca (aquí, tras compilar y guardar otros Blueprints); la acción de un nodo ya creado no se puede cambiar.
  - **`BP_HUD_Paraguas`:**
    - `DrawPowerUps` dibuja el «+15 s» (verde, sube y se desvanece en `PopupDuration`) y, si llevas Shift Wind, un cuadrado cian a la derecha del contador con «SHIFT» debajo y los segundos que quedan.
    - Al mantener pulsado, el cuadrado encoge en proporción al tiempo restante.
    - Se reescribió `EventReceiveDrawHUD` con el mismo contenido de antes, más la llamada a `DrawPowerUps`.
  - Verificado en PIE:
    - 9 portadores entre 120 peatones.
    - Con el jugador congelado, tocar un portador de tiempo suma 15 s (79,6 → 93,6), le quita el brillo y deja «+15 s» en el HUD.
    - Un portador de Shift Wind conserva el power-up si ya la llevas.
    - Forzando `bShiftActive` con el tiempo agotado: el viento pasa de 130° a 45° (el yaw del jugador) con fuerza 600, la habilidad se gasta y `CustomTimeDilation` vuelve a 1.
    - Sin errores de Blueprint.
  - No verificado:
    - Pulsación real de Shift o de los gatillos: las herramientas solo simulan pulsaciones instantáneas.
    - El aspecto en pantalla del HUD y del brillo: no se puede capturar la cámara de juego.
  - Nota: durante el tiempo bala, el viento sigue empujando al jugador a ritmo normal, porque el jugador no se ralentiza.
  — Siguiente paso: el usuario prueba los power-ups (H12) y después el segundo playtest de H11.
- **2026-11-17** — El usuario confirma que los power-ups funcionan; H12 cerrado. Pide un hito nuevo, H13: árboles y señales fijos que se arrancan con ráfagas fuertes junto a papeleras y buzones, la señal voladora pasa a ser tapa de alcantarilla y los objetos grandes rebotan más (D31–D35). Solo se ha registrado en el GDD; se implementará cuando se recargue el límite de uso. Antes de implementar, hay que cerrar con el usuario las preguntas de H13 en §11.
  — Siguiente paso: H13 (tras resolver sus preguntas). H11 sigue con el segundo playtest pendiente.
- **2026-11-17** — El usuario responde las preguntas de H13 (D36–D41). Arranque solo con ráfagas fuertes y con Shift Wind, con probabilidad según el peso; queda un tocón o una base; árboles en aceras y plazas, y señales en la mitad de los cruces; pesos 4/5/6/10; el árbol sustituye al contenedor; rebote 1,0 contra edificios para los grandes; la tapa de alcantarilla pesa 6 y, al 50 %, gira como un disco o rueda de canto. Especificación completa en H13 (§7). Sin cambios en el proyecto.
  — Siguiente paso: implementar H13 cuando se recargue el límite de uso.
- **2026-11-17** — El usuario ha hecho el segundo playtest de H11 sin pedir más ajustes: H11 cerrado. Commit de H12 y del GDD.
  — Siguiente paso: implementar H13.
- **2026-11-17** — H13 implementado vía Unreal MCP:
  - **Tuning:** categoría nueva *Mobiliario* en `BP_GameTuning` (`UprootRadius`, `UprootChance*`, `DebrisWeight/Speed` de papelera, buzón y señal, `DebrisBounceHuge`, `CoverRollChance`) y `DebrisHugeRadius` pasa de 200 a 150 (copa de 3 m). Valores en §4.4, que también recoge los cambios que el usuario había hecho en playtest (`DebrisMaxCount` 100, `DebrisInterval` 0,5, `DebrisHugeChance` 0,4, `DebrisSpeedHuge` 1,0).
  - **Materiales:** `MI_TreeTrunk` (marrón), `MI_SignPole` (gris) y `MI_ManholeCover` (gris oscuro). La copa usa `MI_DebrisHuge` y la placa de la señal, `MI_DebrisHeavy`.
  - **`BP_CityGenerator`:**
    - Seis ISM nuevos: `TreeTrunks` y `TreeCanopies` (la copa sin colisión), `SignPoles` y `SignPlates` (la placa sin colisión), `Stumps` y `Bases`.
    - `BuildFurniture` (llamada desde `BuildCity` tras `BuildCityContent`): 1–2 árboles por lado de manzana en la acera, en los tercios del lado (entre papeleras y buzones); las plazas se llenan con 4×4 árboles con desvío; una señal en la esquina inferior izquierda de la mitad de las manzanas (= la mitad de los cruces). Helpers `AddTree` y `AddSign`. Resultado con la semilla 7: 9660 árboles y 664 señales.
    - `SetupFurnitureMeshes` en el Construction Script (malla, material y colisión de los ISM nuevos).
    - **Arranque:** en BeginPlay se enlaza `BP_WindManager.OnWindChanged` con `HandleWindChanged`, que llama a `UprootFurniture` si la fuerza nueva es ≥ `GustStrongMin` (480); así entran las ráfagas fuertes y la de Shift Wind (600). `UprootSet(Main, Extra, Chance, Kind, Center)` busca con `GetInstancesOverlappingSphere` las instancias a menos de `UprootRadius`, tira la probabilidad, las quita con `RemoveInstances` (también del ISM paralelo: copa o placa), lanza cada una con `LaunchFurniture` y deja un tocón (árbol) o una base (resto) de 50 de alto.
    - `LaunchFurniture(Kind, Loc)`: prueba hasta 6 puntos a sotavento del sitio original (barrido de esfera contra todo, también la ciudad) y crea el `BP_FlyingDebris` en el primero libre.
    - Fallo antiguo corregido: el barrido de `SpawnDebris` tenía `bIgnoreSelf` = true y, como edificios y mobiliario son componentes del propio generador, no los detectaba. Ahora sí.
  - **`BP_FlyingDebris`:**
    - Tipos: 0 caja, 1 cubo, 2 **tapa de alcantarilla** (disco de radio 60, peso `DebrisWeightHeavy`), 3 **árbol** (copa esférica + tronco tumbado en `DebrisMesh2`, gira solo en yaw), 4 papelera, 5 buzón y 6 señal (placa + poste en `DebrisMesh2`). Variables nuevas `Kind`, `bRolling` y `RollAngle`.
    - `DebrisMesh2`: segunda malla sin colisión, hija de `DebrisMesh` con escala absoluta, visible solo en árbol y señal.
    - La tapa, al 50 % (`CoverRollChance`), rueda de canto: en el Tick su malla se orienta con la velocidad y gira según la distancia recorrida. Si no, gira plana (yaw ±300–600 °/s).
    - `OnComponentHit`: el árbol usa `DebrisBounceHuge` (1,0) si lo que golpea es un componente cuyo nombre contiene «Buildings»; lo demás, `DebrisBounce`. El empujón prueba primero el cast al jugador y, si falla, al peatón.
  - Verificado en PIE:
    - Ráfagas fuertes naturales y de Shift Wind arrancan papeleras y buzones cercanos, que salen volando con su tipo (4 y 5) y dejan una base.
    - Con las probabilidades de árbol y señal a 1 (temporal, restaurado): se quitaron 25 árboles y 3 señales con sus copas y placas, aparecieron los tocones y salieron volando 17 árboles, 3 señales, 19 papeleras y 14 buzones.
    - Tapas de alcantarilla volando, algunas con `bRolling`.
    - Sin errores de Blueprint.
  - Problemas encontrados: la instancia de `BP_CityGenerator` en `L_City` tenía los ISM nuevos sin malla (la plantilla sí la tenía), así que no se veían ni se podían arrancar. Se corrigió asignándolos en la instancia y, por si acaso, en el Construction Script.
  - No verificado:
    - El aspecto en movimiento (giro de la tapa, árbol tumbado, señal con poste): no se puede capturar la cámara de juego.
    - Que el rebote del árbol contra edificios mantenga la velocidad (el código usa restitución 1,0, pero no se midió).
    - Rendimiento con ~9700 árboles más (ISM, sin colisión en la copa).
  - Limitación: si a sotavento no hay hueco libre para la esfera de 1,5 m (por ejemplo, contra una fachada), el árbol desaparece y deja solo el tocón; en la prueba pasó con 8 de 25.
  — Siguiente paso: playtest del usuario de H13.
- **2026-11-17** — El usuario nota que el rendimiento ha bajado mucho con H13. Causa probable: se dibujaban los ~9700 árboles (tronco + copa con sombra) y todo el mobiliario del mapa entero, aunque en pantalla solo entran unos 30 m. Arreglo:
  - Nuevos parámetros `CullDistanceProps/Trees/Buildings` (5000 / 6000 / 7000; categoría *Rendimiento*).
  - Nueva función `BP_CityGenerator.ApplyCullDistances`, llamada al final de BeginPlay: aplica `SetCullDistances` a todos los ISM, salvo los muros del borde. Así solo se dibuja (y proyecta sombra) lo que está cerca de la cámara, el mismo enfoque de «solo lo cercano» que los peatones.
  - Verificado en PIE: las distancias quedan aplicadas en los componentes y no hay errores.
  - No verificado: la mejora real de FPS. Con el editor en segundo plano PIE va a ~3 FPS tanto antes como después del cambio, así que la medida no sirve.
  - Si sigue lento, los siguientes sospechosos son los objetos voladores: hasta 100 a la vez, el 40 % árboles con física y eventos de choque.
  — Siguiente paso: el usuario comprueba el rendimiento y hace el playtest de H13.
- **2026-11-17** — El usuario baja `DebrisMaxCount` (80) y `DebrisHugeChance` (0,1). Mejora al principio, pero los tirones aumentan con el tiempo. Propone reutilizar los objetos lejanos en vez de crear nuevos. Los lejanos ya se destruían (a 45 m o a los 40 s), pero crear y destruir actores cada 0,5 s provoca tirones de recolección de basura. Además, cada arranque hacía `RemoveInstances` sobre ISM de miles de instancias, que reordena todos los índices. Cambios vía Unreal MCP:
  - **Pool de objetos voladores:**
    - `BP_FlyingDebris` ya no se destruye. `Deactivate` lo marca `bFree`, guarda `FreeTime`, apaga física, colisión, visibilidad y Tick, y lo aparca en z = −20 000.
    - `Activate(Loc, Type)` lo trae, reactiva todo, vuelve a crear el bloqueo al plano XY (`SetConstraintMode` Default → XYPlane, porque si no se quedaba a la altura de su vida anterior: un árbol reutilizado volaba a 90 en vez de a 160) y llama a `Setup`.
    - El Tick llama a `Deactivate` donde antes destruía, y también si el objeto está por debajo de z = −1000 (red de seguridad).
    - `BP_CityGenerator.DebrisPool` + `GetDebris(Loc, Type)`: reutiliza el primer objeto libre desde hace más de 0,25 s (si se reutilizaba en el mismo fotograma, la física conservaba la posición aparcada); si no hay ninguno, crea uno y lo añade al pool.
    - `CountActiveDebris` sustituye a `GetAllActorsOfClass`. `SpawnDebris` y `LaunchFurniture` usan `GetDebris`.
  - **Arranque sin `RemoveInstances`:** `UprootSet` mueve la instancia arrancada (y su copa o placa) a z = −50 000 con escala 0,001 mediante `UpdateInstanceTransform`. Los índices no cambian, así que el ISM no se reconstruye entero y `GetInstancesOverlappingSphere` ya no la encuentra.
  - De paso, en `OnComponentHit` el nombre del componente golpeado (comparación de texto) solo se mira si el objeto es un árbol.
  - Verificado en PIE:
    - Con `DebrisLifetime` = 6 temporal (restaurado a 40), el número de actores se estabiliza en 26 y coincide con el pool: se reutilizan en vez de crearse.
    - Los 18 activos están a su altura (90, o 160 los árboles).
    - Con arranque forzado de árboles y señales, 29 árboles quedan ocultos sin cambiar el total de instancias, aparecen sus tocones y lo arrancado vuela varios segundos.
    - Sin errores de Blueprint.
  - No verificado: los FPS reales (con el editor en segundo plano va a ~3 FPS).
  — Siguiente paso: el usuario comprueba si desaparecen los tirones y sigue con el playtest de H13.
- **2026-11-17** — El usuario dice que va peor. Pide reducir los árboles a la mitad (D42) y buscar una solución de fondo. Esta vez se midió en vez de suponer:
  - **Método de medición** (para futuras sesiones):
    - Actor `BP_DebugConsole` (en `Blueprints`; no está colocado en el nivel). Al poner su variable `Command` en PIE, ejecuta ese comando de consola.
    - Con él: `stat dumpframe -ms=0.1` (desglose de un fotograma en el log), `t.HitchFrameTimeThreshold 33` + `stat dumphitches` (vuelca cada tirón) y `ProfileGPU`.
    - Para medir con el editor en segundo plano hay que desactivar temporalmente *Editor Preferences > Performance > Use Less CPU when in Background*; si no, va a 3 FPS y los datos no valen. Se restauró al terminar.
  - **Resultados:**
    - GPU: 6–8 ms, sin problema.
    - Hilo de juego: `UpdatePedestrianLOD` 5,9 ms cada 0,25 s (recorría las 1551 alcantarillas en Blueprint) y el Tick de los peatones 3,1 ms (`ManholeTick` en cada fotograma).
    - Tirones: 7 en 60 s. 5 eran del hilo de render, de 33 a 117 ms en «View Visibility». Con experimentos (sin voladores ni arranque: ninguno; con voladores sin arranque: ninguno) se vio que los causaba **el arranque**: al modificar los ISM enormes de mobiliario, Unreal reconstruye su proxy de render, incluidos Lumen, campos de distancia y ray tracing.
    - El resto: el GC del editor (~53 ms cada ~60 s; en el juego empaquetado es mucho menor) y algún `ChangeWind` con arranque (~13 ms).
  - **Cambios:**
    - Árboles a la mitad (`BuildFurniture`, D42).
    - `UpdatePedestrianLOD` obtiene las alcantarillas cercanas con `GetInstancesOverlappingSphere` sobre el ISM `Manholes` (nativo) en vez de recorrer el array.
    - `BP_Pedestrian`: `ManholeTick` cada `PedManholeInterval` (0,1 s), con un desfase aleatorio por peatón.
    - Mobiliario (`Bins`, `Mailboxes`, `Manholes`, árboles, señales, `Stumps`, `Bases`) y mallas de `BP_FlyingDebris`: fuera de Lumen, de los campos de distancia y del ray tracing. Se aplica en BeginPlay (`SetupFurnitureRendering`, llamada desde `ApplyCullDistances`), porque desde el Construction Script lo pisan los valores guardados en la instancia de `L_City`.
  - **Medido después:**
    - Hilo de juego a 16,6 ms (tope de 60 FPS del editor): mundo ~4,5 ms, peatones ~1 ms, voladores ~0,5 ms.
    - En 60 s de juego normal, 1 tirón (el GC del editor) frente a 7 antes.
    - Con 3 arranques forzados, ningún tirón de render: el arranque cuesta ~13 ms en el hilo de juego.
    - Un peatón colocado sobre una alcantarilla sigue cayendo.
  - **Pendiente u opcional:**
    - El reinicio del nivel tarda ~0,9 s, sobre todo en crear los ~20 000 cuerpos físicos del mobiliario.
    - El GC del editor se podría repartir con `gc.AllowIncrementalReachability`.
    - El arranque (~13 ms) se podría trocear entre varios fotogramas.
  — Siguiente paso: el usuario comprueba el rendimiento jugando y sigue con el playtest de H13.
- **2026-11-17** — Playtest: ya va fluido, pero casi no se ven objetos volando.
  - Causa: la corrección de H13 en `SpawnDebris` (el barrido ya detecta edificios y mobiliario) descartaba cada aparición que caía sobre una manzana. Antes del arreglo aparecían todas, algunas dentro de los edificios.
  - Arreglo: el punto de aparición (a sotavento + desvío) se lleva a la línea de calle más cercana (calles en −mitad + k·`Pitch`), con un desvío lateral aleatorio de hasta media calle − radio − 100, para no tocar aceras, mobiliario ni árboles. Así, el barrido casi nunca falla.
  - Medido:
    - Con trazas sobre `L_City` y 150 puntos al azar: 98 libres con el método anterior y 150 con el nuevo.
    - En PIE con el jugador congelado: 57 objetos activos a los 32 s de juego (~1,8/s de 2/s posibles con `DebrisInterval` 0,5).
  — Siguiente paso: playtest del usuario de H13.
- **2026-11-17** — Playtest: el rendimiento y la cantidad de objetos van bien. El tronco de los árboles voladores atraviesa al jugador y el empujón del árbol es exagerado. Cambios:
  - **Tronco con colisión:**
    - En `Setup`, si el tipo es árbol, `DebrisMesh2` pasa a perfil `PhysicsActor` con *Simulation Generates Hit Events*; queda soldado al cuerpo físico de `HitSphere`. En los demás tipos, `NoCollision`.
    - Para que el tronco gire con el cuerpo, el giro del árbol ya no rota solo la malla: es velocidad angular física en yaw (±40 °/s, permitida por el plano XY). El Tick no rota la malla de los árboles.
    - Los demás tipos ponen la velocidad angular a 0, porque el pool reutiliza actores.
  - **Golpes del tronco:** la lógica de `OnComponentHit` pasa a la función `HandleHit(OtherActor, OtherComp, ImpactPoint)`, que llaman tanto el choque de `HitSphere` como el de `DebrisMesh2`.
  - **Orientación al aparecer:** `GetDebris` y `Activate` reciben `Yaw`. Los voladores aparecen con el tronco a lo largo de la calle; los árboles arrancados, con el tronco hacia el tocón (contra el viento). Así el tronco no aparece metido en una fachada.
  - **Empuje:** nuevo `DebrisPushHugeMult` = 0,6; el golpe del árbol pasa de 3500 a 2100 sin cambiar su peso (sigue siendo 10 para la física).
  - Verificado en PIE con `DebrisHugeChance` = 1 temporal (restaurado a 0,1):
    - Los árboles voladores tienen el tronco con colisión, giran en yaw y mantienen la altura (160).
    - Una traza vertical a 2,5 m del centro, en la dirección del tronco, choca a z ≈ 175 (la parte alta del tronco). En el lado opuesto y en perpendicular llega al suelo.
    - El jugador congelado recibió un empujón de ~1940.
    - Sin errores de Blueprint.
  - No verificado: que ese golpe fuera del tronco y no de la esfera; ni cómo se siente al jugar.
  — Siguiente paso: playtest del usuario.
- **2026-11-17** — El usuario confirma que va bien. H13 cerrado.
  — Siguiente paso: decidir el siguiente hito.
- **2026-11-17** — Conversación con el usuario sobre el arte (sin cambios en el proyecto de Unreal). Decisiones D43–D46: el usuario hace el arte en Blender, rig con capas procedurales, peatones al azar y unas 2 semanas de plazo. Se añade §12 (Arte) y los hitos H14–H17, propuestos y pendientes de confirmar.
  — Siguiente paso: el usuario confirma §12 y responde A1–A4; después, H14.
- **2026-11-17** — El usuario responde A1, A2 y A4: edificios altos con desvanecido (D47), kit por piezas con decals de normales (D48) y peatones sin paraguas que corren tapándose la cabeza o sujetándose el sombrero (D49). §12 actualizada. Quedan A3 (estilo) y A5 (altura).
  — Siguiente paso: A3 y A5; después, H14.
- **2026-11-17** — El usuario responde A3 (estilo, D50) y A5 (alturas, D51), decide que la dirección de arte es suya (D52) y pide probar la lluvia como indicador del viento en lugar de las rayas (D53, provisional). Se añade H18 con la especificación.
  — Siguiente paso: H18; después, H14.
- **2026-11-17** — Se apunta en §12.3 el uso de Blender MCP para las tareas técnicas del pipeline. El usuario lo instalará otro día.
- **2026-11-18** — Conversación con el usuario sobre personajes y gameplay (sin cambios en el proyecto de Unreal). Decisiones D54–D60: una sola malla por personaje con accesorios estáticos y manos de bola; prota más alto y delgado con el mismo esqueleto, chaqueta corta y bufanda al viento; lista de animaciones; victoria entrando en el edificio; meta en una puerta; tiempo bala que también frena al prota; caída y resbalón estéticos de peatones. Actualizados H14, H15 y H17, §12.5 y §12.7; nuevo H19. El usuario hará H14 paso a paso supervisado por el agente con Blender MCP.
  — Siguiente paso: H14 (y H18 cuando el usuario quiera); después, H19.
- **2026-11-19** — Conversación con el usuario (sin cambios en el proyecto de Unreal). Decisión D61: escalada de caos con el tiempo, con el balance actual como punto medio. Nuevo H20 con la propuesta de implementación (`GetChaos`, `C_Chaos`, `S_Ramp` en `DA_GameTuning`) y rampas adaptadas a los parámetros reales. Para cuando el arte esté implementado o en proceso.
  — Siguiente paso: H14 (y H18); después, H19. H20 más adelante. Pendiente: pregunta sobre `ShiftGustStrength` en H20.
- **2026-11-19** — Instalado y conectado Blender MCP (§12.3): `uv`, Python 3.12 oficial, addon en Blender 5.3 y servidor `blender` en `.mcp.json`. Verificado leyendo la escena. El usuario guarda la escena de inicio como `ArtSource/TestHuman.blend`. Sin cambios en el proyecto de Unreal.
  — Siguiente paso: H14, paso 1 (unidades y orientación).
- **2026-11-20** — H14 en Blender (`ArtSource/TestHuman.blend`), vía Blender MCP:
  - **Paso 1 hecho:** Metric, *Unit Scale* 0,01, centímetros; recorte de la vista a 0,1 cm–1 km. Colección `Guides` (sin render ni selección): `Guide_Hero_r34_h176` y `Guide_Pedestrian_r30_h160`, medidos en Unreal (cápsula del jugador 34 × 88, del peatón 30 × 80), y la flecha `Guide_Front_-Y`.
  - **Paso 2:** el agente hizo un muñeco de cajas con el modificador Skin, pero **el usuario prefiere modelar él los personajes**. El muñeco queda en la colección `Agent_Placeholder`, desactivada. El agente pone de referencia el boceto del usuario (`ArtSource/Reference/IMG_0660.jpg`) como imagen `Ref_Front` en la colección `Reference`: plano frontal, detrás (y = 60), solo en ortográfica, al 50 % y escalada para que el peatón de abajo a la derecha mida 160 cm, centrado y con los pies en z = 0. El usuario modela primero el peatón (`SK_TestHuman`); el prota sale después estirando su armature (paso 4).
  — Siguiente paso: el usuario modela; después, paso 3 (rig).
- **2026-11-20** — H14, pasos 2 y 3 en `ArtSource/TestHuman.blend`:
  - **Paso 2 (usuario):** el usuario modela el peatón `SK_TestHuman` (160 cm, pose A, una malla con Mirror, manos y cabeza de esfera dentro de la malla). El agente revisa topología y loops: codos y rodillas con tres loops a unos 2 cm, un loop en el antebrazo cerca de la muñeca. El agente borra la mitad −X de la cabeza, que el Mirror duplicaba.
  - **Paso 3 (agente):** borrado el muñeco descartado, Mirror aplicado. Armature `root` (objeto; en Unreal hace de hueso raíz) con los 19 huesos de §12.5 desde `pelvis`, colocados según la malla del usuario; codos un poco hacia atrás y rodillas hacia delante, para que doblen bien con IK. Pesos automáticos sin vértices sueltos; cabeza y manos al 100 % a `head` y `hand_l/_r`. Poses de prueba (brazos arriba, zancada, giro de torso de 50°) sin roturas a simple vista. Pesos pequeños (≤ 0,13) del muslo contrario en la entrepierna y de `thigh` en la cintura (z ≈ 104). Pose restaurada.
  — Siguiente paso: el usuario revisa el rig en Pose Mode; después, paso 4 (`SK_TestHero`).
- **2026-11-20** — El usuario da por bueno el rig. **H14, paso 4 (agente, con el visto bueno del usuario):** `SK_TestHero` es una copia estirada del peatón (solo de prueba; el prota de verdad, en H15): malla y armature duplicadas, ×1,1 de alto y ×0,9 de ancho y fondo; cabeza y manos solo desplazadas para que no se deformen. Mide 174 cm. Armature `root.001` (Blender no deja dos objetos con el mismo nombre; **al exportar hay que renombrarla a `root`**), mismos 19 huesos y nombres, en la colección `TestHero` y desplazada a x = 100. El primer estirado escaló dos veces la cabeza de los huesos unidos a su padre y los huesos no cuadraban con la malla; corregido recolocándolos desde el peatón original (error 0). Los dos muñecos deforman bien con las mismas poses. Después, a petición del usuario, se recolocan `thigh`, `calf` y `foot` en los dos rigs según el centro medido de cada pierna (cadera en x = 8,5, rodilla 13, tobillo 16 en el peatón; el prota, igual ×0,9 / ×1,1). Los pesos no se recalculan.
  — Siguiente paso: paso 5 (`A_Walk` y `A_HoldUmbrella`, las anima el usuario).
- **2026-11-20** — H21 (D62–D64) implementado vía Unreal MCP:
  - **Tuning (PowerUps, Partida):** `PickupChance` 0,125, `PickupWeight*` (cinco tipos), `FreezeDuration`, `LightDuration`, `LightWindMult`, `LightPushMult`, `PushPowerRadius`, `PushPowerSpeed` y `GoalWalkInTime`. Se quitó `PickupTimeShare`. Valores en §4.4.
  - **Materiales:** `MI_PickupFreeze` (blanco azulado), `MI_PickupPush` (naranja) y `MI_PickupLight` (verde lima), hijos de `M_PickupGlow`. Colores provisionales: los decide el usuario (D52).
  - **`BP_Pedestrian`:** `SetPickup` con tipos 1–5; `SetPedFrozen(b)` pone su `CustomTimeDilation` a 0 o 1; `PushTick` no empuja si está congelado.
  - **`BP_FlyingDebris`:** `FreezeDebris(b)` guarda la velocidad lineal y angular, las pone a 0 y las restaura al soltar; rama al principio del Tick que, si `bFrozen`, solo llama a `FrozenTick` (velocidad 0). `ApplyBlast(Impulse)` suma un impulso (a `FrozenVel` si está congelado). `ApplyKindScale` (al final de `Setup`) escala papelera, buzón y señal arrancados con `BinScale`/`MailboxScale`/`SignScale` del generador.
  - **`BP_CityGenerator`:**
    - `FreezeWorld(Duration)` / `UnfreezeWorld`: congela peatones y voladores, pausa el temporizador de `SpawnDebris` y lo reanuda al terminar. `PushAround(Center)` aplica `ApplyPush`/`ApplyBlast` hacia fuera a los peatones activos y voladores a menos de `PushPowerRadius`.
    - `RollPickup`: sorteo por pesos; la tirada se guarda en `PickupRoll` (si no, el nodo aleatorio se evalúa varias veces, como pasó con `SpreadRoll`).
    - `PlaceGoal` reescrito: hasta 80 intentos de `RandomStreetPoint` a 500–560 m; desde el centro de la calle lanza una traza horizontal a 1,8 m hacia un lado y acepta si choca con un ISM `Buildings*` a menos de media calle + `GoalMaxSetback` (400). La puerta se coloca en el punto de impacto mirando a la calle. Si no encuentra fachada, vuelve a la calle como antes.
    - **Herramienta (D64):** el Construction Script llama a `RebuildCity` (el mismo cuerpo de antes más `ScaleStreetProps`). Variables nuevas editables (categoría *Mobiliario*): `FurnitureChance`, `BinShare`, `TreeChance`, `SignChance` (sustituyen a los números fijos 0,3, 0,6, 0,375 y 0,5) y `BinScale`, `MailboxScale`, `TreeScale`, `SignScale`. `AddTree`/`AddSign` usan la escala; papeleras y buzones se reescalan tras generar (`ScaleISM`).
  - **`BP_PlayerCharacter`:** `bHasPush`, `WindMult`, `PushMult`, `FreezeEnd`, `LightEnd`. `TryPickup` con los cinco tipos (Shift Wind y Empuje solo si el hueco está libre). `ShiftStart` lanza `UsePush` si llevas Empuje (sonido de ráfaga, temblor de cámara y «EMPUJE»). `ApplyPush` multiplica por `PushMult`; en el Tick, `WindVel` se multiplica por `WindMult` (nodo insertado, no se reescribió el EventGraph). `EndLight` vuelve a 1. `DebugPickup(Type)`: solo para pruebas con `ke * DebugPickup N`, porque `ke` no llama funciones con valor de retorno.
  - **`BP_HUD_Paraguas.DrawPowerUps`:** hueco de habilidad cian (Shift Wind, ahora con segundos enteros) o naranja «EMPUJE»; «QUIETOS n» y «LIGERO n» bajo el contador.
  - **`BP_Goal`:** `GoalPole` es ahora la puerta (cubo de 30 × 160 × 240 en la fachada), `GoalPad` la alfombra delante (260 × 300) y el trigger cubre esa zona. Al entrar: `GoalReached` y el prota anda hasta la puerta en `GoalWalkInTime` y se oculta. Los valores se pusieron también en la instancia de `L_City`, que guardaba los antiguos.
  - **`Tools/EUW_LevelDesign`** (guía en §13).
  - Verificado en PIE (con el jugador quieto por `CustomTimeDilation` = 0 y valores temporales restaurados):
    - Meta en una fachada a 541 m tras 17 intentos; una traza hacia dentro choca con el edificio y hacia fuera hay 8 m libres. En otra partida, a 560 m por el borde envolvente.
    - 12 portadores de 120, de varios tipos. El jugador cogió solo un Empuje al moverse.
    - Quietos: los 43 voladores activos con `bFrozen` y los peatones a dilatación 0; posiciones idénticas en dos lecturas; al soltar, recuperan su velocidad.
    - Empuje: se gasta y aparta a los peatones cercanos (de 4,6 a 11,4 m y de 8,3 a 20 m en un instante).
    - Ligero: `WindVel` 379 frente a 189,5 esperado sin él (×2) y `PushMult` 2; vuelve a 1 al terminar.
    - Meta: `bWon`, el prota acaba a 30 cm de la puerta, mirando al edificio y oculto.
    - Herramienta: con papeleras ×2 su escala pasa de 0,5 a 1 y la altura de 45 a 90; con `FurnitureChance` 0,35 salen la mitad; al restaurar, los mismos números que antes (6649 papeleras, 4220 buzones, 5023 árboles, 664 señales).
    - Sin errores de Blueprint en ejecución.
  - No verificado:
    - El aspecto de la puerta, los iconos y los colores: la captura solo ve el mundo del editor.
    - El panel abierto de verdad (compila, pero no se puede lanzar un Editor Utility Widget desde el agente).
    - Cómo se sienten el empuje (2000 uu/s en 10 m) y el ligero.
  - Notas:
    - La meta usa la distancia por el borde envolvente, como antes (D22); el indicador (D18) apunta en línea recta y puede marcar más de 560 m.
    - Al añadir variables a un Blueprint con instancias en el nivel, la instancia las recibe a 0, no con el valor por defecto: hubo que ponerlas a mano en `L_City` (si no, papeleras a escala 0 y sin árboles).
    - Los árboles arrancados vuelan con el tamaño de siempre (`DebrisHugeRadius`), aunque `TreeScale` cambie el árbol fijo.
  — Siguiente paso: playtest del usuario de H21.

- **2026-11-20** — Playtest de H21 (primeras impresiones del usuario). Cambios vía Unreal MCP:
  - **Objetos que aparecían de golpe en las esquinas de la pantalla:** los voladores nacían a 20 m (dentro del encuadre) y los peatones se ocultaban a 35 m. En `DA_GameTuning`: `DebrisSpawnDistance` 2000 → 3500, `DebrisDespawnDistance` 4500 → 6000, `PedActiveRadius` 3500 → 4500, `PedRecycleRadius` 6000 → 7000 y `CullDistanceProps/Trees/Buildings` 5000/6000/7000 → 6500/7500/8500.
  - **Atajos de debug 1–5:** `BP_PC_Paraguas.DebugKeysTick` (llamado en el Tick tras `HandleShift`, insertado sin reescribir el EventGraph) da el power-up con las teclas 1 tiempo, 2 Shift Wind, 3 Quietos, 4 Empuje y 5 Ligero, mediante `BP_PlayerCharacter.DebugPickup`, que ahora sustituye la habilidad que lleves (salvo con Shift Wind activo). Interruptor `bDebugKeys` (categoría *Debug*, activado) en el controlador: **apagarlo antes de entregar el juego**.
  - Verificado en PIE: distancias de dibujado aplicadas, 38 peatones activos, voladores entre 5 y 29 m del jugador, sin errores. No verificado: las teclas (el agente no puede pulsarlas) ni el coste de rendimiento de los radios mayores (≈ 1,65 veces más peatones activos).
  — Siguiente paso: el usuario sigue con el playtest de H21.

- **2026-11-20** — Tiempo bala más marcado (D59, lo que quedaba de H19), a petición del usuario, vía Unreal MCP:
  - Tuning (PowerUps): `ShiftPlayerSpeedScale` 0,5, `ShiftFOVScale` 0,85 y `ShiftZoomSpeed` 6.
  - `BP_PlayerCharacter`: variable `MoveScale` (1 por defecto); `ShiftStart` la pone a `ShiftPlayerSpeedScale` y `ShiftRelease` a 1. En el Tick, la velocidad objetivo (`Facing·BaseSpeed + WindVel + PushVel`) se multiplica por `MoveScale` antes del `VInterpTo` (nodo insertado). El giro no cambia porque la dilatación del prota sigue compensando el tiempo bala.
  - `ZoomTick` (llamado desde `ShiftUpdate`, cada fotograma): interpola el FOV de `TopDownCamera` hacia `BaseFOV × ShiftFOVScale` mientras Shift Wind está activo y vuelve a `BaseFOV` (90) al soltar, con el delta real (sin la dilatación global).
  - Verificado en PIE: con Shift mantenido, velocidad 73,4 frente a 146,9 de objetivo sin el efecto (×0,5), FOV 76,5; al soltar, `MoveScale` 1, dilatación 1 y FOV 90. Sin errores. `ShiftMaxHold` se subió a 60 para la prueba y se restauró a 3.
  - No verificado: la sensación con mando y teclado reales.
  — Siguiente paso: playtest del usuario y commit.
- **2026-11-20** — El usuario confirma que todo funciona: H21 cerrado y commit. Recordatorio: apagar `bDebugKeys` en `BP_PC_Paraguas` antes de entregar.
  — Siguiente paso: H14 paso 5 y H18; el compañero prueba el panel.

- **2026-11-20** — El panel no ofrecía *Run Editor Utility Widget*: se había creado con `UMGToolSet.CreateWidgetBlueprint` (padre `EditorUtilityWidget`), que da un *Widget Blueprint* normal, y esa opción solo existe en los *Editor Utility Widget Blueprint*. Se rehízo con `BlueprintTools.create` (tipo `EditorUtilityWidget`), con el mismo árbol, funciones y botones, y el mismo nombre y ruta. También se añadió el índice al principio del GDD.
  — **Nota para agentes:** para crear un Editor Utility Widget, usar `BlueprintTools.create`, no `UMGToolSet.CreateWidgetBlueprint`.

- **2026-11-20** — Decisión D65: cerrar el paraguas es la habilidad Shift Wind (resuelve D7). H18 (lluvia) implementado vía Unreal MCP:
  - **`VFX/NS_Rain`**, duplicado de `NS_WindStreaks` (el emisor se sigue llamando `Streaks`): CPU, espacio de mundo, caja de 36 × 36 × 10 m, sprites alineados con la velocidad (6–9 × 90–160 uu), sin sombras. Variables de usuario `User.RainVelocity`, `User.RainSpawnRate` y `User.RainLifetime`. La velocidad se pone al nacer (`AddVelocity`) y además **en cada fotograma** con un módulo *Set Parameters* (`Particles.Velocity` = `User.RainVelocity`) tras `SolveForcesAndVelocity`, así las gotas que ya caen giran con el viento.
  - **`Materials/M_Rain`** (translúcido, sin iluminación, para sprites de Niagara): emisivo = `Tint` × color de partícula × `Brightness`; opacidad = alfa × `Opacity` × máscara esférica (bordes suaves). **`MI_Rain`** es la instancia para ajustar a mano (`Brightness` 2,5, `Opacity` 0,6, `Tint` azul claro).
  - **`BP_PlayerCharacter`**: componente `RainFX` (rotación absoluta, sin autoactivar) y `RainTick`, llamado cada fotograma desde `ShiftUpdate` (como `ZoomTick`). La primera vez activa la lluvia o las rayas según `bRainShowsWind`. Después pone `User.RainVelocity` = viento × `RainWindFactor` + caída, la vida (1100 / caída) y el ritmo, y coloca la caja a 6 m de altura, desplazada contra el viento (`RainUpwindShift`).
  - Verificado en PIE: `User.RainVelocity` coincide con el viento × 2,5 (−196,7; 1231,3 con viento de 499), lluvia activa y rayas apagadas, sin errores. En la primera captura las gotas (1,5–2,5 uu) no se veían a la distancia de la cámara; se ensancharon y se subieron brillo y densidad. En la segunda se ven claras e inclinadas.
  - No verificado: rendimiento (unas 3700 partículas en CPU) y la opinión del usuario sobre si la lluvia basta para leer el viento (D53, provisional). Opcional sin hacer: salpicaduras y lluvia más densa con ráfagas fuertes.
  - Nota para agentes: `EditorAppToolset.CaptureEditorImage` **sí** captura la vista de juego durante PIE (`CaptureViewport` no).
  — Siguiente paso: el usuario prueba la lluvia frente a las rayas (`bRainShowsWind`).
- **2026-11-20** — El usuario ajusta los parámetros de lluvia a su gusto y pide gotas a la mitad: `Sprite Size Min/Max` de `NS_Rain` pasan a 3 × 45 / 4,5 × 80 uu (antes 6 × 90 / 9 × 160). Se editan en `NS_Rain` → emisor `Streaks` → *Particle Spawn* → *Initialize Particle* → *Sprite Attributes*.
- **2026-11-20** — Playtest de la lluvia: las gotas no se veían paralelas y parecía que caían hacia un punto del suelo; además había huecos. Valores del usuario: `RainFallSpeed` 2000, `RainWindFactor` 5.
  - **Causa de la convergencia:** perspectiva. Las gotas sí son paralelas en el mundo, pero son líneas casi verticales vistas desde una cámara inclinada (−60°), y convergen hacia el punto del suelo bajo la cámara.
  - **Arreglo:** el sprite ya no se alinea con su velocidad (`CustomAlignment` en el renderer). `RainTick` calcula `User.RainAlign` = dirección de la lluvia menos su componente en la dirección de `TopDownCamera` (normalizada), es decir, proyectada en el plano de la cámara, y el módulo *Set Parameters* la copia a `Particles.SpriteAlignment` en cada fotograma. Las rectas paralelas al plano de imagen se ven paralelas en pantalla.
  - **Huecos:** la caja de aparición (36 m) no llegaba a las esquinas de arriba del encuadre; pasa a 50 × 50 × 10 m y `RainSpawnRate` de 5000 a 9600 para mantener la densidad (≈ 5300 partículas en CPU).
  - Verificado con una captura en PIE: todas las gotas paralelas y el encuadre cubierto, sin errores.
- **2026-11-20** — El usuario prueba la alineación proyectada y **no le convence**: con el viento hacia arriba de la pantalla las gotas se ven tumbadas y sigue notándose que caen hacia un punto (lo que converge es también el *movimiento* de las gotas, no solo su orientación). **Revertido** a lo anterior: `VelocityAligned`, caja de 36 m, `RainSpawnRate` 5000 y `RainTick` sin `RainAlign`. La variable de usuario `User.RainAlign` sigue en `NS_Rain` sin usarse (la herramienta no la deja borrar). Pendiente: elegir otra técnica.
- **2026-11-20** — El usuario elige la **lluvia en el plano de la cámara** (opción A de tres: A plano de cámara, B capa sobre la pantalla, C lluvia casi horizontal con salpicaduras). Implementado:
  - Las gotas ya no caen hacia el suelo: su velocidad es paralela a la pantalla, `RainVelocity` = viento × `RainWindFactor` proyectado en el plano de la cámara (sin su componente en la dirección de `TopDownCamera`) − «arriba» de la cámara × `RainFallSpeed`. Como movimiento y orientación (sprites alineados con la velocidad) son paralelos al plano de imagen, todas las gotas se ven paralelas con cualquier viento y conservan la profundidad (las cercanas, más grandes y rápidas). No «aterrizan» en el suelo; las que quedan detrás del suelo o de un edificio se ocultan solas.
  - Caja de aparición orientada como la cámara (`RainFX` toma su rotación): de 7 a 26 m de profundidad (19 m de grosor, centro a 16,5 m), y de ancho y alto 52 × 30 m (lo que se ve a 26 m) más el recorrido de una gota en su vida. Se desplaza contra el movimiento medio recorrido (`RainUpwindShift`). Tamaño por la nueva variable de usuario `User.RainBoxSize`.
  - `RainFallSpeed` pasa a ser la velocidad de caída **en pantalla**. Nuevo `RainDropLifetime` (0,6 s) en *Lluvia*; ya no se usa la vida 1100 / caída.
  - Verificado en PIE: con el viento forzado hacia arriba de la pantalla (+X, 600), gotas verticales y paralelas, sin tumbarse (con `RainWindFactor` 5 el viento casi anula la caída y suben despacio). La velocidad que recibe Niagara cuadra con la fórmula (−2092; −1214; −1208 con viento de 261 a −112°). Sin errores.
  - No verificado: cómo se ve en movimiento. Con la caja nueva la densidad aparente es menor (la superficie cubierta es ~2,4 veces mayor); si se ve escasa, subir `RainSpawnRate`.
- **2026-11-20** — El usuario descarta también la opción A: con viento hacia el norte (arriba de la pantalla) la lluvia solo cae más lenta y queda raro. **Vuelta a la primera versión de H18:** caja horizontal de 36 × 36 × 10 m a 6 m de altura sobre el jugador, desplazada contra el viento y sin rotación; gotas que caen de verdad (viento × `RainWindFactor` + caída vertical `RainFallSpeed`), alineadas con su velocidad. Se mantienen los valores del usuario (caída 2000, factor 5, 5000 gotas/s) y las gotas a la mitad (3 × 45 / 4,5 × 80). Se quitó `RainDropLifetime`. `User.RainAlign` y `User.RainBoxSize` quedan en `NS_Rain` sin usarse. Verificado en PIE: velocidad (−1458; 353; −2000) con viento de 300, rotación 0, sin errores.
  — Queda abierto: la convergencia por perspectiva de la primera versión. Opciones no probadas: B (capa sobre la pantalla) y C (lluvia casi horizontal con salpicaduras).
- **2026-11-20** — Se descarta caer «en el ángulo de la cámara»: toda dirección que no sea paralela al plano de la imagen tiene punto de fuga, y en ese caso estaría en el centro de la pantalla. El usuario pide probar la **C** y, si no convence, la vertical actual más las rayas de viento de H4. Implementada la C con interruptor:
  - Tuning (*Lluvia*): `bRainHorizontal` (activado = modo C; desactivado = la vertical de antes, intacta), `RainHorizontalFall` 300 y `RainHorizontalLife` 1,2 s.
  - `RainTick`: en modo C la velocidad es viento × `RainWindFactor` en horizontal + caída de `RainHorizontalFall`. Caja de 52 × 52 × 6 m (por `User.RainBoxSize`) centrada a 3 m de altura y desplazada contra el viento media vida. En modo vertical, todo como antes (caja de 36 × 36 × 10 m a 6 m).
  - Verificado en PIE con capturas: con viento norte, rayas hacia arriba de la pantalla; con viento este, rayas horizontales hacia la derecha. En los dos casos, paralelas y cubriendo el encuadre. Velocidad (1485; 212; −300) con viento de 300 casi al norte. Sin errores.
  - Sin hacer todavía: salpicaduras en el suelo (si la C convence).
- **2026-11-20** — El usuario sigue con la C. Pide salpicaduras y que las gotas vayan **siempre a la misma velocidad**: solo importa leer la dirección del viento, no su fuerza.
  - Tuning (*Lluvia*): `RainHorizontalSpeed` 1500 (velocidad fija de las gotas en modo C; `RainWindFactor` ya solo afecta al modo vertical) y `RainSplashRate` 800.
  - `NS_Rain` tiene un segundo emisor, **`Splashes`** (plantilla `Minimal`, CPU, espacio de mundo):
    - `SpawnRate` = `User.SplashRate`.
    - `ShapeLocation`: caja de 52 × 52 m y 1 uu de alto; *Offset Mode* = Default, *Offset* = `User.SplashOffset`, que la baja al suelo (z ≈ 3) y anula el desplazamiento contra el viento de la lluvia.
    - Vida aleatoria de 0,12–0,25 s, alfa 0,7, tamaño aleatorio de 12–26 uu, material `MI_Rain` (borde redondo por la máscara esférica) y sin sombras.
    - En los tejados no hay salpicaduras y las de debajo de los edificios quedan ocultas.
  - `RainTick`: en modo C, velocidad = dirección del viento × `RainHorizontalSpeed`. Pone `User.SplashRate` y `User.SplashOffset`.
  - Verificado en PIE: velocidad horizontal de 1500 con viento de 265, 302 y 600 (dirección igual a la del viento), salpicaduras configuradas a 800/s en el suelo, sin errores.
  - No verificado: el aspecto de las salpicaduras (las capturas fallaron porque la ventana del editor no estaba visible). No tienen fundido: aparecen y desaparecen de golpe en 0,12–0,25 s.
- **2026-11-20** — Las salpicaduras parpadeaban: se añade **fundido por edad** en `M_Rain`. La opacidad se multiplica por `saturate(min(t, 1 − t) × FadeSharpness)`, con `t` = `Particle Relative Time` (la edad normalizada que el renderer de Niagara pasa en `Particles.NormalizedAge`). Así suben al nacer y bajan al morir.
  - `MI_Rain` (gotas): `FadeSharpness` 10, fundido en el 10 % inicial y final de la vida, para que tampoco aparezcan de golpe.
  - Nueva **`MI_RainSplash`**, hija de `MI_Rain` (hereda color y brillo): `FadeSharpness` 2,5, fundido largo. Es el material del emisor `Splashes`, cuya vida pasa a 0,2–0,4 s para que se aprecie.
  - Verificado: material y Niagara compilan, captura en PIE con gotas paralelas y salpicaduras suaves en el suelo, sin errores. No verificado: el fundido en movimiento.
- **2026-11-20** — El usuario da por buena la lluvia: **H18 cerrado** (D53 confirmada, D66). La lluvia vertical sigue disponible con `bRainShowsWind` activado y `bRainHorizontal` desactivado; las rayas de H4, con `bRainShowsWind` desactivado.
  — Siguiente paso: el compañero prueba el panel; H14 paso 5.
- **2026-11-20** — Decisión D67: ciclos de piernas compartidos (`A_Walk`, `A_Run`; `A_Brace` solo si hace falta) y poses de torso propias. Actualizados §12.5 y H14. En `TestHuman.blend`, las acciones `A_Walk` (fotogramas 1–12, con la pose de reposo en 1 y 13) y `A_HoldUmbrella` (fotograma 1) pasan al peatón (`root`), con *fake user*; 24 fps. El agente da al usuario un tutorial básico de animación en Blender.
  — Siguiente paso: el usuario anima `A_Walk` y `A_HoldUmbrella`; el agente las revisa.
- **2026-11-21** — H14, paso 5: el usuario anima `A_Walk` sobre el peatón (contactos en 1 y 7, paso en 4 y 10; pelvis de 78 a 88 cm). El agente lo revisa y copia el fotograma 1 en el 13 para cerrar el ciclo (9 curvas). El usuario deja como están: pies hundidos hasta 2,5 cm en los contactos, pie apoyado a velocidad no constante (posible patinazo; se mira en Unreal), balanceo vertical de 9 cm y zancada de 83 cm.
  — Siguiente paso: el usuario anima `A_HoldUmbrella`.
- **2026-11-21** — El usuario anima `A_HoldUmbrella` (fotograma 1): brazo derecho medio extendido delante, mano a la altura del hombro (≈ 125 cm) y codo doblado unos 65°; torso inclinado 6°. El agente la revisa. Propuesta del usuario apuntada en §12.6, capa 4: el viento desplaza el paraguas y el IK estira o encoge el brazo. En la capa 2, la pose de torso solo se aplica al brazo derecho (y poco a la columna), para no congelar el brazo izquierdo del ciclo.
  — Siguiente paso: H14, paso 6 (`SK_Umbrella`).
- **2026-11-21** — H14, paso 6: el usuario modela el paraguas (cúpula de 8 varillas con gajos, 129 cm de diámetro, sin grosor; mango de 94 cm) y pone el origen en la empuñadura. El agente lo renombra a `SK_Umbrella`, lo pasa a la colección `Umbrella` (estaba en `Guides`, que no se renderiza) y genera la shape key `Closed` por script: cada vértice de la cúpula baja pegado al mango a la misma distancia del vértice superior, con un pequeño abombado y pliegues entre varillas. `Open` es la forma base (*Basis*); en Unreal solo se importa `Closed` como morph target. A medio valor se ve como un paraguas cerrándose. La cúpula necesitará material de dos caras.
  — Siguiente paso: hueso único del paraguas; después, paso 7 (`SM_TestHat`).
- **2026-11-21** — Hueso del paraguas: armature `Armature` con un solo hueso `umbrella` en la empuñadura (origen del paraguas), apuntando por el mango hacia arriba. Malla emparentada con todos los vértices al 100 % en `umbrella` y modificador Armature, compatible con la shape key `Closed`. Probado: al girar el hueso, el paraguas lo sigue entero; en reposo vuelve a su sitio. **El objeto se llama `Armature` a propósito** (excepción a §12.3): Unreal descarta un objeto con ese nombre y deja `umbrella` como único hueso; con otro nombre añadiría un hueso raíz de más.
  — Siguiente paso: paso 7 (`SM_TestHat`).
- **2026-11-21** — H14, paso 7: el agente crea `SM_TestHat`, una caja de 24 × 24 × 10 cm con el pivote en el centro de la base, en la colección `Accessories` y apoyada en la cabeza del peatón en reposo (z = 159). Es una malla estática sin hueso ni pesos: en Unreal se engancha a un socket de `head`.
  — Siguiente paso: paso 8 (exportar a `Content/Paraguas/Meshes/Characters/Test`).
- **2026-11-21** — H14, paso 8, vía Blender MCP y Unreal MCP:
  - **Exportado** a `ArtSource/Export/Test/` (FBX con «FBX Units Scale», sin leaf bones, sin aplicar modificadores para conservar las shape keys, armature en pose de reposo). Las animaciones se exportan **con la malla** (la herramienta de Unreal no importa un FBX sin malla) y `A_Walk` con los fotogramas 1–13, para que el último sea igual al primero y el ciclo no salte. `SK_TestHero` se exporta renombrando su armature a `root` y llevándola al origen solo durante la exportación. Ojo: un objeto en una colección oculta no se puede seleccionar y sale un FBX vacío.
  - **Importado** en `/Game/Paraguas/Meshes/Characters/Test`: `SK_TestHuman` (crea el esqueleto, renombrado a `/Game/Paraguas/Meshes/Characters/SKEL_Human`; `root` + 19 huesos, 160 cm), `SK_TestHero` con `SKEL_Human` (174 cm), `A_Walk` (13 fotogramas, 0,5 s) y `A_HoldUmbrella` con `SKEL_Human` (se borran las mallas sobrantes), y `SM_TestHat` (24 × 24 × 10, pivote en la base). Sin materiales.
  - **`SK_Umbrella` pendiente:** la herramienta de importación de Unreal MCP no activa los morph targets y `Closed` no entraba (el FBX sí la lleva; comprobado reimportándolo en Blender). Se borra y lo importa el usuario a mano con *Import Morph Targets*.
  - Sin hacer: retargeting de traslación en `SKEL_Human`.
  — Siguiente paso: el usuario importa `SK_Umbrella`; después, retargeting y `ABP_Human`.
- **2026-11-21** — El usuario importa `SK_Umbrella` a mano (Interchange, con *Import Morph Targets* y *Convert Static Meshes with Morph Targets to Skeletal*). Comprobado: morph target `Closed`, un solo hueso `umbrella`, origen en la empuñadura y tamaño correcto (129 cm de diámetro). Crea `SK_Umbrella_Skeleton` y `SK_Umbrella_PhysicsAsset` (este no se usa). **Paso 8 de H14 hecho.**
  — Siguiente paso: retargeting de traslación en `SKEL_Human` y `ABP_Human` (agente).
- **2026-11-21** — H14, parte de Unreal (agente, vía Unreal MCP), primera tanda:
  - **`MPC_Wind`** (`/Game/Paraguas/Materials`): `WindDir` (vector), `WindStrength` y `WindStrength01` (fuerza / `StrengthMax`). `BP_WindManager` los actualiza cada fotograma con la nueva función `UpdateMPC`, llamada en el tick tras `UpdateTransition`.
  - **`M_Umbrella`**, material de prueba con viento: dos caras, parámetro `Color`, y World Position Offset que hace aletear la tela en la dirección del viento, proporcional a `WindStrength01` × `FlutterAmp` (5) y a la distancia al mango (el mango no se mueve). Asignado a `SK_Umbrella`.
  - **Sockets:** `UmbrellaSocket` en `hand_r` de `SK_TestHero` y `HatSocket` en `head` de `SK_TestHuman`. **Ojo (pipeline):** en Unreal el eje Y local de los huesos importados apunta al revés que en Blender (hacia la raíz); `HatSocket` va en y = −22 con roll −90 y `UmbrellaSocket` en y = −4,4.
  - **`BP_PlayerCharacter`:** malla `SK_TestHero` en `CharacterMesh0` (z = −88, yaw −90); `BodyMesh` y `UmbrellaMesh` ocultos (siguen calculando, sin verse). Nuevo `UmbrellaSK` (`SK_Umbrella`, rotación absoluta), enganchado a `UmbrellaSocket` en el script de construcción. Nueva función `UpdateArt` en el tick: copia al paraguas la rotación que ya calculaba `UmbrellaMesh` (giro, inclinación y temblor de H4; apunta hacia delante como el cono) y lleva la morph `Closed` a 1 mientras Shift Wind está activo (D65), con suavizado (`UmbrellaClosed`).
  - **`BP_Pedestrian`:** malla `SK_TestHuman` (z = −80, yaw −90); `BodyMesh` oculto; `HeadMesh` se mantiene visible porque marca a los portadores (D29). Nuevo `HatMesh` (`SM_TestHat`) enganchado a `HatSocket` en el script de construcción, en todos los peatones de momento.
  - Comprobado en el editor con actores temporales (ya borrados): muñecos en el suelo a su tamaño, paraguas en la mano y sombrero en la cabeza; PIE sin errores de Blueprint.
  - **Bloqueado por el MCP (lo hace el usuario):** el modo de retargeting por hueso de `SKEL_Human` no se puede escribir, y crear un Animation Blueprint abre una ventana que el MCP no puede contestar.
  — Siguiente paso: el usuario pone el retargeting y crea `ABP_Human`; el agente monta el AnimGraph.
- **2026-11-21** — H14, segunda tanda (el usuario pone el retargeting de traslación en `SKEL_Human`, con `root` en Animation, `pelvis` en Animation Scaled y el resto en Skeleton, y crea `ABP_Human`):
  - **Paraguas inclinado hacia arriba** (pedido por el usuario): en `UpdateArt`, el mango apunta hacia delante como el cono pero levantado `UmbrellaUpAngle` = 40° (variable del Blueprint, categoría *Arte*).
  - **`ABP_Human`** (`/Game/Paraguas/Blueprints`), montado por el agente vía MCP:
    - *EventGraph* (Update Animation): `Speed` = velocidad XY del dueño; `PlayRate` = `Speed` / `WalkRefSpeed` (330, limitado a 0,2–2,5); `UmbrellaWeight` = 1 si el dueño es `BP_PlayerCharacter`; `LeanRot` = giro alrededor de un eje horizontal que inclina el torso contra el viento, `LeanMax` (12°) × `WindStrength01`, leyendo `MPC_Wind` (vale para prota y peatones).
    - *AnimGraph*: `A_Walk` (con `PlayRate`) → Layered Blend per Bone con `A_HoldUmbrella` desde `clavicle_r` (peso `UmbrellaWeight`, rotación en espacio de malla) → Transform (Modify) Bone en `spine_01`, rotación aditiva en espacio de mundo con `LeanRot` → salida. Cubre las capas 1, 2 y 3 de §12.6.
    - Asignado como Anim Class a `CharacterMesh0` del prota y de los peatones (los peatones usan `A_Walk` hasta que exista `A_Run`).
  - **Comprobado en PIE** leyendo los valores (la captura de la ventana del editor no funcionó): con viento hacia −X a 9,4° de inclinación, el torso se inclina hacia +X; `PlayRate` sigue a la velocidad; `UmbrellaWeight` 1 en el prota y 0 en los peatones; sin errores de Blueprint. **Falta que el usuario lo vea en el juego.**
  - **Sin hacer de §12.6:** capa 4 (brazo con Two Bone IK y el viento tirando del paraguas), 6 (tropiezo al recibir empujones), 7 (aleteo: hecho en el material, sin shape key `Inverted`). El temblor de la capa 5 está en la rotación del paraguas, no en la mano. Tampoco la tabla de medidas de §12.8.
  — Siguiente paso: el usuario prueba en el juego; después, lo que falte de §12.6 y la tabla de §12.8.
- **2026-11-21** — El usuario lo prueba: todo bien, pero los pies patinan un poco. Causa: la misma velocidad de referencia para los dos, y el prota tiene las piernas un 10 % más largas. Nueva variable `StrideScale` en `ABP_Human` (1,1 en el prota y 1,0 en los peatones): `PlayRate` = `Speed` / (`WalkRefSpeed` × `StrideScale`). Con `A_Walk`, el pie apoyado recorre 83 cm en 0,25 s (≈ 332 cm/s en el peatón, ≈ 365 en el prota). Comprobado en PIE: el valor de `PlayRate` cuadra con la fórmula. Si aún patina, se ajusta `WalkRefSpeed`; el resto viene de que el pie apoyado no va a velocidad constante en la animación.
  — Siguiente paso: el usuario vuelve a mirar los pies; después, capas 4 y 6 de §12.6 y la tabla de §12.8.
- **2026-11-21** — A petición del usuario, `HeadMesh` (la bola de la cabeza de prueba) se oculta en los peatones normales: oculta por defecto, y `SetPickup` la muestra solo si `PickupType` > 0. Los portadores siguen con la bola brillante de su power-up (D29). Comprobado en PIE con 60 peatones: visible solo en los 6 portadores. Cuando exista el material de personaje con brillo por instancia (§12.4), brillará la propia cabeza y la bola desaparecerá.
  — Siguiente paso: commit; después, capas 4 y 6 de §12.6 y la tabla de §12.8.

- **2026-11-21** — H20 (escalada de caos) a petición del usuario. Decisión D68 (Shift Wind sube con el caos, rampa de portadores 0,10 → 0,125 → 0,16; alcance: jugabilidad, depuración y lluvia más densa y rápida; el resto de la capa estética, más adelante). Vía Unreal MCP:
  - **Tuning (`BP_GameTuning` / `DA_GameTuning`, categoría *Caos*):** `ChaosOverride` (−1), `ChangeIntervalFloor` (1,5), `DebrisMaxCountCap` (120) y 15 rampas `Ramp*` como **vectores X/Y/Z = Inicio/Mitad/Final**, con los valores de §4.4. Se borraron los escalares sustituidos: `GustWeakChance`, `GustStrongChance`, `GustStrongMax`, `ChangeIntervalMin/Max`, `DebrisMaxCount`, `DebrisHugeChance`, `PickupChance`, `ShiftGustStrength`, `RainSpawnRate`, `RainHorizontalSpeed` y `RainSplashRate`. Se mantienen `StrengthMax` (referencia del temblor del paraguas), `GustStrongMin` (umbral de arranque, D36) y `DebrisInterval` (solo la primera espera).
  - **`BP_GM_Paraguas`:** `GetChaos()` = `ChaosOverride` si es ≥ 0; si no, `GetGameTimeInSeconds / TimeLimit`, limitado a 0–1. `Ramp(R)` interpola X → Y → Z. Usar el tiempo del mundo evita guardar estado y el problema del orden de `BeginPlay`. El tiempo bala lo ralentiza igual que al contador, y se reinicia con el nivel.
  - **`BP_WindManager`:** `ChangeWind` lee las rampas de ráfagas y, si la dilatación global es < 1 (tiempo bala de Shift Wind), no cambia el viento y lo reprograma. `ScheduleNextChange` = máx(`ChangeIntervalFloor`, aleatorio entre las rampas de intervalo).
  - **`BP_CityGenerator`:** `SpawnDebris` usa mín(`RampDebrisMaxCount`, `DebrisMaxCountCap`) y `RampDebrisHugeChance`. Nueva función **`DebrisTimer`**: llama a `SpawnDebris` y se reprograma sola con `RampDebrisInterval` (mínimo 0,05 s). El temporizador de `BeginPlay` y la pausa de «Quietos» (`FreezeWorld` / `UnfreezeWorld`) apuntan ahora a `DebrisTimer`. `UprootFurniture` multiplica las probabilidades por `RampUprootMult`, y `RollPickup` usa `RampPickupChance`.
  - **`BP_PlayerCharacter`:** `ShiftRelease` usa `RampShiftGustStrength`. `RainTick` pasa a Niagara `RampRainSpawnRate`, `RampRainSpeed` (modo C) y `RampRainSplashRate`.
  - **`BP_HUD_Paraguas`:** función `DrawChaosDebug` («Caos N», en naranja, bajo «Viento»), enganchada detrás del texto de viento en la rama de `bShowDebug`. El EventGraph del HUD tiene tres copias de la cadena de dibujo (dos huérfanas, de sesiones anteriores); se enganchó en las tres.
  - Verificado en PIE: todo compila sin avisos. Con `ChaosOverride` = 1, 79 voladores activos a los 25 s; con 0, 22. Con 0, Niagara recibe 3500 gotas/s, 560 salpicaduras/s y velocidad 1200. Sin override, a los 0,7 s de juego, 3510 gotas/s, lo que cuadra con tiempo / `TimeLimit`. Sin errores de Blueprint en ejecución. `ChaosOverride` vuelve a estar en −1.
  - No verificado: la sensación en una partida completa, el rendimiento con 120 voladores y el texto del HUD de depuración (no se activó `bShowDebug`).
  - **Notas para agentes:**
    - `BlueprintTools.create` con padre `BlueprintFunctionLibrary` abre un diálogo modal en el editor y bloquea el MCP hasta que el usuario lo cierra; por eso las funciones están en la GameMode.
    - `write_graph_dsl` reemplaza la función entera y es atómico (si falla, no cambia nada).
    - Al reescribir funciones a partir de `read_graph_dsl`:
      - los getters que salen como `|GetbX` se escriben `Class|BPGameTuning|GetX` o `Variables|Default|GetX`, sin la `b`;
      - los literales no se pueden `bind`;
      - en las funciones propias conviene pasar los argumentos con nombre (`:Loc`, `:Main`…);
      - los nodos con varias salidas se enlazan con `(bind (a b) …)`.
  — Siguiente paso: playtest del usuario de H20 y ajuste de las rampas.
- **2026-11-21** — Arreglo (aviso de Unreal al jugar: «Body HitSphere is being terminated but has 2 welded bodies», en `BP_FlyingDebris`). El tronco del árbol volador (`DebrisMesh2`, con colisión desde H13) queda soldado al cuerpo de `HitSphere`, y al apagar esa física con el tronco aún soldado Unreal se queja. Según el log saltó al cerrar la partida. Ahora `DebrisMesh2` pasa a `NoCollision` (se suelta) al principio de `Deactivate` y en un nuevo evento `EndPlay`. No se pudo comprobar: Unreal solo muestra ese aviso una vez por sesión del editor y ya había salido.
  — Confirmado por el usuario tras reiniciar el editor: el aviso ya no sale.
- **2026-11-21** — H14, cierre de lo pendiente (salvo la capa 4):
  - **Tabla de §12.8 rellenada** con las medidas de los placeholders (`BP_CityGenerator`, `BP_FlyingDebris` y cápsulas), con las escalas actuales del mobiliario.
  - **Capa 6, tropiezo** (`ABP_Human`): función `UpdateStumble`, llamada en cada actualización. Si la velocidad horizontal cambia de golpe más de `StumbleThreshold` (80 cm/s en un fotograma; los giros y los cambios de viento quedan muy por debajo), ese cambio se suma a `StumbleVec`, que vuelve a cero con `VInterpTo` (velocidad 4). `StumbleRot` inclina el torso hacia el golpe: `StumbleVec` × `StumbleGain` (0,03), hasta `StumbleMax` (20°). Se aplica con un segundo Transform (Modify) Bone en `spine_02`. Vale para el prota y los peatones, y para cualquier empujón (peatones, voladores, power-up de empuje), sin tocar sus Blueprints.
  - Comprobado en PIE: compila y no salta solo (60 peatones y el prota a 0 sin empujones). **No comprobado con un empujón real:** con el editor en segundo plano la partida no avanza entre llamadas del MCP. Lo mira el usuario chocando con peatones.
  - **Capa 4** (brazo con IK y el viento tirando del paraguas) se deja para H15, con el prota final.
  — Siguiente paso: el usuario comprueba el tropiezo; con eso H14 se puede cerrar (capa 4 pasa a H15).
- **2026-11-21** — El usuario no nota el tropiezo. Causa: en `UpdateStumble` se guardaba `LastVel` antes de comprobar el cambio, y en Blueprint los nodos puros se evalúan al usarse, así que la diferencia siempre daba 0. Corregido: `LastVel` se guarda después; la vuelta a cero, más lenta (velocidad 2,5). Un empujón de peatón (`PedPushSpeed` 600) da unos 18°.
  - **Ojo (MCP):** `write_graph_dsl` sobre una función que ya tiene nodos **no borra los antiguos**: los deja sueltos. Se limpiaron los nodos huérfanos de `UpdateStumble` (29), `UpdateArt` (12) y `SetPickup` (46). No afectaban al juego.
  — Siguiente paso: el usuario vuelve a probar el tropiezo.
- **2026-11-21** — El usuario nota algo de tropiezo en algunos choques, pero poco con todo el movimiento del juego. Se exagera: `StumbleGain` 0,06 (un empujón de peatón ≈ 35°), `StumbleMax` 35° y vuelta a cero más lenta (velocidad 1,8).
  — Siguiente paso: el usuario vuelve a probar; si se ve, H14 cerrado.
- **2026-11-21** — El usuario confirma que el tropiezo ya se nota bien. **H14 cerrado.** La capa 4 de §12.6 (brazo con IK y el viento tirando del paraguas) pasa a H15.
  — Siguiente paso: playtests de H19 y H20; después, el arte final (H15, H16, H17).
- **2026-11-21** — Tamaños (D69, pedido por el usuario): `ManholeRadius` 104 en la instancia de `L_City` y por defecto en `BP_CityGenerator`; tapa voladora con escala 2,08 × 2,08 × 0,08 y `HitSphere` de radio 104 en `BP_FlyingDebris.Setup`. Comprobado en PIE (radio 104). El panel `EUW_LevelDesign` no toca este valor. De paso se borraron 307 nodos huérfanos de `Setup` (restos de reescrituras con el MCP). Actualizados §4.4, §12.8, §13 y D25.
  — Siguiente paso: el usuario ajusta el resto de tamaños y se actualiza la tabla de §12.8.
- **2026-11-21** — El usuario pide las papeleras un 20 % más pequeñas (`BinScale` 1,2 en `L_City` y por defecto) y da por buenos los demás tamaños. Arreglo de las tapas, que tras D69 se quedaban quietas y las de pie atravesaban el suelo: los voladores flotan a `DebrisHeight` (90) con Z bloqueada, y con `HitSphere` de radio 104 la esfera se clavaba 14 cm en el suelo. Ahora el radio es 85, y la malla de la tapa de pie sube 15 (`SetRelativeLocation` de `DebrisMesh` en `Setup`, que se pone a 0 al principio de `Setup` para los demás tipos). Comprobado en PIE: tapas planas y de pie moviéndose (130–710 cm/s). Tabla de §12.8 actualizada.
  — Siguiente paso: commit y push; después, playtests de H19 y H20 y el arte final.
- **2026-11-21** — El usuario pregunta por una animación de *strafe* para cuando el viento empuja de lado. Con andar a 400 y viento hasta 380, el movimiento se desvía hasta ~55° de donde mira el prota. Decisión D70: primero un giro procedural. El nodo Orientation Warping de Unreal está en un plugin no activado (y activarlo obliga a reiniciar el editor), así que se monta a mano en `ABP_Human`: función `UpdateWarp` (desvío entre la rotación del dueño y su velocidad; por debajo de `WarpMinSpeed` 60 vuelve a 0) y, tras `LocalToComponent`, dos Transform (Modify) Bone aditivos en espacio de componente: `pelvis` con `WarpRot` y `spine_01` con `WarpCounterRot`. `PlayRate` × `WalkSign` en el Sequence Player. Comprobado en PIE: prota mirando a 45° con viento (249, −36) → desvío calculado a mano −20,1°, `WarpAngle` −20,1. Un peatón arrastrado hacia atrás da `WalkSign` −1. Los peatones casi siempre miran hacia donde van (`MoveTick`), así que el giro se nota sobre todo en el prota. §12.6 capa 9.
  — El usuario lo prueba: con esto basta, no hace falta *strafe*. Siguiente paso: playtests de H19 y H20 y el arte final.
- **2026-11-21** — Empieza H15 a petición del usuario. Decide empezar por el modelo (la capa 4 de §12.6 se monta después o en paralelo) y colorear al prota con colores planos (D71). El agente crea `ArtSource/Hero.blend` como copia de `TestHuman.blend` (que no se toca): borra el peatón y el sombrero, renombra la armature del prota a `HeroRig` (en el origen; antes en x = 100), deja `SK_TestHero` como `Ref_TestHero` de guía, la colección pasa a llamarse `Hero`, y se conservan el paraguas, las guías, la imagen de referencia y las acciones `A_Walk` y `A_HoldUmbrella`. Pasos de H15 apuntados en el hito. Ojo: el paraguas sigue colocado en la mano del peatón, no del prota (solo es referencia).
  — El usuario propone cambiar el orden antes de empezar (entrada siguiente).
- **2026-11-21** — Antes de modelar, el usuario propone hacer primero el cuerpo base del peatón, con sus ciclos de piernas, y sacar de él al prota añadiéndole chaqueta, orejas y nariz. Se acepta (D72): los ciclos compartidos (D67) se animan sobre la malla final, los pesos se copian y los errores salen en el personaje menos importante. Pasos de H15 reordenados; la malla de peatón y los ciclos salen de H17. El agente crea `ArtSource/Human.blend` como copia de `TestHuman.blend` (que no se toca): sin el prota de prueba ni el sombrero, con la armature del peatón (`root`), `SK_TestHuman` como `Ref_TestHuman` de guía, el paraguas, las guías, la referencia y las acciones. `Hero.blend` se queda para el paso 4.
  — Siguiente paso: el usuario modela el cuerpo base (paso 1); el agente lo revisa.
- **2026-11-21** — H15, pasos 1 y 2. El usuario modela el cuerpo base en `Human.blend` (Mirror + Subdivision nivel 1; cabeza y manos de bola como islas sueltas en la misma malla). Revisión del agente: altura 159,7 cm y articulaciones en su sitio; tenía 37 vértices duplicados y 36 caras sin área (extrusiones canceladas), que el agente limpia con *Merge by Distance* (0,01 cm), y n-gons y un triángulo en pierna e ingle, que arregla el usuario. Quedan dos triángulos delante del muslo izquierdo, a 43 cm (5 cm sobre la rodilla); el usuario decide seguir así.
  - Paso 2 (agente): Mirror y Subdivision aplicados, transformaciones aplicadas (origen en los pies), malla renombrada a **`SK_Human`** (1412 vértices, 1404 caras, cerrada) y emparentada a `root` con pesos automáticos: sin vértices sin peso, pesos simétricos y solo trazas (< 0,1) del lado contrario junto a la ingle. Cabeza al 100 % en `head` y manos al 100 % en `hand_l`/`hand_r`, rígidas como un muñeco.
  - Poses de prueba (brazo arriba, codo doblado, zancada con rodilla a 70°, giro de torso de 30° y cuello): hombros, ingle y rodillas deforman bien. Rig devuelto a la pose A.
  — Siguiente paso: el usuario mira las deformaciones; después, paso 3 (ciclos de piernas sobre `SK_Human`).
- **2026-11-21** — H15, paso 3: el usuario prefiere animar un `A_Walk` nuevo sobre `SK_Human` en vez de revisar el de prueba. El agente renombra el antiguo a `A_Walk_Old` (con *fake user*, como referencia) y deja una acción `A_Walk` vacía asignada a `root`, con el rango de la escena en 1–13 a 24 fps.
  — Siguiente paso: el usuario anima `A_Walk`; el agente lo revisa y mide la zancada para ajustar `WalkRefSpeed` en `ABP_Human`.
- **2026-11-21** — H15, paso 3: el usuario anima un `A_Walk` nuevo con esfuerzo (torso inclinado y brazos flexionados). Revisión del agente: ciclo en el sitio, fotogramas 1–13 con claves en 1, 4, 7 y 10, el 13 igual al 1, brazos en oposición a las piernas; inclinación fija de unos 25° (cabeza respecto a pelvis) y pelvis de 82,9 a 85,2 cm. Problemas: la punta del pie que avanza roza o atraviesa el suelo al pasar (hasta 2,6 cm, fotogramas 2–4 y 8–10); el pie apoyado se hunde hasta 2,5 cm; el pie apoyado retrocede a velocidad no constante (≈ 7 cm en el primer fotograma y ≈ 15 en los siguientes), posible patinazo. Zancada del tobillo ≈ 67 cm por medio ciclo (≈ 268 cm/s). Pregunta abierta: la inclinación de la animación se suma a la procedural (`LeanMax` 12°) y se vería también con viento a favor o de lado (D67).
  — Siguiente paso: el usuario decide qué hacer con la inclinación y corrige pies.
- **2026-11-21** — El usuario corrige las alturas de los pies de `A_Walk` y pide al agente que quite el patinazo. El agente mide, en cada fotograma de apoyo, cuánto retrocede el punto del pie que toca el suelo (iba de 7 a 17,6 cm por fotograma) y lo iguala a la media, **12,8 cm/fotograma (≈ 307 cm/s)**. Lo hace desplazando el pie en Y, sin cambiar su altura ni su orientación, con un IK temporal de tres huesos (muslo, gemelo y pie) y guardando el resultado como claves de rotación en `thigh`, `calf` y `foot`: fotogramas 2–6 del pie izquierdo (desplazamientos de +5,8 a −3,6 cm) y 8–12 del derecho (+3,4 a −5,2). Los fotogramas 1, 7 y 13 no cambian, así que el ciclo sigue cerrando. Comprobado: 12,7–12,9 cm por fotograma en los dos pies. Ojo: el primer intento salió mal porque Blender estaba en Edit Mode de la armature (la pose no se evalúa); se rehízo desde una copia previa del archivo.
  - Queda: la punta del pie que avanza aún baja hasta −1,3 cm en los fotogramas 8–9 (pie izquierdo). Al importar, `WalkRefSpeed` de `ABP_Human` pasa de 330 a ≈ 307. Sigue abierta la pregunta de la inclinación (`A_Walk` o `A_Brace`).
  — Siguiente paso: el usuario mira el ciclo y decide lo de la inclinación.
- **2026-11-21** — Decisión D73: el `A_Walk` con esfuerzo se queda como andar para viento de cara y de lado; con viento a favor, `A_Run`; sin `A_Brace`. Inclinación procedural: de lado, contra el viento como ahora; de cara, el extra baja de 12° a unos 5° (se monta en `ABP_Human` al importar). Actualizados §12.6 (capas 1 y 3) y §8.
  — Siguiente paso: H15, paso 3, `A_Run` sobre `SK_Human`.
- **2026-11-21** — El agente prepara `A_Run` en `Human.blend`: acción vacía con *fake user* asignada a `root`, rig en pose A y escena en 1–11 (≈ 0,42 s a 24 fps; contactos propuestos en 1 y 6; luego 1–13, ver abajo). `A_Walk` queda guardado con *fake user*.
  — Siguiente paso: el usuario anima `A_Run`; el agente lo revisa y quita el patinazo como en `A_Walk`.
- **2026-11-22** — `A_Run` pasa a 13 fotogramas como `A_Walk` (pedido por el usuario: con 11 no le daba margen). El agente conserva las poses de los fotogramas 1 y 6, borra el resto de claves, mueve la del 6 al 7 y copia la del 1 en el 13 para cerrar el ciclo; escena en 1–13.
  — Siguiente paso: el usuario sigue animando `A_Run`.
- **2026-11-22** — El usuario termina `A_Run`. Revisión del agente: en el sitio, con fase de vuelo clara (apoyo en 1–3 y 7–9, los dos pies en el aire en 4–6 y 10–12), torso inclinado ~13° hacia delante, pelvis de 82,6 a 88,8 cm y brazos en oposición. Problemas: el fotograma 1 no es igual al 13 (40 curvas distintas; el 13 es el espejo del 7, igual que el 8 lo es del 2, así que el que se sale es el 1) y el pie apoyado retrocede de forma irregular (≈ 23 cm en el primer fotograma y ≈ 47 en el segundo). Pies hasta 1,4 cm bajo el suelo. Para Unreal: con viento a favor, la inclinación procedural contra el viento echaría el torso hacia atrás y anularía la de `A_Run`; habrá que quitarla o reducirla con viento a favor.
  — Siguiente paso: el usuario decide si el agente copia el 13 en el 1 e iguala el apoyo.
- **2026-11-22** — `A_Run` arreglado a petición del usuario: el agente copia el fotograma 1 en el 13 (el ciclo cierra) e iguala el apoyo como en `A_Walk`, a la media de los dos pies, **33,9 cm/fotograma (≈ 814 cm/s)**: desplaza el pie en Y en los fotogramas 2–3 (izquierdo, +10,8 y −1,9 cm) y 8–9 (derecho, +14,6 y +1,9). Comprobado: 33,7–34,2 cm por fotograma. En 2 y 8 la pierna queda casi estirada y el IK se queda a 0,7 y 1,4 cm del objetivo (el pie sube un poco). Los pies que se meten en el suelo al apoyar se dejan: al usuario le gusta el efecto de impacto.
  - Para Unreal: `RunRefSpeed` ≈ 814 (prota × `StrideScale`). Si el prota va a menos velocidad con viento a favor, el ciclo irá a cámara lenta; si se nota, se acorta la zancada.
  — Siguiente paso: exportar `SK_Human`, `A_Walk` y `A_Run` e importarlos en Unreal, o seguir con el paso 4 (prota).
- **2026-11-22** — H15: cuerpo base y ciclos en Unreal (agente, vía Blender MCP y Unreal MCP):
  - **Exportado** a `ArtSource/Export/Human/`: `SK_Human.fbx` (en reposo, sin animación) y `A_Walk.fbx` y `A_Run.fbx` (con la malla, fotogramas 1–13), con los ajustes de §12.3.
  - **Importado** en `/Game/Paraguas/Meshes/Characters/Human/` con `SKEL_Human`: `SK_Human` (160 cm), `A_Walk` y `A_Run` (0,5 s, 13 claves). Las mallas sobrantes de las animaciones, borradas. `HatSocket` copiado de `SK_TestHuman` (`head`, y = −22, roll −90).
  - **`BP_Pedestrian`:** `CharacterMesh0` usa `SK_Human`. El prota sigue con `SK_TestHero` hasta el paso 4.
  - **`ABP_Human`** (D73): nueva función **`UpdateLoco`** (Dt, Owner, Wind), llamada después de `UpdateWarp`. Calcula el ángulo entre donde mira el dueño y hacia donde sopla el viento: `RunAlpha` va a 1 con el viento a menos de 30° de la espalda y a 0 a partir de 60° (suavizado, velocidad 3). `PlayRate` = `Speed` / (lerp(`WalkRefSpeed` 307, `RunRefSpeed` 814, `RunAlpha`) × `StrideScale`), con un solo ritmo para las dos animaciones, que así van en fase. La inclinación procedural se escala: 0 con viento a favor, 1 de lado y `HeadLeanScale` (0,42 ≈ 5°/12°) de cara. AnimGraph: el reproductor de `A_Walk` apunta al nuevo, y un **Blend Multi** mezcla `A_Walk` (peso 1 − `RunAlpha`) y `A_Run` (peso `RunAlpha`, mismo `PlayRate` × `WalkSign`) antes de la capa del paraguas.
  - **Notas para agentes:** el nodo «Blend» de dos poses no se encuentra con `find_node_types` (se usó `BlendMulti`); el pin `PlayRate` de un Sequence Player nuevo se expone con `ShowPinForProperties`; `GetVectorParameterValue` de un MPC no se puede crear por DSL (sale la versión de Material Instance), así que el color del viento se pasa como parámetro.
  - **Comprobado en PIE:** compila sin avisos y sin errores en ejecución; los 60 peatones usan `SK_Human`; con viento a favor `RunAlpha` = 1 y `PlayRate` ≈ 1 a 700–950 cm/s; de lado o de cara, `RunAlpha` = 0. **Ojo:** algunos peatones andan (sin viento a favor) a 500–700 cm/s, con `PlayRate` hasta 2,3: andar muy rápido. Se mira en el playtest. **No visto en pantalla** (el editor en segundo plano no captura).
  — Siguiente paso: el usuario lo mira en el juego; después, paso 4 (prota a partir del base).
- **2026-11-22** — El usuario da por bueno el andar y correr en el juego («funciona mucho mejor que antes»). Pide la cámara un 20 % más cerca (D74): `TargetArmLength` de `CameraBoom` en `BP_PlayerCharacter` pasa de 1400 a 1120. Comprobado en PIE (1120). Actualizados §4.4, §5 y §12.1. Los `CullDistance*` no se tocan (con la cámara más cerca sobran).
  — Siguiente paso: el usuario prueba la cámara; después, paso 4 de H15 (prota a partir del base).
- **2026-11-22** — H15, paso 4 (inicio): el agente saca `SK_Hero` del cuerpo base en `Hero.blend`. Trae `SK_Human` y su armature de `Human.blend`, pone cada hueso del peatón en la pose y longitud del hueso de `HeroRig` (sin heredar escala; solo estira a lo largo del hueso), aplica esa deformación a una copia y la engancha a `HeroRig` con los mismos grupos de vértices (pesos copiados tal cual, misma topología: 1412 vértices). Cabeza y manos conservan su tamaño (no se estiran). Resultado: 173 cm de alto y 110,7 de ancho de brazos; el grosor de brazos y piernas es el del peatón (más delgado solo en proporción). Se borran las copias temporales y `Ref_TestHero` queda oculto. Poses de prueba (brazo arriba, codo, zancada, giro de torso y cuello): deforma bien.
  — Siguiente paso: el usuario ajusta el cuerpo si quiere (más delgado, etc.) y modela chaqueta, bufanda, orejas y nariz como piezas aparte; el agente les copia los pesos.
- **2026-11-22** — A petición del usuario, el prota mide **180 cm** («que se note más»; concreta D55): `HeroRig` y `SK_Hero` se escalan juntos solo en vertical (× 1,040) y se aplica la escala; la malla sigue coincidiendo con el esqueleto en reposo (error 0). Al importar en Unreal: la cápsula del prota tendrá que crecer (hoy la guía es de 176 cm; si el modelo no encaja se ajusta la cápsula, §12.2), la malla bajará a z ≈ −90 y `StrideScale` del prota pasará de 1,1 a ≈ 1,14 (muslo 48,1 frente a 42,2 del peatón).
  - Después, a petición del usuario, cabeza y manos recuperan su forma (se encogen en vertical × 1/1,040 sobre su centro; la cabeza conserva la parte de arriba, así que el prota sigue midiendo 180).
  — Siguiente paso: el usuario modela chaqueta, bufanda, orejas y nariz.
- **2026-11-22** — H15, paso 4: el usuario modela, sacándolas del cuerpo, la chaqueta (`SK_Hero_Jacket`, con cuello vuelto y Mirror), la bufanda (`SK_Hero_Scarf`, una tira al viento), el pelo (`SK_Hero.Hair`, Mirror + Solidify), y aparte `Orejas` y `Nariz`. Revisión del agente: las normales están bien; las 8 caras «al revés» de la chaqueta son la parte doblada del cuello vuelto, que es lo esperado en una superficie de una cara. Cambios del agente: el modificador Armature pasa al final de la pila en chaqueta, pelo y bufanda (antes iba primero y el Mirror habría copiado la pose de un lado al otro al animar); Solidify de 1 cm en la chaqueta (hacia dentro, offset −1) y en la bufanda (centrado), con borde cerrado y **sin *Even Thickness***, que en el pliegue del cuello sacaba picos de hasta 183 cm. Queda: el cuerpo asoma por los costados de la chaqueta; orejas y nariz sin pesos ni emparentar (se unirán a `SK_Hero` al exportar, al 100 % en `head`).
  - El agente borra las caras de `SK_Hero` tapadas por la chaqueta (1404 → 834): primero las que la chaqueta cubre por fuera (rayos desde el cuerpo), dejando un loop de margen; luego, como el cuerpo seguía asomando en costados y espalda (la chaqueta va muy ajustada), también las que quedan a menos de 3 cm de la chaqueta y a más de 6 cm de sus aberturas (cuello, puños, bajo). El borde del hueco se mete 2,5 cm hacia dentro en total. Comprobado con una pose exagerada (brazos, zancada, giro de torso y cuello): sin huecos en cuello, puños ni cintura.
  — Siguiente paso: el usuario termina detalles; después, unir orejas, nariz y pelo, pesos y exportar.
- **2026-11-22** — H15, pasos 4 y 7 (prota en el juego). El usuario termina las piezas y modela un maletín para la mano libre.
  - **Blender (`Hero.blend`):** las piezas fuente pasan a la colección oculta `Hero_Source` (el cuerpo se llama `Hero_Body`) y se crea **`SK_Hero`** unido a partir de copias con los modificadores aplicados (Mirror, Solidify, Smooth by Angle), sin tocar las fuentes: si se cambia una pieza, se repite la unión. Orejas, nariz y pelo al 100 % en `head`; chaqueta, bufanda y cuerpo con sus pesos copiados del cuerpo; máximo 4 huesos por vértice y normalizado; ningún vértice sin peso. 2488 vértices, 2428 caras.
  - **Colores planos (D71):** materiales `M_Hero_Skin`, `_Pants`, `_Shoes`, `_Jacket`, `_Scarf`, `_Hair` y `_Case`, con **colores provisionales** que elige el usuario. En el cuerpo, la zona la decide el hueso de más peso: pies → zapatos, muslos y gemelos → pantalón, resto → piel.
  - **Bufanda:** color de vértice `Col`, canal R de 0 en el cuello a 1 en la punta.
  - **Maletín:** `SM_Briefcase`, con el origen en lo alto del asa (45 × 10 × 37 cm).
  - **Exportado** a `ArtSource/Export/Hero/` (la armature se renombra a `root` solo durante la exportación).
  - **Unreal (`/Game/Paraguas/Meshes/Characters/Hero/`):** `SK_Hero` con `SKEL_Human` (con sus materiales) y `SM_Briefcase`. Sockets: `UmbrellaSocket` (`hand_r`, y = −4,4) y `BriefcaseSocket` (`hand_l`, y = −4,5). **`M_Hero_Scarf`** con World Position Offset: dirección del viento × R × `WindStrength01` × `FlutterAmp` (25) × onda (0,65 + 0,35 · sin(tiempo × `FlutterFreq` 7 + R × 4)).
  - **`BP_PlayerCharacter`:** `CharacterMesh0` = `SK_Hero` (z = −88 sin cambios; la cápsula se queda igual, la cabeza sobresale 2 cm y no afecta al juego). Nuevo componente **`BriefcaseMesh`** con rotación absoluta, enganchado a `BriefcaseSocket` en el script de construcción y sin colisión. Nueva función `UpdateBriefcase`, llamada en el tick después de `UpdateArt`: lo mantiene vertical y orientado con el prota, como si colgara.
  - **`ABP_Human`:** `StrideScale` del prota pasa de 1,1 a 1,14.
  - **Comprobado en PIE:** prota con `SK_Hero`, maletín enganchado a la mano, `StrideScale` 1,14, mezcla de andar y correr funcionando; sin errores. **No visto en pantalla.**
  - **Pendiente:** colores finales (usuario), D75 (maletín sí o no) y la capa 4 de §12.6 (brazo con IK). Las animaciones de Shift Wind, caída y victoria (paso 6) no están hechas.
  — Siguiente paso: el usuario lo mira en el juego.
- **2026-11-22** — El usuario prueba el prota: el maletín no gira con la mano y la bufanda va tiesa en horizontal. Decide física de verdad para la bufanda (D75).
  - **Maletín (`BP_PlayerCharacter.UpdateBriefcase`, reescrita):** su eje vertical sigue la dirección de la mano (muñeca `hand_l` → `BriefcaseSocket`), como si lo agarrara; el viento (`WindVel` × `BriefcaseWind` 0,0015, categoría *Arte*) lo empuja, con un vaivén suave (±15 %, seno del tiempo × 6); de frente, hacia donde mira el prota.
  - **Bufanda en Blender (`Hero.blend`):** la cola de `SK_Hero` se subdivide a lo largo (2 cortes por tramo, 5 → 15 secciones) y se añaden a `HeroRig` cinco huesos **`scarf_01–05`** (10,6 cm cada uno, de x = −11 a −64) colgando de `neck_01`. Los vértices de la cola se pesan con una rampa entre `neck_01` y cada hueso según la distancia a lo largo de la cola. **Ojo:** esto se hizo sobre el `SK_Hero` unido; si se repite la unión desde `Hero_Source`, hay que volver a subdividir y pesar la cola.
  - **Unreal:** `SK_Hero` reimportado (se borró y se volvió a importar: el MCP no reimporta encima; se rehicieron materiales, sockets y la referencia de `BP_PlayerCharacter`). `SKEL_Human` ahora tiene 25 huesos (los cinco de la bufanda solo los usa el prota). Nuevo **`SK_Hero_PhysicsAsset`**: solo `neck_01` (cinemático, esfera de 4 cm) y `scarf_01–05` (simulados, cápsulas de 2,5 cm de radio), encadenados con límites de 50° de balanceo y 15° de giro.
  - **`ABP_Human`:** nodo **RigidBody** entre el tropiezo (`spine_02`) y `ComponentToLocal`, con ese physics asset, simulación en espacio de componente con la aceleración y la velocidad del personaje (inercia: la bufanda se queda atrás al correr y se balancea al frenar o girar), *Alpha* = `UmbrellaWeight` (1 en el prota, 0 en peatones). *External Force* = `ScarfForce`, que calcula `UpdateLoco` (nuevo parámetro `Strength` = `WindStrength01`): dirección del viento × fuerza × `ScarfWind` (2000) × ráfaga (0,8–1,2). `M_Hero_Scarf` mantiene un aleteo pequeño por material (`FlutterAmp` 25 → 6).
  - **Comprobado en PIE:** compila sin avisos; `ScarfForce` ≈ 1000 con el viento del momento; sin errores en ejecución. **No visto:** la captura de la partida funciona desde la cámara de juego (`CaptureEditorImage`), pero a esa distancia no se distingue la bufanda, y `CaptureViewport` con otra posición enseña el mundo del editor, no la partida. El usuario lo mira y se ajustan `ScarfWind`, los límites y `BriefcaseWind`.
  — Siguiente paso: el usuario prueba la bufanda y el maletín.
- **2026-11-22** — El usuario lo prueba: la bufanda queda dentro del prota y el maletín se ve raro. Se cambia el enfoque del maletín (propuesta del usuario): fijo en la mano, con una pose del brazo izquierdo hecha a mano para el prota (D75 actualizada).
  - **Bufanda:** cuelga del lado derecho del cuello y, sin colisión, caía a través del hombro y del brazo del paraguas. Se añaden a `SK_Hero_PhysicsAsset` cuerpos **cinemáticos** para que choque con el cuerpo: cápsulas en `spine_01` (r 12), `spine_02` (r 11), clavículas (r 6), brazos (r 5,5) y antebrazos (r 4,5), y una esfera de 11 en `head`. `ScarfWind` 2000 → 2600. Compila; **sin probar en pantalla**.
  - **Maletín en Blender (`Hero.blend`):** `SM_Briefcase` emparentado al hueso `hand_l` de `HeroRig`, con el asa en la palma (4,5 cm a lo largo del hueso), colgando en la dirección de la mano y con el lado largo hacia delante. Nueva acción **`A_HoldBriefcase`** (*fake user*, fotograma 1) asignada a `HeroRig`, con una pose inicial del agente: brazo izquierdo bajado 36° y antebrazo 6°; el maletín llega a 54 cm del suelo y roza el muslo, así que el usuario la ajusta.
  - En Unreal el maletín sigue con el giro por código hasta tener la pose.
  — Siguiente paso: el usuario ajusta `A_HoldBriefcase` (y el maletín en la mano si hace falta); después, el agente exporta la pose, pone el socket con la posición de Blender, quita `UpdateBriefcase` y añade la capa del brazo izquierdo en `ABP_Human`.
- **2026-11-22** — El usuario hace la pose `A_HoldBriefcase` y pide que se mezcle un poco con el ciclo para que el brazo no quede quieto. Se apunta como hito futuro (H22) rehacer andar y correr del prota con paraguas y maletín.
  - **Maletín dentro de la malla:** en vez de un componente con socket, el maletín se une a `SK_Hero` (copia en la posición de reposo, 100 % en `hand_l`, material `M_Hero_Case`), así sigue la mano exactamente como en Blender. A petición del usuario se baja para que el asa pase por el centro de la bola de la mano (+4,8 cm a lo largo de la mano; antes entraba en la muñeca). `SM_Briefcase` sigue en `Hero.blend`, oculto y emparentado a `hand_l`, como referencia.
  - **Unreal:** `SK_Hero` reimportado otra vez (borrar e importar; materiales y `UmbrellaSocket` rehechos); `A_HoldBriefcase` importada (un fotograma). En `BP_PlayerCharacter` se quitan el componente `BriefcaseMesh`, la función `UpdateBriefcase`, la variable `BriefcaseWind` y su enganche en el script de construcción; el socket `BriefcaseSocket` ya no existe.
  - **`ABP_Human`:** segundo Layered Blend per Bone después del del paraguas, con `A_HoldBriefcase` desde `clavicle_l` (rotación en espacio de malla) y peso `BriefcaseArmWeight` (0,75) × `UmbrellaWeight`: el brazo izquierdo conserva un 25 % del balanceo del ciclo y los peatones no lo usan.
  - Comprobado en PIE: compila, la capa recibe 0,75 en el prota y la bufanda recibe fuerza; sin errores nuevos. **No visto en pantalla** (bufanda con colisiones incluida).
  — Siguiente paso: el usuario lo prueba; ajustar `BriefcaseArmWeight` y `ScarfWind` si hace falta.
- **2026-11-22** — El usuario: la bufanda sigue sin verse y la muñeca del maletín da un giro brusco cuando el brazo va adelantado.
  - **Capturas de la partida:** ya funcionan. En PIE se acerca la cámara del jugador cambiando `CameraBoom` de la instancia (`TargetArmLength` 200–260, rotación de lado, sin lag) y se usa `CaptureEditorImage`.
  - **Bufanda — diagnóstico:** sin física la cola se ve (tira rígida); con el nodo RigidBody desaparece incluso sin gravedad ni viento, así que el physics asset creado por el MCP colapsa la cadena dentro del cuello (las uniones no se pueden leer ni corregir con las herramientas). Se quita el nodo RigidBody (`SK_Hero_PhysicsAsset` queda sin usar).
  - **Bufanda — cadena procedural:** nueva función `ABP_Human.UpdateScarf` (Dt, Wind, Strength, Vel), llamada después de `UpdateLoco`. Dirección objetivo = viento × `Strength` × `ScarfWind` (3) + caída `ScarfGravity` (1) − velocidad × `ScarfDrag` (0,002). En espacio de la malla se limita para que no apunte hacia el cuerpo (x ≤ 0,3) ni caiga del todo (z ≥ −0,4). Cada tramo (`ScarfD1–5`) persigue al anterior con `VInterpTo` (`ScarfLag` 6), más un ondeo lateral creciente hacia la punta (`ScarfFlutter` 0,25, seno del tiempo × 9). Las rotaciones relativas entre tramos (`ScarfRot1–5`) se aplican con cinco Transform (Modify) Bone aditivos en espacio de mundo sobre `scarf_01–05` (*Alpha* = `UmbrellaWeight`, solo en el prota). Comprobado con capturas: la bufanda sale a favor del viento, algo caída, y ondea.
  - **Maletín:** la capa del brazo (`A_HoldBriefcase` al 75 %) pasa a mezclar en espacio local, y una tercera capa desde `hand_l` al 100 % en espacio de malla fija la orientación de la mano a la de la pose. El brazo conserva el balanceo y el maletín cuelga siempre igual, sin el giro brusco. Comprobado con tres capturas en distintos momentos del paso.
  — El usuario lo prueba: «ahora está genial». Siguiente paso: colores finales, paraguas final (paso 5), animaciones del prota (paso 6) y capa 4 de §12.6.
- **2026-11-22** — El usuario define los menús y el flujo de partida (chat, sin agente en el editor). Se añade H23 y D76–D78. — El usuario decide que caer por una alcantarilla reinicia como Play again (D78). — Siguiente paso: H23 cuando el usuario lo active.
- **2026-11-22** — El usuario pasa la lista de sonidos que hizo con su compañero (que se encarga del sonido). Se añade H24. Después confirma: hay música (un tema en loop) y el choque contra un edificio no tiene sonido propio, solo el del prota. — Siguiente paso: H23 y H24 cuando el usuario los active.
- **2026-11-23** — H15, capa 4 de §12.6 (brazo con IK y el viento tirando del paraguas), por el agente en `ABP_Human`:
  - **`WindVel` del prota siempre vale 0** (la variable ya no se rellena), así que no se usa. Nueva función **`UpdateArmIK`** (Dt, Owner, Wind, Strength), llamada después de `UpdateScarf`: `Catch` = lerp(`SideCatch` 0,6, 1, |forward · dirección del viento|) (§4.3); desplazamiento objetivo de la mano = dirección del viento × `Strength` (0–1,5) × `Catch` × `UmbrellaPullMax` (30 cm), suavizado con `VInterpTo` (`ArmIKSpeed` 4) en `HandOffsetW` (mundo) y pasado al espacio de la mano (`HandOffsetL`) con la transformación de `hand_r` del fotograma anterior.
  - **AnimGraph:** **Two Bone IK** al final de la cadena (después de la bufanda): `IKBone` = `hand_r`, efector en espacio de hueso de `hand_r` con `HandOffsetL` (es decir, la mano donde la pone la animación más el desplazamiento), *joint target* = `lowerarm_r` (mantiene el plano del codo), sin estirar y conservando la rotación de la mano. *Alpha* = `UmbrellaWeight` (solo el prota). El paraguas va en `UmbrellaSocket` de la mano, así que se desplaza con ella. Con viento de espalda el brazo se estira hacia delante; de cara, el codo se dobla; de lado, se abre; si el objetivo queda fuera de alcance, el brazo se estira del todo sin deformarse.
  - **Comprobado en PIE con capturas:** sin errores; con viento flojo de lado la mano se desplazaba unos 7 cm y el brazo se veía bien (con `UmbrellaPullMax` 22, subido después a 30 para que se note). **No comprobado:** ráfagas fuertes de cara y de espalda.
  - Notas: el editor abrió al arrancar una ventana de *Message Log* que tapaba las capturas; se cerró con `SlateInspectorToolset.Windows`. Ajustes en `ABP_Human`: `UmbrellaPullMax`, `ArmIKSpeed`, `SideCatch`.
  — El usuario lo prueba: «funciona genial». Siguiente paso: paraguas final (paso 5), animaciones del prota (paso 6), colores y la caída.
- **2026-11-23** — El usuario da por buena la capa 4 («funciona genial») y propone que Shift Wind sea una sola pose: apuntar con el paraguas cerrado como una varita mágica. Se acepta (D79). El agente lo prepara en `Hero.blend`:
  - El rig del paraguas (`Armature` + `SK_Umbrella`) se emparenta al hueso `hand_r` de `HeroRig`, con la empuñadura en la palma (4,4 cm a lo largo de la mano, como `UmbrellaSocket`) y el mango en la dirección de la mano; shape key `Closed` a 1. La colección `Umbrella` vuelve a verse en el viewport.
  - Nueva acción **`A_ShiftAim`** (*fake user*, fotograma 1) asignada a `HeroRig`: parte del brazo derecho de `A_HoldUmbrella` y del izquierdo de `A_HoldBriefcase` (el maletín se ve en su sitio).
  — El usuario hace la pose (todo el cuerpo: brazo recto al frente, torso girado hacia el gesto y el maletín atrás) y pide mezclarla desde el torso. El agente:
  - Exporta `A_ShiftAim` y la importa en `Hero/` (un fotograma).
  - **`ABP_Human`:** `UpdateArmIK` calcula también `ShiftWeight` (0 → 1 con `FInterpTo`, `ShiftBlendSpeed` 12, según `bShiftActive` del prota; 0 en peatones). Nuevo Layered Blend per Bone desde `spine_01` (espacio local) con `A_ShiftAim` y peso `ShiftWeight` × `UmbrellaWeight`, después de las capas del maletín. El IK del brazo (capa 4) se apaga mientras se apunta: *Alpha* = `UmbrellaWeight` × (1 − `ShiftWeight`).
  - **`BP_PlayerCharacter.UpdateArt`** (reescrita): la rotación del paraguas se mezcla con `Lerp (Rotator)` entre la de antes y una que sigue a la mano (eje del mango = muñeca → `UmbrellaSocket`), con el mismo valor `UmbrellaClosed` que cierra la *morph*: al cerrarse en Shift, el paraguas pasa a apuntar como una varita.
  - **Comprobado en PIE** forzando `ShiftWeight` = 1 por defecto (y devuelto a 0 después): la pose entra desde el torso, brazo al frente y maletín atrás. **No comprobado:** el paraguas cerrado siguiendo a la mano con Shift de verdad.
  - **Notas para agentes:** cambiar variables del actor del jugador en PIE con `set_properties` vuelve a ejecutar su script de construcción y borra lo que se rellena en BeginPlay (salió un *Accessed None* de `WindManager` en `ShiftRelease`, que no pasa jugando); para probar, cambiar valores por defecto del AnimBP o componentes. Los errores de PIE abren una ventana de *Message Log* que tapa las capturas; se cierra con `SlateInspectorToolset.Windows`.
  — Siguiente paso: el usuario prueba Shift Wind jugando.
- **2026-11-23** — El usuario prueba Shift Wind: apunta un poco a la derecha del ratón y pide que el torso coja más de la pose (la hizo con el torso muy girado; no importa si entra la cadera). En la pose de Blender la mano apunta recta al frente (1° de desvío, 29° hacia arriba). El desvío venía de mezclar la capa en espacio local, que suma el giro del torso al de la cadera del andar. La capa de `A_ShiftAim` (desde `spine_01`) pasa a **espacio de malla**: el torso toma la orientación exacta de la pose, con todo su giro, sin meter la cadera (arrastraría las piernas). **Medido en PIE** con variables de depuración (ya quitadas): con la pose al 100 %, el mango del paraguas va a 45–48° en horizontal con el prota mirando a 45° (0–3° de diferencia) y sube unos 33°. La ráfaga sale hacia donde mira el prota (`ShiftRelease` usa su vector hacia delante); si el prota aún está girando hacia el ratón (`TurnRate`), el gesto va con él.
  — El usuario lo prueba: «ahora está estupendo». Siguiente paso: paraguas final (paso 5), colores, caída y, si sobra tiempo, `A_FallManhole` y `A_Victory`.
- **2026-11-23** — H23 (menús y flujo de partida), por el agente en el editor:
  - **Audio:** `SC_Master`, `SC_Music` y `SC_SFX` (hijas de Master) y la mezcla `SCM_Volumes` en `Audio/`, duplicadas de las del motor (el MCP no crea Sound Classes). `SFX_WindGust` y `SFX_WindLoop` pasan a `SC_SFX`.
  - **`BP_GI_Paraguas`** (GameInstance, puesto en Project Settings > Maps): `StartMode` (0 título, 1 menú principal, 2 directo a la secuencia de inicio) y los volúmenes; `LoadSettings` en Init, `SaveSettings` (slot «Settings», `BP_SG_Settings`) y `ApplyVolumes` (override de la mezcla por clase). El GameMode llama a `ApplyVolumes` en BeginPlay.
  - **`DA_GameTuning`** (categoría *Menus*): `MenuGustStrength` 700, `MenuGustDuration` 1,2, `MenuGustCooldown` 0,3, `IntroTextTime` 2,5, `IntroFlyTime` 0,8, `IntroWalkDistance` 900, `FadeTime` 0,5, `IrisTime` 1, `IrisLoseDelay` 0,6.
  - **`BP_WindManager`:** empieza sin viento (`bGustMode`). `TriggerGust(Dir, Strength, Duration)` (curva seno arriba y abajo, con cooldown), `GustTick`, `StartWind` (arranca el viento de partida con `ForceWind`) y `StopWind` (para los cambios y baja a 0).
  - **`BP_GM_Paraguas`:** `Phase` (0 menús, 1 secuencia, 2 partida, 3 final). `bGameOver` empieza a true, así que timer, alcantarillas, meta y Shift Wind quedan parados hasta `StartRun`. `StartIntro`, `IntroTick` (a los 3,3 s el prota entra desde abajo; al cruzar el punto de salida empieza la partida), `StartRun`, `ReloadWith(Mode)` (flag en el GI + fundido + recarga), `GetIntroTime`. `GetChaos` cuenta desde `PlayStartTime`. `EndGame` pone la fase 3 y para el viento. `RestartLevel` (caída) = `ReloadWith(2)`.
  - **`BP_PlayerCharacter`:** `bScripted` (rama al principio del Tick → `ScriptedTick`: velocidad guionizada + `UpdateArt`). `EnterMenuState` oculta la malla y el paraguas (no el actor: la lluvia es un componente suyo), sin colisión ni movimiento. `BeginEntry` fija el `CameraBoom` en el punto de salida y pone al prota fuera de pantalla andando en modo *Flying*; `GiveControl` devuelve cámara, colisión y control. Los peatones no dan power-ups mientras `bScripted`.
  - **`WBP_Menu`** (`UI/`): un WidgetSwitcher con Título, Principal, Opciones, Pausa, Final y vacío; encima `Fade` (negro) y debajo `Iris` (`M_UI_Iris`, que lee `MPC_UI`: centro, radio y aspecto). Funciones `SetPanel`, `FocusDefault`, `SetFade`, `SetIris`, `SetEndTexts`, `SyncSliders`, `SetGamepadText`. Botones → `PC.MenuAction`; sliders → GI + `ApplyVolumes` + ráfaga.
  - **`BP_PC_Paraguas`:** crea el menú en el primer tick (`InitFlow`, lee `StartMode`), `ShowPanel`, `MenuAction`, `Gust` (solo en fase 0), `MenuInput` (Shift o cualquier botón del mando en el título; Esc/B/Retroceso atrás; Esc/P/Start pausa; reenfoca el botón por defecto si se pierde el foco), `FadeTick`, `EndTick` (iris hacia la puerta o el prota y pantalla final). Shift Wind, F y R solo funcionan en fase 2. En `IMC_Default` se quita `Gamepad_Special_Right` de `IA_Restart`.
  - **`BP_HUD_Paraguas`:** dibuja según la fase: `DrawIntro` (mensaje «Your shift starts in 3:40. Get to work!», timer grande que sube a su sitio y marcador de meta parpadeando), en partida igual que antes, en el final solo el timer. Se quitan los textos viejos de victoria y derrota.
  - **Comprobado en PIE con teclado** (teclas simuladas): título → menú principal (ráfaga registrada en el WindManager), Play → secuencia → el prota entra → partida con viento; pausa (P) → opciones → atrás → Main menu (fundido y recarga al menú principal); derrota (tiempo forzado a 0) → «You're late!» → Play again (recarga directa a la secuencia); victoria (prota llevado a la puerta) → «Congratulations! You made it with 3:29 to spare». Sin errores en el log. **No comprobado:** mando, el iris circular a mitad de cierre (las capturas tardan más que la animación; el final en negro sí), que las ráfagas se noten en los peatones, la caída por alcantarilla con el flujo nuevo y el sonido de los sliders (aún no hay sonidos con clase salvo dos).
  - Notas para agentes: en el DSL de grafos, las llamadas `CallFunction|X` y las de otros objetos van con argumentos con nombre (`:Pin valor`); los bools se leen como `Variables|Default|GetFoo` (sin la b). `StartPlay` choca con una función del GameMode (por eso `StartRun`). En PIE, los actores están en `/Game/Paraguas/Maps/UEDPIE_0_L_City.L_City:PersistentLevel.<Nombre>_C_0`.
  — Siguiente paso: playtest del usuario con teclado y con mando; confirmar las propuestas pendientes de H23.
- **2026-11-24** — H16, edificios altos con desvanecido (D47, D51), por el agente en el editor:
  - El usuario elige desvanecer **el edificio entero** («los obstáculos y NPC es muy importante verlos»), el reparto de alturas 75 % de 5–10 plantas y 25 % de 2–4, y la disolución suave → D80.
  - **Alturas:** `AddRectBuilding` calcula la altura por plantas enteras de `FloorHeight` (300). Si la llamada usa el rango normal (`MinH == MinHeight`), con probabilidad `LowChance` (0,25) el edificio es bajo (`LowMinHeight`–`LowMaxHeight`, 600–1200). `MinHeight`/`MaxHeight` 1500/3000 y `BigMinHeight`/`BigMaxHeight` 1800/3000 (también en la instancia del nivel, que los sobrescribía). Comprobado con trazados: alturas de 600, 1500, 1800, 2700 y 3000.
  - **Material:** `M_Building` (Masked, dither con `DitherTemporalAA`, `ShadowReplace` para conservar las sombras, parámetros `Color` y `Roughness`) y `MPC_Buildings` (`FadedOpacity` 0,15). `MI_BuildingA/B/C` pasan a ser hijas de `M_Building` con sus colores.
  - **Lógica (`BP_CityGenerator`):** `UpdateBuildingFade` con un temporizador de 0,02 s (puesto en BeginPlay) y `SetBuildingFade(Key, Target)`. Variables en la categoría *Desvanecido*: `FadeRadius` 500, `FadeDuration` 0,3 y el estado (`FadedKeys`, `AnimKeys`, `AnimVals`…). `BuildCity` fija un dato por instancia en `BuildingsA/B/C`: la instancia del nivel tenía `NumCustomDataFloats` a 0 y anulaba la plantilla.
  - Primero se probó a animar en el material con el nodo `Time` comparado con `GetGameTimeInSeconds`: no coinciden en PIE y no desvanecía. Ahora el BP anima el valor.
  - **Comprobado en PIE con capturas:** en el título, sin desvanecido un edificio de 18 m llena la pantalla; con él, el edificio desaparece (queda el rastro del dither y su sombra) y se ven la calle y los peatones. En partida, el prota con el paraguas se ve detrás de ese edificio, y los edificios que no tapan la zona siguen sólidos. Medido: la transición va a 0,51 a los 0,15 s y la lista se vacía al terminar. Sin errores de Blueprint en el log.
  - **No comprobado:** cómo se ve en movimiento (parpadeo del dither, edificios que entran y salen) y si con 15–30 m se ve bastante calle por delante; el edificio de la meta desvaneciéndose; el rendimiento con `BP_DebugConsole`.
  - Notas para agentes: el DSL que devuelve `read_graph_dsl` de `BuildCityContent` no se puede volver a escribir tal cual (representa los índices de bucle con nodos `ForLoop` sueltos), y añadir un parámetro a una función no refresca sus nodos de llamada. `MaterialTools` no tiene `ShadowPassSwitch`: es `ShadowReplace`. Los nodos de MPC (`Get/SetScalarParameterValue`) son ambiguos en el DSL y no se pueden usar. `CaptureEditorImage` solo funciona con la ventana del editor visible.
  — Siguiente paso: playtest del usuario del desvanecido y las alturas.
- **2026-11-24** — El usuario da por bueno el desvanecido y pide que se vea la base del edificio, porque chocar con algo que no se ve resulta raro. `M_Building`: si la Z de mundo es menor que `MPC_Buildings.FadeBaseHeight` (100), no se desvanece (nodo `If`), y el material pasa a ser de dos caras para que la base se vea como un murete con el contorno del edificio (D80 ampliada). **Comprobado en PIE con captura:** el edificio desvanecido deja un pie de 1 m y se siguen viendo la calle, los peatones y el mobiliario.
  — Siguiente paso: playtest (altura del pie, rastro del 15 %).
- **2026-11-24** — El usuario ve z-fighting donde la base toca el suelo (con dos caras, la cara de abajo del cubo se veía desde arriba) y pide un murete sólido con techo. `M_Building` vuelve a ser de una cara. `AddRectBuilding` añade a cada edificio un zócalo en el mismo ISM: una caja de `PlinthHeight` (98, categoría *Desvanecido*) de alto, 1 uu metida hacia dentro para no coincidir con las paredes. Queda oculto dentro del edificio, y como mide menos que `FadeBaseHeight` no se desvanece nunca. `UpdateBuildingFade` ignora las instancias de menos de 1,5 m de alto, así que los zócalos no entran en la lista. Las instancias de edificio pasan a ser el doble (edificio + zócalo); nada más recorre estos ISM (la meta no los usa). **Comprobado en PIE con captura:** el edificio desvanecido deja una losa sólida de 1 m con techo y sin parpadeo contra el suelo; los índices desvanecidos son pares (solo edificios).
  — Siguiente paso: playtest.
- **2026-11-24** — El usuario prueba el desvanecido, el zócalo y las alturas jugando: «parece que va bien». Sin probar: el edificio de la meta desvaneciéndose y el rendimiento.
  — Siguiente paso: el edificio de la meta y el rendimiento con `BP_DebugConsole`.
- **2026-11-24** — El usuario plantea un rediseño de la dirección artística para la recta final. Se analiza qué es viable: reutilizar el esqueleto y las animaciones con proporciones nuevas, la animación de coger el viento, normales sacadas de fotos de cuadros, el aspecto mojado (hacen falta luces que se reflejen), la textura plana animada de *Ape Out* y el kit de edificios por piezas (obliga a redondear los tamaños al módulo y a adaptar el desvanecido). Elecciones del usuario: los peatones también cambian, y son los que más; el viento de espaldas, solo animación con la malla algo elevada; *boiling* solo en la ropa, y manos y cabeza iluminadas, a probar; kit por piezas → D81–D84 y nuevo hito H25. No se ha tocado el proyecto.
  Después, el usuario elige un módulo de 200 cm (D84). Se repasa lo que ya hay para no dibujar lo que no se ve: el culling por cámara y por oclusión del motor, `CullDistanceProps/Trees/Buildings` y el LOD de peatones.
  El usuario sube a Drive el boceto de los personajes nuevos (`Ilustración_sin_título.PNG`, sin escala):
  - **Prota:** muy alto y delgado, con piernas y brazos largos y finos, cabeza grande con pinchos de estrella, gafas redondas, nariz de pico, bufanda, chaleco y manos de bola.
  - **Peatones:** traje con corbata, sombrero, torso de caja ancho, piernas finas, pies grandes y manos de bola. Las variantes son de cabeza: con sombrero y antifaz, calvo con ojos grandes, cabeza de seta y otro con cuello alto y gafas encima.

  Se explica al usuario cómo fotografiar los cuadros (color con luz difusa, cuatro fotos con luz rasante para las normales).
  El usuario pasa una referencia para los edificios (maqueta brutalista con ventanas como huecos irregulares) y define la paleta → D85. El cuadro que mencionaba para el *mood* no llegó adjunto.
  — Siguiente paso: prueba de look de H25.
- **2026-11-24** — H25, prueba de look montada (todo provisional, en `Content/Paraguas/LookTest/`; no toca el juego):
  - **Blender:** tres bloques brutalistas provisionales (`SM_LookTest_BlockA/B/C`, 600×400×900, 400×400×1500 y 800×600×600) con huecos de ventana irregulares por módulo de 200 y planta de 300, hundidos 70 cm, aristas biseladas. Hechos con un script en una escena temporal dentro de `Hero.blend`, exportados a `ArtSource/Export/LookTest/` y la escena borrada; `Hero.blend` queda como estaba.
  - **Nivel `L_LookTest`** (copia de `L_TestWind`): una calle con seis bloques y el prota (`SK_Hero` como SkeletalMeshActor con `A_Run` en bucle y la ropa con *boiling*).
  - **Materiales** (nodos Custom en HLSL, ruido procedural mientras no hay texturas de cuadros):
    - `M_LT_Concrete`: mezcla de los tres colores de la paleta, grano, regueros verticales, manchas mojadas (rugosidad baja), relieve por ruido y **deformación de aristas por World Position Offset** en coordenadas de mundo (`WobbleAmp` 18).
    - `M_LT_Window`: hueco oscuro y brillante; un 30 % de ventanas encendidas (amarillo o verde).
    - `M_LT_Ground`: losas de 2 m, paleta clara, charcos con reflejo y **ondas de gotas animadas**.
    - `M_LT_ClothBoil` (+ `MI_LT_Cloth_*`): ropa *unlit* con trazos verticales que saltan a 8 fps (posición antes del *skinning*, así la textura va pegada a la ropa). Piel y pelo, con sus materiales iluminados.
  - **Luz:** direccional débil y fría, niebla violeta con niebla volumétrica, cielo lavanda, postproceso con viñeta, grano y sombras hacia violeta.
  - **Visto en capturas:** el prota naranja destaca mucho; los reflejos de las ventanas en los charcos y las aristas torcidas funcionan. Los charcos aún parecen manchas desde la cámara de juego. La ropa *unlit* brillaba demasiado: se bajaron sus colores, sin volver a comprobarlo. El *boiling* casi no se aprecia a la distancia de juego.
  - **Notas para agentes:** en `MaterialExpressionCustom`, las `inputs` se añaden de una en una con el elemento completo (`inputName` + `input`), o falla con «elements changed alongside the size change». `bTangentSpaceNormal` (no `tangentSpaceNormal`). La salida de un Custom sin salidas extra se conecta con su nombre real (`get_expression_output_names`). `PreSkinnedPosition` solo existe en el vertex shader: pasarlo por un `VertexInterpolator`. `CaptureViewport` devuelve la imagen en base64 a un archivo; se decodifica con Python.
  — Siguiente paso: el usuario mira `L_LookTest` en el editor y da su opinión; después, las texturas de sus cuadros.
- **2026-11-24** — H25, texturas de los cuadros del usuario en la prueba de look:
  - **Fotos recibidas** (descargas de Drive, en HEIC; Windows no tiene el códec HEVC: se convierten con `pillow-heif` en un entorno temporal de `uv`):
    - 13 fotos cenitales de dos cuadros: uno liso (rosas, olivas, azules) y otro con mucho empaste (azul, amarillo, rojo).
    - 4 fotos con luz desde varios lados. No sirven para sacar el relieve: domina la luz de la sala, la lámpara cambia poco la imagen y el encuadre se mueve entre fotos.
    - 5 fotos del **cuadro de un edificio** (ocre, amarillo pálido, verde lima, cielo gris azulado con chorreones), que el usuario elige como **paleta y *mood* del entorno**.
  - **Texturas** en `ArtSource/Paintings/Textures/` (script en `ArtSource/Paintings/Tools/maketex.py`):
    - Recorte, quitar el degradado de luz de la foto, hacerla repetible (mezcla por ejes con la copia desplazada) y normal sacada del brillo (paso alto, formato DirectX).
    - `T_Paint_Facade` (del cuadro del edificio), `T_Paint_Wall` (azul, oliva y ocre), `T_Paint_Ground` (grises), `T_Paint_Grass` (hierba con empaste), `T_Paint_Drip` (chorreones) y `T_Paint_Stroke_Mask` (pinceladas rojas en grises, giradas a vertical, para el *boiling*).
  - **Paleta** del cuadro del edificio (k-means) en `ArtSource/Paintings/Reference/Palette_Mood_8309.png`: grises verdosos, oliva, ocre, amarillo pálido y marrón oliva.
  - **Materiales de `L_LookTest`:**
    - `M_LT_Concrete`: `T_Paint_Facade` proyectada por ejes en coordenadas de mundo (`TexScale` 400), teñida por la paleta del cuadro (`TexColor` 0,85).
    - `M_LT_Ground`: textura de grises teñida con la paleta del suelo, normal del cuadro, charcos y ondas.
    - `M_LT_ClothBoil`: el trazo de `T_Paint_Stroke_Mask` salta de posición 8 veces por segundo.
  - **Resultado:** la calle se parece al cuadro (edificios oliva y amarillos apagados, suelo gris azulado). El prota naranja se fundía con los edificios amarillos; de prueba, se pone **chaqueta roja y bufanda azul cobalto**, que contrastan con el amarillo verdoso. Postproceso con la saturación a 0,95.
  - **Ajustes pedidos por el usuario** (mismo día):
    - **Edificios** más desaturados, que parezcan de piedra, manteniendo la textura: paleta de grises cálidos y `TexColor` 0,3.
    - **Ropa:** el *boiling* parecía un material emisivo. `M_LT_ClothBoil` pasa a iluminado (rugosidad 0,9), con el trazo más grande y contrastado (`TexScale` 90, dos muestreos del trazo y `Contrast`) y **la silueta tiembla a saltos**: World Position Offset por celdas de 4 cm que cambian a 8 fps (`Jitter` 0,8 cm).
    - **Calle:** «con más gracia, verdes y morados; no pasa nada si no es realista». Primero losas de colores; el usuario ve la repetición y pide algo **orgánico, como un mar de plastilina**. `M_LT_Ground` ya no tiene losas ni cuadrícula:
      - manchas de verde, morado y gris verdoso que fluyen (ruido deformado);
      - la textura del cuadro muestreada dos veces (girada, a otra escala y deformada) y mezclada por ruido, para que no se note la repetición;
      - ondulaciones suaves de plastilina (`ClayBump` 0,6);
      - charcos (`Puddles` 0,62) y ondas.
  - **Valoración del usuario:** «el *boiling* me encanta». Del suelo le gusta el relieve fuerte de la primera versión de plastilina (el de la segunda queda demasiado suavizado) y pide un punto intermedio. Los charcos y las ondas le gustan, pero de lejos se notan poco. Cambios:
    - relieve de tres capas de ruido (`ClayBump` 0,75, `Bump` 0,12);
    - charcos más grandes (`PuddleScale` 0,17, `Puddles` 0,58);
    - ondas en celdas de 1,25 m (`RippleScale` 0,8) y más marcadas (`RippleStr` 1,2).
  - **Instancias para tocar en vivo:** `MI_LT_Ground` (asignada al suelo), `MI_LT_Concrete` y `MI_LT_Window` (asignadas a los bloques), hijas de los `M_LT_*`.
  - **Fundido de edificios con el suelo** (pedido por el usuario):
    - Los colores del suelo pasan a una colección compartida, `MPC_LT_Ground` (`GroundA/B/C` y `BaseBlendHeight` 70).
    - `M_LT_Concrete` calcula en el pie de cada muro el mismo color del suelo (mismo ruido en coordenadas de mundo), así casa sin costura. Sube con un borde irregular hasta unos 70 cm y deja encima una franja mojada más oscura y brillante.
    - Desde entonces **los colores del suelo se cambian en `MPC_LT_Ground`**, no en `MI_LT_Ground`.
    - Para el juego final, la técnica estándar sería un Runtime Virtual Texture del suelo; aquí no hace falta, porque el suelo es una función del mundo.
  - **Luz** (el usuario: sombras duras de día soleado, color muy neutro):
    - `DirectionalLight`: `lightSourceAngle` 22 para sombras suaves de día nublado, intensidad 1,3 y color amarillo pálido cálido.
    - `SkyLight`: 1,7 y lavanda, con el hemisferio inferior violeta.
  - **Boiling en todo el prota y ropa plana** (pedido por el usuario):
    - Nuevo `M_LT_BoilFlat`: copia de `M_LT_ClothBoil`, *unlit*, emisivo = trazo × `FlatBright` (0,7). Con eso la ropa queda plana, sin volumen. Las `MI_LT_Cloth_*` pasan a ser hijas de este.
    - Piel y pelo, con *boiling* iluminado: `MI_LT_Boil_Skin` (contraste 0,6) y `MI_LT_Boil_Hair`, hijas de `M_LT_ClothBoil`.
  - **Proyección triplanar alineada al mundo** (lo que el usuario quería decir con mezclar edificios y suelo):
    - `M_LT_Concrete` mezcla las tres proyecciones según la normal (peso `|N|^6`), en vez de quedarse con el eje dominante. Es para el color y la normal de `T_Paint_Facade`.
    - En el pie del muro proyecta igual la **textura y la normal del suelo** (`GTexC/GTexN`, `GTexScale` 300, `GBump` 0,5), teñidas con `MPC_LT_Ground`, y las mezcla con el borde irregular.
  - **El usuario ha tocado la luz en el editor** (se respeta): niebla con densidad 0,5 y verde azulada, `SkyLight` azulado, sol amarillo verdoso.
  - **Suelo por zonas, hierba y charcos a saltos** (ideas del usuario; él eligió el orden: zonas → hierba → reflejos, y para los reflejos la opción de mover la superficie a saltos en vez del reflejo plano de cómic):
    - **Zonas** a partir de la cuadrícula de la ciudad (`Pitch` 3200, `StreetW` 800, `SideW` 250, con el borde ondulado):
      - **calzada:** la plastilina, más oscura (`RoadDark` 0,75);
      - **aceras y plazas:** **baldosas irregulares** (Voronoi deformado, `TileSize` 70, juntas oscuras, losas abombadas con `TileBump`, color por losa a partir de la paleta).
    - **Hierba** con `T_Paint_Grass` (`GrassScale` 250): parches verdes y amarillos (`MPC_LT_Ground.GrassA/GrassB`), sobre todo en el interior de manzana y algo en las aceras, y **entre las juntas de las baldosas**. Sin charcos ni brillo.
    - **Charcos con *boiling*:** la superficie del charco se deforma a saltos (`BoilFPS` 8, `PuddleBoil` 0,25), así el reflejo real salta al ritmo del prota, y las ondas también van a saltos.
    - El relieve de la textura (`Bump`) ya solo afecta a la calzada; las baldosas usan `TileBump`.
    - Se respetan los valores que el usuario había puesto en `MI_LT_Ground` (`Bump` 4, `ClayBump` 1,34, `Puddles` 0,5, `PuddleScale` −0,25, `TexScale` 586…). Con ellos los charcos cubren casi toda la calzada.
    - **Para el juego:** el pie de los edificios aún usa el color de plastilina, no el de las baldosas.
  - **Bordillo por baldosas** (pedido por el usuario, que ya había ajustado las baldosas a su gusto):
    - Cada losa decide entera si es acera o calzada según dónde cae su centro (el Voronoi devuelve el punto de la celda), así el borde sigue la forma de las baldosas.
    - **Baldosas sueltas** en la calzada junto al borde (`LooseChance` 0,35, hasta `LooseDist` 120 cm).
    - **Huecos** (`MissingChance` 0,05, más cerca del borde).
    - **Losas levantadas** (`LiftChance` 0,14, `LiftAmt` 0,7): inclinadas por la normal, con la junta más abierta y oscura y un lado más claro.
    - Los charcos ya no cortan las baldosas: el agua solo entra en las juntas.
  - **Hierba en 3D (matas que se doblan con `MPC_Wind`):** se deja para cuando el look pase a `L_City` (generador, viento y rendimiento). Lo pide el usuario porque la hierba pintada se nota poco.
  - **Más cartoon** (el usuario lo propone y elige contornos + *boiling* del mundo; el sombreado por bandas queda en reserva):
    - ***Boiling* sutil del mundo**, más lento que el de los personajes para que no compita con ellos. Parámetros en `MPC_LT_Ground`: `WorldFPS` 4, `WorldBoil` 5 cm y `WorldJitter` 1 cm.
      - Edificios: la textura triplanar salta de posición y los vértices tiemblan por celdas de 40 cm.
      - Suelo: toda la deformación (manchas, plastilina, baldosas) salta un poco.
    - **Contornos de tinta:** postproceso `M_LT_Ink` / `MI_LT_Ink`, en el `PostProcessVolume` (*weighted blendables*), antes del *tonemapper* (`BL_SceneColorAfterDOF`).
      - Detecta los bordes por la profundidad: siluetas por el salto de profundidad (`SilT`) y aristas y pliegues por su segunda derivada (`CreaseT`). No usa las normales, para no dibujar las texturas.
      - Lee a dos distancias para engordar la línea (`Thickness` 3) y la oscurece multiplicando por `InkColor` (violeta muy oscuro).
      - La línea tiembla a 6 fps (`Jitter`, `Wobble`) y se desvanece con la distancia (`FadeStart`/`FadeEnd`).
    - **Ojo, para agentes:** `CaptureViewport` no aplica bien este postproceso (sale un marco borroso y casi sin líneas); en el viewport real funciona. Comprobado con la vista de depuración en rojo: siluetas de edificios, ventanas, pie de los muros y contorno del prota. El resultado final con la tinta no se ha visto: el editor no redibuja sin el foco.
    - **El usuario lo ve y no le gusta el contorno: se quita** del `PostProcessVolume`. `M_LT_Ink`/`MI_LT_Ink` siguen en la carpeta, sin usar. El *boiling* del mundo se mantiene.
  - **Color de las baldosas** (pedido por el usuario: que varíen entre sí, verdecitas y rositas):
    - Cada losa elige entre `MPC_LT_Ground.TileA` (verde claro) y `TileB` (rosa) por su número aleatorio, con algo de brillo distinto por losa.
    - `TileVar` (0–1) controla cuánto se separan: con 0, todas toman el color medio.
    - Ya no salen de los colores del suelo (`GroundA/B/C`).
  - **Kit de edificios: `ArtSource/Buildings.blend` preparado para el usuario** (hecho con un Blender aparte en segundo plano):
    - Colección `Kit`, con 15 cajas provisionales a medida y bien orientadas:
      - `SM_Bld_Wall_Win_A–F`, `SM_Bld_Wall_Blank` y `SM_Bld_Ground_Door/Shop/Blank` (200×40×300);
      - `SM_Bld_Corner` (40×40×300) y `SM_Bld_Parapet` (200×40×60);
      - `SM_Bld_Roof_Caseta/Deposito/Losa`.
    - Colección `Guides`, con las cajas guía en alambre.
    - Colección `Ref_Montaje`: fachada de 3×3 con esquina, lateral y pretil, hecha con copias enlazadas, así se actualiza al editar las piezas.
    - Unidades en cm, fachada en y = 0 mirando a −Y y pivote abajo en el centro de la cara exterior.
    - Materiales `M_Bld_Facade` y `M_Bld_Window`.
    - Textos `LEEME` (reglas) y `export_kit` (exporta cada pieza a `ArtSource/Export/Buildings/`).
  - **Color por edificio** (lo previsto en §12.4, probado en `L_LookTest`):
    - Tira de paleta provisional `T_Palette_Buildings_Test` (10 tonos: los del cuadro del edificio más terracota, rosa piedra, gris azulado y verde oliva; filtro *nearest*, sin mips).
    - `M_LT_Concrete` lee un número por edificio, `BldRand`: dato de primitiva índice 1 en los actores de prueba. En el generador será un dato por instancia del ISM, junto al del desvanecido, el mismo para todas las piezas de un edificio.
    - Con ese número toma un color de la tira y cambia el tono del color final conservando su luminosidad (`PalAmt` 0,9, `PalSat` 2,2 para que pueda con el `TexColor` 5,1 del usuario).
    - Más una variación por planta (`FloorVar` 0,05) y la planta baja algo más oscura (`GroundFloorDark` 0,85).
    - Los seis bloques de prueba tienen números distintos.
    - **Nota técnica:** el dato de primitiva puesto por propiedad no se ve hasta que el componente se refresca (se movió y se devolvió cada bloque).
  - **El usuario modela casi todo el kit** en `Buildings.blend` (un primer intento de `Wall_Win_A–C` se reseteó a la caja a petición suya; el visor tenía el recorte a 10 m por la escala en cm y se puso a 1–100000). Revisión del agente, con el archivo guardado:
    - **Bien:** muros con ventana redonda, rendija, ventana pequeña, arcos…, planta baja con puerta, escaparate y ciega, esquina y pretil. De 68 a 168 triángulos, sin giros ni escalas, bordes en x = ±100 y de z 0 a 300 en casi todas.
    - **Pendiente:**
      - ninguna pieza usa aún `M_Bld_Window`, así que los huecos no se oscurecen ni se encienden;
      - `Wall_Blank` se sale del módulo (x de −101,1 a 103,2, z 300,6, y 41,6);
      - `Wall_Win_D` tiene 4 aristas abiertas en x = −100;
      - `Corner` llega a z 299,9;
      - las tres piezas de tejado siguen siendo cajas.
    - **Arreglado por el agente** (a petición del usuario; guardado):
      - `M_Bld_Window` en el fondo de cada hueco: una cara por muro con ventana y por escaparate, cuatro en la puerta;
      - `Wall_Blank` ajustada al módulo (13 vértices);
      - `Wall_Win_D` sin vértices duplicados (sin aristas abiertas);
      - `Corner` de 0 a 300 (8 vértices).

      Solo quedan las piezas de tejado, que son diseño del usuario.
  - **Kit completo:** el usuario modela las tres piezas de tejado (`Roof_Caseta` 196 triángulos, `Roof_Deposito` 294, `Roof_Losa` 32). Revisadas las 15 piezas: medidas, materiales, sin giros ni escalas y sin aristas abiertas. **Exportadas** con `export_kit` a `ArtSource/Export/Buildings/` (15 FBX) y `Buildings.blend` guardado. La importación a Unreal queda pendiente: el editor estaba cerrado.
  - **Kit en Unreal:**
    - Importado en `/Game/Paraguas/Meshes/City/Kit/` (15 mallas). Los huecos `M_Bld_Facade`/`M_Bld_Window` se asignan a `MI_LT_Concrete`/`MI_LT_Window`.
    - En Unreal la fachada mira a **+Y**, con el grosor hacia −Y (el FBX invierte Y). Giros por lado: +Y 0°, −X 90°, −Y 180°, +X −90°. La esquina va en el extremo «izquierdo» local de cada lado, con el mismo giro, y así cubre las cuatro esquinas.
    - **Cuatro edificios de prueba en `L_LookTest`** (carpeta `LookTest/Kit/Edificio1–4`, 390 actores; los bloques provisionales quedan ocultos):
      - 4×3 módulos y 4 plantas; 3×2 y 6 plantas; 3×3 y 3 plantas; 4×3 y 7 plantas;
      - planta baja con escaparates, ciegas y una puerta en un lado a la calle;
      - plantas al azar entre `Wall_Win_A–F` y `Wall_Blank`, esquina por planta y pretil;
      - un cubo de relleno como tejado y 1–2 piezas de tejado al azar;
      - color por edificio con el dato de primitiva.
    - Funciona. Con el `WobbleAmp` 32 del usuario, los edificios altos se curvan mucho.
    - Pendiente: generador (D84) y desvanecido por edificio.
  - **Ventanas tapadas y remates de color** (pedido por el usuario):
    - Muchos huecos no enseñaban el material de ventana. No era la deformación: el cubo de relleno estaba metido solo 25 cm y el fondo de los huecos llega a 22–38 cm. **El relleno (y en el juego, la caja de colisión y tejado) debe ir metido al menos 41 cm por detrás de la fachada.**
    - Tercer material **`M_Bld_Trim`** en `Buildings.blend`, asignado por el agente:
      - caras que sobresalen de la fachada (marcos, alféizares, cornisas);
      - jambas de los huecos;
      - `Corner` y `Parapet` enteras.
    - Reexportado y reimportado; los 390 actores se rehicieron.
    - En Unreal, `MI_LT_Trim` (hija de `MI_LT_Concrete`) lee otra tira, `T_Palette_Trim_Test` (verdes, rosas y lila), con el mismo `BldRand`. Cada edificio tiene su color de cuerpo y su color de remates (`PalAmt` 0,95, `PalSat` 2,6, sin oscurecer la planta baja).
  — Siguiente paso: el usuario pasa texturas pintadas a mano (Procreate) y se le enseña a cambiar los colores en las instancias. Antes valían un segundo cuadro de edificio o tablas pintadas a propósito (el usuario lo propone si tiene tiempo). Para relieve real: habitación a oscuras, una sola lámpara rasante y el móvil fijo.
- **2026-11-25** — H25, **el kit en el generador** (D86, aceptado por el usuario):
  - **Materiales** (`M_LT_Concrete`, de la que cuelga `MI_LT_Trim`, y `M_LT_Window`):
    - Pasan a *Masked* con `DitherTemporalAA` y `ShadowReplace`, como `M_Building`.
    - Leen por instancia: `PerInstanceCustomData` 0 es el número de color, y de 1 a 5, el centro, el tamaño y la altura del edificio. Si no hay datos por instancia, el color sale del dato de primitiva índice 1 (así siguen funcionando los actores de `L_LookTest`).
    - Un nodo Custom (`LT_Fade`) aplica la regla de D80, gradual en `FadeSoft` (150 uu), con los valores nuevos de `MPC_Buildings`: `FocusX/FocusY` (punto del suelo al que mira la cámara), `FadeSlope`, `FadeRadius` y `FadeSoft`. Por debajo de `FadeBaseHeight` no se desvanece.
  - **`BP_CityGenerator`:**
    - `AddRectBuilding` redondea el ancho y el fondo a múltiplos de 200 (mínimo 200). `L_City` regenerada y guardada: unos 6.430 edificios.
    - Variables nuevas en la categoría *Kit*: `Bld*` (datos de cada edificio), `KitMeshes` (las 15 piezas y un cubo), `KitComps`, `SlotBX/SlotBY`, `KitQueue`, `KitTmp`, `KitGrid` y `bKitEnabled`.
    - `KitStart`, al final del `BeginPlay`: lee las cajas (`BuildingsA/B/C`, sin los zócalos), guarda los datos de cada edificio con su manzana, **oculta las cajas** (la colisión sigue) y crea 25 ranuras × 16 componentes ISM (sin colisión, distancia de dibujado 12000). Después monta las 25 manzanas y pone los temporizadores `KitUpdate` (0,25 s) y `KitTick` (0,05 s).
    - `KitUpdate`: toma el punto del suelo al que mira la cámara (vale también en los menús, sin jugador) y la ventana de 5×5 manzanas a su alrededor. Cada manzana va a la ranura (bx mod 5, by mod 5), y si cambia, entra en la cola.
    - `KitTick`: monta una manzana de la cola. `KitBuildSlot` vacía la ranura y llama a `KitBuildBuilding` con cada edificio de esa manzana.
    - `KitBuildBuilding`: el mismo montaje que en `L_LookTest`, pero determinista con `Hash01` (puerta en el lado 0 o 2, plantas al azar, esquina por planta, pretil, cubo de tejado metido 41 cm y 1–2 piezas de tejado).
    - `UpdateBuildingFade` ya solo publica el foco en `MPC_Buildings`: quitado el desvanecido por instancias. `SetBuildingFade` y las variables de animación ya no se usan.
  - **Comprobado en PIE (pantalla de título):** se leen los 6.430 edificios, se crean los 400 componentes, se asignan las 25 manzanas y la cola se vacía. Se ve un edificio del kit con sus colores y los cercanos desvanecidos, con su sombra.
  - **No comprobado:** jugando y cruzando manzanas (tirones), rendimiento con `BP_DebugConsole` y el suelo de `L_City`, que sigue con su material antiguo.
  - **Notas para agentes:**
    - En el DSL, `(if (Utilities|IsValid x) …)` crea el nodo *IsValid* con salidas de ejecución y no conecta nada: hay que usar la forma `(Utilities|IsValid x (:"Is Valid" …) (:"Is Not Valid"))`.
    - No existe `%` como operador: es `Math|Integer|%(Integer)`.
    - `write_graph_dsl` pide `code`, no `dsl`.
    - Para reescribir desde `read_graph_dsl` hay que quitar los `bind` de literales (sustituir el valor) y pasar las llamadas a funciones propias con argumentos con nombre (`:A :B :C` en `Hash01`).
    - `get_node_type_pins` no deja nodos en el grafo.
    - En PIE, `CaptureViewport` pide `captureTransform`; se usa `CaptureEditorImage`.
  — Siguiente paso: playtest del usuario cruzando manzanas, ver los tirones y medir con `BP_DebugConsole`. Después, pasar el suelo de `L_LookTest` a `L_City`.
- **2026-11-25** — Playtest del usuario del kit en `L_City`: «me ha funcionado genial». Único problema: detrás de un edificio, la máscara que lo desvanece «distorsiona un poco».
  - Causa probable: el dither temporal (`DitherTemporalAA`) cambia cada fotograma y el TSR lo emborrona al moverse, y el *boiling* de las aristas lo empeora.
  - Cambio: en `M_LT_Concrete` y `M_LT_Window`, el dither temporal se sustituye por una **trama de puntos fija en pantalla (halftone)**, un nodo Custom `LT_Halftone` con una rejilla girada 45°. El radio del punto crece con la opacidad: de 0 a la opacidad completa (sin máscara). El tamaño de la celda va en `MPC_Buildings.DotSize` (7 px). Con `FadedOpacity` 0,15, los puntos quedan muy pequeños: el rastro se nota poco.
  - **No comprobado en movimiento:** el usuario lo juzga jugando.
  - **Confirmado por el usuario:** «sí, mucho mejor». La trama halftone se queda como forma del desvanecido (concreta D86).
  — Siguiente paso: pasar el suelo, la luz y la niebla de `L_LookTest` a `L_City`, y medir el rendimiento con `BP_DebugConsole`.
- **2026-11-25** — H25, **el look de `L_LookTest` pasado a `L_City`** (pedido por el usuario):
  - Copiados, con los retoques del usuario:
    - `DirectionalLight`: 1,3, amarillo pálido, `lightSourceAngle` 22, rotación de pitch −86 (casi cenital).
    - `SkyLight`: 1,7, violeta, hemisferio inferior violeta, indirecta 1,55.
    - `ExponentialHeightFog`: densidad 0,1, caída 0,15, *inscattering* rosa violeta y niebla volumétrica.
  - `PostProcessVolume` nuevo, `PP_Look` (sin límites, carpeta *Lighting*): saturación 0,95, sombras hacia violeta, viñeta 0,55 y grano 0,25.
  - El suelo (`Floor_0`) pasa a `MI_LT_Ground`. Las zonas casan con la ciudad, porque las calles están en múltiplos de `Pitch` desde el origen (`HalfSize` = 18 × 3200).
  - Comprobado en PIE (título): calzada de plastilina, charcos, aceras de baldosas, el kit y la lluvia.
  - **Ojo:** la alcantarilla se ve como un disco morado difuso; la regla (D25, D69) pide un disco oscuro bien legible. Falta revisarla con el usuario.
  - Los materiales siguen en `Content/Paraguas/LookTest/`: conviene moverlos a `Materials/` antes de cerrar H25.
  — Siguiente paso: playtest del usuario en `L_City` (look, alcantarillas, rendimiento con `BP_DebugConsole`).
- **2026-11-25** — Playtest del usuario de `L_City` con el look nuevo: «funciona guay». Quizá ha bajado algo el rendimiento: **la optimización se deja para más adelante** (lo decide el usuario). Pide alcantarillas negras sin reflejos, que parezcan agujeros, y el *boiling* del mundo y la paleta en los objetos.
  - **`M_LT_Hole`:** *unlit*, casi negro (0,002). `MI_Manhole` pasa a ser hija suya. Comprobado de cerca: disco oscuro y bien recortado sobre la plastilina (D25, D69).
  - **`M_LT_Prop`** (para el mobiliario y los voladores; mismo parámetro `Color` que `BasicShapeMaterial`):
    - textura `T_Paint_Wall` en triplanar con su normal (`TexScale` 150, `TexAmt` 0,8, `Bump` 0,35) y manchas mojadas (`Wetness` 0,5);
    - deformación de vértices por ruido (`WobbleAmp` 4 cm);
    - *boiling* del mundo, leído de `MPC_LT_Ground` (`WorldFPS`, `WorldBoil`, `WorldJitter`): la textura salta y los vértices tiemblan por celdas de 20 cm. Es barato: solo WPO y un desplazamiento de UV.
  - Cambiadas de padre, con colores de la paleta:
    - `MI_TreeTrunk`: ciruela oscuro.
    - `MI_DebrisHuge` (copa y voladores enormes): verde oliva.
    - `MI_SignPole`: gris lila.
    - `MI_DebrisHeavy` (placa de señal): **de rojo a mostaza**, para no confundirse con el prota.
    - `MI_Mailbox`: verde azulado.
    - `MI_Bin`: violeta.
    - `MI_DebrisLight` (cajas): ocre pálido.
    - `MI_DebrisMedium`: rosa.
    - `MI_ManholeCover`: pizarra oscuro.
  - Sin tocar: power-ups (`M_PickupGlow`), `MI_Goal` y `MI_Pedestrian`.
  — Siguiente paso: playtest del usuario de los objetos y las alcantarillas.
- **2026-11-25** — **Commit, push y unión con el trabajo de OlmoPM.**
  - Commit `b5f8766` de H25 en la rama `h25-direccion-artistica`, subido.
  - Al pasar a `main`: con Unreal abierto, el cambio de rama quitó y revirtió archivos del disco (algunos estaban bloqueados). Se recuperaron todos del commit, sin pérdidas.
  - `origin/main` tenía «Ajustes de items y lvl» (`f9d2a3d`, OlmoPM). Cambia `DA_GameTuning`, que entra sin conflicto, y `L_City.umap`, binario y cambiado por los dos.
  - Unión `c9b3609`: nos quedamos con nuestro mapa. Sus cambios se sacaron comparando en el editor su mapa con el de la base (copias temporales, ya borradas). Solo tocó el generador, y se aplicaron a nuestro `L_City`:
    - `Seed` 19566, `Blocks` 38, `Pitch` 3100, `StreetWidth` 600;
    - `EmptyChance` 0,3, `BigChance` 0,3, `PlazaChance` 0,05;
    - `TreeChance` 0,2, `FurnitureChance` 0,6, `BinShare` 0,5, `SignChance` 0,7;
    - `GoalMaxSetback` 800.
  - **`MI_LT_Ground` pasa a `Pitch` 3100 y `StreetW` 600** para que el suelo case con las calles. Unos 5.570 edificios. Comprobado en PIE. Tabla de §13 actualizada.
  - **Notas para agentes:**
    - No cambiar de rama con Unreal abierto: Git no puede escribir los `.uasset` bloqueados y el disco queda a medias.
    - Para comparar mapas binarios: sacar cada versión con `git show <rev>:ruta | git lfs smudge` a una subcarpeta de `Content` con el **mismo nombre de archivo** (si se renombra, no carga) y comparar las propiedades de los actores con `ObjectTools`.
    - Si se cambian `Pitch` o `StreetWidth` del generador, hay que cambiar también `Pitch`/`StreetW` de `MI_LT_Ground`.
- **2026-11-25** — H25, **tapa de alcantarilla pintada y concepts de personajes** (pedido por el usuario):
  - **Recibido:** cuatro fotos de un cuadro de esta mañana (cara redonda con cuernos sobre fondo azul), en `ArtSource/Paintings/Reference/Manhole_1–4.jpg`; y los concepts del prota y de los peatones, en `ArtSource/Reference/Characters/` (`Concept_Color`, `Concept_Sheet`, `Body_Wide`, `Body_Flared` y `Head_*`, en el mismo lienzo y alineados; copias `.png` con fondo transparente hechas con `ArtSource/Tools/ref_alpha.py`).
  - El usuario elige: **la cara va en la tapa** y el agujero sigue negro (D87); **él modela** a Ito y a los Workers, y el agente prepara y revisa (D88). Ya ha creado `ArtSource/Ito.blend` (copia de `Hero.blend`) y `ArtSource/Worker.blend` (copia de `Human.blend`).
  - **Textura de la tapa:** `ArtSource/Paintings/Tools/maketex_manhole.py` recorta el disco de `Manhole_2.jpg` (centro 507, 722; radio 410 px) a 1024 px, con alfa del disco y normal sacada del brillo → `T_Paint_Manhole_BC/_N`, importadas en `/Game/Paraguas/LookTest/Textures/` (la normal en `TC_Normalmap`, sin sRGB).
  - **`M_LT_ManholeCover`** (copia de `M_LT_Prop`, con el mismo *boiling*, deformación y mojado): en las caras planas del cilindro (`|z local| ≥ CapZ` 49) pone la cara con su normal, por posición local; el canto sigue con la textura triplanar y `Color`. Parámetros nuevos `FaceC`, `FaceN`, `FaceRad` 50, `CapZ` 49, `FaceBright` 1 y `FaceBump` 0,5. `MI_ManholeCover` pasa a ser hija suya. **Comprobado** con una tapa de prueba en `L_City` (ya borrada): la cara se ve entera en el disco.
    - **Nota para agentes:** `LocalPosition` tiene que ir con `ExcludeOffsets`: con la deformación de vértices incluida, la escala 0,08 de la tapa multiplica el temblor en z local y la cara se rompía en triángulos.
  - **Planos de referencia en `Worker.blend`** (guardado antes y después): colección `Ref_Concepts` con siete empties de imagen (`Ref_Body_Wide`, `Ref_Body_Flared` y `Ref_Head_*`), detrás del personaje (y = 80, separados 0,5), de frente, con transparencia 0,7 y sin poder seleccionarse. Visibles `Ref_Body_Wide` y `Ref_Head_HatMask`; el resto, ocultos (se encienden en el outliner). `Ref_Front` (referencia antigua) oculto y la armature en pose de reposo (`pose_position` REST).
    - **Escala:** 0,1408 cm por píxel, para que la figura con sombrero mida 160 cm (la armature actual); los pies en z = 0 y el centro del personaje en x = 0.
    - **Comparado con el rig:** en el concept el cuello del traje queda a 147 cm (el rig tiene `neck_01` a 131), los hombros a unos ±40 cm (el rig, ±17) y las manos a unos 58 cm de altura (el rig, 86–92). Hay que mover las articulaciones en Edit Mode sin cambiar el *roll* (D81) antes de pesar.
  - **Planos de referencia en `Ito.blend`** (guardado antes y después; el agente lo abrió en la ventana de Blender conectada al MCP, que tenía `Worker.blend` ya guardado): `Ito_Front.png` y `Ito_Side.png` recortados de `Concept_Color` (el perfil, en espejo para que mire a −Y en la vista lateral derecha). Colección `Ref_Concepts` con `Ref_Ito_Front` (detrás, y = 80) y `Ref_Ito_Side` (x = −80, para la vista lateral, numpad 3), transparencia 0,7 y sin poder seleccionarse. `Ref_Front` oculto y `HeroRig` en pose de reposo.
    - **Escala:** 0,1215 cm por píxel: la figura entera, con las puntas de la estrella, mide 180 cm (la cabeza de `HeroRig` acaba en 180,8). Pies en z = 0, centrado en x = 0 (frente) e y = 0 (perfil).
    - **Comparado con el rig:** la estrella mide unos 41 cm de alto; el chaleco empieza hacia 139 cm (`neck_01` a 150) y acaba hacia 79 cm, con piernas muy largas (`pelvis` a 101); las manoplas quedan hacia 73 cm (`hand_r` a 98–105).
  — Siguiente paso: el usuario modela Ito y los Workers sobre las referencias (y avisa para ajustar las armatures y pesar). Playtest de la tapa en el juego (si se ve demasiado clara, bajar `FaceBright`).
- **2026-11-26** — H25, **revisión del modelo de Ito** (hecho por el usuario en `Ito.blend`):
  - Piezas: `Head` (bola con pinchos, 362 triángulos), `Eyes` (gafas y ojos), `Body` (chaleco y mangas, espejo + *Smooth by Angle*), `Legs`, `Sphere` (manoplas) y `Plane` (bufanda colgando por delante, con *Solidify*). Unos 1.900 triángulos en total; sin giros ni escalas; mallas cerradas (las piernas, abiertas por arriba, dentro del chaleco; 4 aristas raras en las gafas, sin importancia). Sin materiales ni pesos todavía. Movidas de `Guides` a una colección nueva, `Ito` (guardado).
  - Se lee bien desde arriba (la corona de pinchos y las mangas) y se parece al concept.
  - **Diferencias con `HeroRig`:** hombros hacia 128–130 cm (el rig, 145), manoplas a 72 cm (`hand_r` a 105), chaleco hasta 77 cm y caderas hacia 76 (`thigh` a 91,5). El cuello cuadra (150). Hay que mover las articulaciones antes de pesar.
  - El usuario decide que **la bufanda gire entera alrededor del cuello** hasta quedar a favor del viento, y **reutilizar el maletín** → D89.
  - **`HeroRig` ajustado a Ito** (`Ito.blend`, guardado antes y después; *roll* de cada hueso conservado, D81):
    - `pelvis` 80–92, `spine_01` 92–112, `spine_02` 112–136, `neck_01` 139–148, `head` 148–178.
    - Brazos (izquierdo; el derecho en espejo): clavícula de (2,7, 0, 136) a (17, 0,4, 131); codo (28,5, 1,3, 103); muñeca (39, 0,6, 77); punta de la mano (42,5, 0,2, 67), dentro de la manopla.
    - Piernas: cadera (9,5, 0,4, 76), rodilla (11,5, −1,3, 40), tobillo (12, 0,3, 8), punta del pie (12,5, −13, 2,3).
    - **Bufanda (D89):** `scarf_01` es la palanca desde el centro del cuello (0, 0, 144) hasta el nudo, delante (0, −6, 140); `scarf_02–05` siguen la línea central de la cola que cuelga hasta 87 cm.
    - Comprobado de frente y de perfil: los huesos van por dentro de mangas, piernas, cuello y bufanda.
    - **Ojo:** las mallas antiguas (`SK_Hero`, ocultas) ya no casan con el rig.
  - **Pesos y `SK_Ito`** (pedido por el usuario; guardado):
    - Colección nueva `Ito_Export`. Copias de las piezas de `Ito` con los modificadores aplicados (espejo, *Smooth by Angle*, *Solidify*); **las piezas fuente no se tocan** y la colección `Ito` queda oculta. Si se cambia una pieza, se repite la unión (como con `SK_Hero`).
    - Chaleco y piernas: pesos automáticos, quitando `head` y `scarf_*` y renormalizando (un vértice del cuello sin peso, a `neck_01`).
    - Cabeza y gafas al 100 % en `head`; cada manopla al 100 % en su `hand`.
    - Bufanda: rampa por la cadena; por encima del nudo, `scarf_01`.
    - Unido en **`SK_Ito`** (1.015 vértices, 1.936 triángulos), hijo de `HeroRig` con modificador Armature y todos los pesos normalizados. Sin materiales todavía.
    - **Comprobado con poses:** brazo arriba, brazo adelante con el codo doblado, zancada, giro de torso y cabeza, y `scarf_01` girado 150° (la bufanda da la vuelta al cuello hasta el costado de la espalda). Deforma bien. El rig queda en reposo.
  - **Materiales por zona** (pedido por el usuario; colores sacados del concept, provisionales): nueve materiales `M_Ito_*` asignados **en las piezas fuente**, para que se conserven al rehacer:
    - `Star` (naranja, la cabeza), `Mitts` (naranja algo más oscuro), `Scarf` (rosa).
    - `Vest` (gris verdoso) y `Sleeves` (lavanda): en `Body`, son mangas las caras a más de 15 cm del centro y a menos de 9,5 cm de la línea del brazo.
    - `Pants` (azul) y `Shoes` (azul oscuro): en `Legs`, son zapato las caras por debajo de 11 cm.
    - `Dark` (aros de las gafas, cejas y puente) y `Lens` (blanco, el cristal: caras de frente a menos de 3,2 cm del centro de cada ojo). **Sin pupilas:** el concept las tiene.
    - En Unreal, la cabeza y las manoplas irán iluminadas y la ropa con *boiling* (D83).
  - **`ArtSource/Tools/build_ito.py`**: rehace `SK_Ito` desde las piezas (copias con modificadores aplicados, pesos, unión). Las piezas se ocultan con el ojo, no ocultando la colección. `SK_Ito` rehecho: 1.015 vértices, 1.936 triángulos, 9 materiales y pesos normalizados.
    - **Notas para agentes:** con la colección oculta, el depsgraph no evalúa las piezas en la misma ejecución, y salen vacías: el script la muestra y pide volver a ejecutarlo. `meshes.new_from_object(..., preserve_all_data_layers=True)` sin pasar `depsgraph` devuelve una malla vacía.
  - **Visto:** desde arriba se lee la estrella naranja con las mangas lavanda. En el cuello del chaleco, junto a los hombros, quedan dos triángulos con el color de las mangas (se reasignan a mano si molestan).
  - El usuario retoca las zonas **sobre `SK_Ito`** (más caras de cristal en las gafas y los triángulos del cuello del chaleco). El agente las copia a las piezas fuente comparando la posición de cada cara (17 caras en `Eyes`, 2 en `Body`; en `Body` el usuario solo había cambiado un lado y el espejo lo pasa a los dos) y rehace `SK_Ito` con `build_ito.py`: cristal 32 caras, chaleco 112.
  - **Exportado** `ArtSource/Export/Ito/SK_Ito.fbx` (`HeroRig` renombrada a `root` solo durante la exportación; «FBX Units Scale», sin leaf bones, en reposo).
  - **Unreal:** importado en `/Game/Paraguas/Meshes/Characters/Ito/` con **`SKEL_Human`**: `SK_Ito` (`root` + 24 huesos, los cinco de la bufanda incluidos; 1.476 vértices de render; 177 cm) y sus nueve materiales planos `M_Ito_*`. Sin sockets todavía. Miniatura comprobada: colores y proporciones como en Blender. **Aún no está en `BP_PlayerCharacter`.**
  — Siguiente paso: poner `SK_Ito` en `BP_PlayerCharacter` (en lugar de `SK_Hero`), `UmbrellaSocket` y `BriefcaseSocket`, revisar `A_HoldUmbrella`, `A_HoldBriefcase`, `A_ShiftAim`, el IK del brazo y el patinaje de pies (`StrideScale`), `UpdateScarf` con el giro alrededor del cuello (D89), y los materiales de D83 (estrella y manoplas iluminadas, ropa con *boiling*). En Unreal: `UpdateScarf` con el giro de `scarf_01` alrededor del cuello (D89), `UmbrellaSocket`, poses e IK.
- **2026-11-26** — H25, **Ito en el juego** (pedido por el usuario):
  - **Maletín (D89):** `build_ito.py` añade `SM_Briefcase` (emparentado al hueso `hand_l`, así que sigue a la mano nueva con la misma orientación relativa) al 100 % en `hand_l`, con material `M_Ito_Case`. `SK_Ito`: 1.087 vértices, 2.080 triángulos, 10 materiales. Reexportado.
  - **Unreal:** `SK_Ito` borrado y reimportado (no tenía referencias); **`UmbrellaSocket`** en `hand_r`, y = −5,3 (centro de la manopla). **`BP_PlayerCharacter.CharacterMesh0` = `SK_Ito`** (misma posición z −88 y giro −90; cápsula sin cambios). `SK_Hero` ya solo lo usan su physics asset y `L_LookTest`.
  - **`ABP_Human`, bufanda (D89):**
    - Función nueva **`ScarfDelta(A, B)`**: giro mínimo de A a B (eje = A × B, ángulo = acos(A·B)). Evita los saltos de `MakeRotFromX` con direcciones casi verticales.
    - **`UpdateScarf` reescrita:** el empuje `w` = viento × `Strength` × `ScarfWind` − velocidad × `ScarfDrag`. Si su parte horizontal supera `ScarfKnotMin` (0,3), el nudo apunta hacia ella; si no, al frente del personaje. `ScarfKnotRot` lo persigue con `RInterpTo` (`ScarfKnotLag` 5) y `ScarfRot1` es el giro en yaw desde el frente: rota `scarf_01` alrededor del cuello. La cola (`ScarfD1–4`) persigue `w` + la dirección de reposo de la cola girada con el nudo × `ScarfGravity`, con el ondeo lateral de antes, y `ScarfRot2–5` = `ScarfDelta` entre tramos. Sin los límites antiguos en espacio de malla. `ScarfD5` ya no se usa.
    - Variables nuevas `ScarfKnotRot`, `ScarfKnotLag` y `ScarfKnotMin`.
    - **Nota para agentes:** en el DSL, `Math|Vector|vector*vector` no existe al escribir (aunque `read_graph_dsl` lo muestre); se usan `*` y `+` genéricos. Las funciones propias se llaman con `CallFunction|Nombre :A … :B …`.
  - **Zancada:** `StrideScale` del prota 1,14 → **0,95** (proporcional a la altura de cadera: 76 cm frente a 80 del peatón; antes 91,5).
  - **PIE:** arranca sin errores de Ito ni de la bufanda (pantalla de título). **No visto jugando:** la partida no se puede empezar desde el agente. Aparecen avisos de división por cero en `BP_CityGenerator` al arrancar, que no vienen de este cambio.
  — Siguiente paso: playtest del usuario: bufanda girando con el viento, poses de paraguas, maletín y Shift Wind con el cuerpo nuevo, IK del brazo y patinaje de pies. Después, materiales de D83 en `SK_Ito`.
- **2026-11-26** — Playtest del usuario: «el movimiento se ve muy bien»; la bufanda apenas se ve girar y muchas veces atraviesa el cuerpo. **Causa:** la cola colgaba hasta 20 cm por delante del pecho, así que al girar alrededor del cuello pasaba por dentro del torso y los hombros, más anchos; y el nudo, a 6 cm del cuello y bajo la estrella, apenas se veía. El usuario propone la bufanda horizontal y deja que la haga el agente (concreta D89).
  - **Blender:** pieza nueva **`Scarf`** en la colección `Ito`: vuelta al cuello (banda de 16 lados, radio 10, z 139–144,5) y **cola horizontal** hacia delante (tira de 7,5–8,6 cm de ancho, de y −8 a −64, cae 3,5 cm), *Solidify* 0,8 y `M_Ito_Scarf`. `Plane` (la colgante) queda oculta y fuera de la unión.
  - **Huesos:** `scarf_01` del centro del cuello (0, 0,5, 142) al nudo (0, −9,5, 142); `scarf_02–05` a lo largo de la cola hasta (0, −64, 138,5). *Roll* conservado.
  - **`build_ito.py`:** usa `Scarf`; la vuelta al cuello (a menos de 11,5 cm del eje) va al 100 % en `scarf_01`, y la cola en rampa por la cadena (proyección sobre los segmentos). `SK_Ito`: 1.155 vértices, 2.216 triángulos. Comprobado en Blender con `scarf_01` girado 120°: la cola sale por detrás, fuera del cuerpo, y se ve desde arriba.
  - **Unreal:** `SK_Ito` sustituido sin romper referencias (importado como `SK_Ito_New`, el personaje apunta a él, se borra el antiguo y se renombra) y `UmbrellaSocket` otra vez.
  - **`ABP_Human.UpdateScarf`:** dirección de reposo de la cola (0, 0,998, −0,064) en espacio de malla; objetivo = empuje + cola girada × `ScarfGravity` + caída `ScarfDroop` (0,35) hacia abajo, con tope: la cola nunca baja más de `ScarfDroop` (así no cae sobre el cuerpo). `ScarfKnotMin` 0,3 → 0,2 (gira con menos viento) y `ScarfKnotLag` 5 → 6.
  - **PIE:** arranca sin errores. **No visto jugando.**
  — Siguiente paso: playtest del usuario de la bufanda.
- **2026-11-26** — Playtest del usuario: la bufanda horizontal «funciona guay»; pide que ondee más y los materiales nuevos en Ito.
  - **Ondeo:** `ScarfFlutter` 0,25 → **0,6** y `ScarfLag` 6 → **8** (la cola sigue antes a cada tramo, ondas más vivas).
  - **Materiales de D83 en `SK_Ito`** (instancias en `/Game/Paraguas/Meshes/Characters/Ito/`, colores del concept):
    - **Ropa plana con *boiling*** (hijas de `M_LT_BoilFlat`, *unlit*): `MI_Ito_Vest`, `_Sleeves`, `_Scarf`, `_Pants`, `_Shoes`, `_Case`, `_Dark` (gafas y cejas) y `_Lens`. `Color` = color lineal del concept **× 0,085**, porque al ser *unlit* la exposición del juego los aclara mucho (con el color tal cual salían casi blancos); `Dark` = `Color` × (0,40, 0,38, 0,55), más oscuro y hacia violeta.
    - **Iluminadas con *boiling*** (hijas de `M_LT_ClothBoil`, `Contrast` 0,6): `MI_Ito_Star` y `MI_Ito_Mitts`, con el color del concept tal cual.
    - Asignadas a los slots de `SK_Ito` (los `M_Ito_*` planos quedan sin usar).
  - **Comprobado** con una copia de `SK_Ito` en `L_City` (ya borrada): chaleco verde, mangas lavanda, pantalón azul y bufanda rosa con la textura pintada; estrella naranja iluminada. **No visto jugando** ni con la bufanda en movimiento.
  - **Ajuste del usuario** (lo da por bueno «por ahora»): toca los colores de las `MI_Ito_*` en el editor; quedan, en `Color`, chaleco casi negro verdoso, pantalón y zapatos casi negros, mangas oliva, bufanda rosa oscuro, maletín azul muy oscuro, cristales anaranjados, estrella (0,84, 0,26, 0,01) y manoplas sin cambios. Los valores de la bufanda en `ABP_Human` siguen igual (`ScarfFlutter` 0,6, `ScarfLag` 8, `ScarfDroop` 0,35, `ScarfKnotMin` 0,2, `ScarfKnotLag` 6).
  — Siguiente paso: los Workers (modelo del usuario en `Worker.blend`).
- **2026-11-26** — **Commit** `83a37e0` en la rama nueva `h25-ito-tapa` (creada desde `main` sin cambiar archivos, con Unreal abierto): tapa pintada, Ito, referencias de los Workers y GDD. `*.webp` pasa a LFS. Sin subir ni unir a `main`. — Siguiente paso: el usuario sigue con los Workers; subir y unir la rama cuando lo decida.
- **2026-11-26** — H25, **primer Worker** (cuerpo ancho y cabeza de sombrero, modelado por el usuario en `Worker.blend`):
  - **Altura:** el usuario pide 145 cm con sombrero. La primera medida de la referencia contaba un trazo suelto por encima del sombrero; se corrige escalando a la vez modelo y referencias (0,1314 cm/px). Pies a 0, sombrero a 145 cm.
  - **Rig:** el `root` de `Worker.blend` (copia de `SKEL_Human`, 19 huesos) se ajusta en Edit Mode a las proporciones del Worker, conservando la orientación de los ejes de cada hueso (giro mínimo desde la dirección original): cadera 50, pelvis 55, cuello 106, cabeza 116–145, hombro (29, −4, 106), muñeca (39,5, −4,5, 61), tobillo (14, −3, 8).
  - **Montaje:** `ArtSource/Tools/build_worker.py` copia las piezas con modificadores a la colección `Worker_Export`: `SKW_Body_Wide` (chaqueta, piernas y manos, pesos automáticos sin cabeza ni cuello y manos rígidas), `SKW_Tie` (rampa `spine_01`→`spine_02`) y `SKW_Head_HatMask` (rígida a `head`). Materiales `M_Worker_Suit` (traje y sombrero), `M_Worker_Skin`, `M_Worker_Tie` y `M_Worker_Shoes`.
  - **Unreal:** importados con `SKEL_Human` en `/Game/Paraguas/Meshes/Characters/Worker/`: `SK_Worker_Body_Wide`, `SK_Worker_Tie` y `SK_Worker_Head_HatMask`, más los cuatro materiales planos.
  - **Comprobación:** `A_Walk` simulado en Blender como lo aplica Unreal (rotaciones absolutas de la animación). Deforma bien, pero el braceo del humano en un cuerpo tan bajo sube las manos casi a la altura de la cara.
  - **`BP_Pedestrian` con el Worker** (pedido por el usuario): `CharacterMesh0` = `SK_Worker_Body_Wide`; componentes nuevos `TieMesh` (`SK_Worker_Tie`) y `HeadSK` (`SK_Worker_Head_HatMask`), hijos de la malla y con *leader pose* desde el script de construcción. El sombrero de prueba (`HatMesh`) queda oculto. La esfera de portador (`HeadMesh`, D29) pasa a z = 48, sobre la cabeza del Worker; es provisional.
  - **Sorteo de aspecto** (D88): nueva función `RandomizeLook`, llamada al final del script de construcción y en `BP_CityGenerator.RecyclePedestrian`. Crea instancias dinámicas de traje, piel y corbata, les pone `Color` y `Dark` (`Color` × 0,55) sacados de `SuitColors`, `SkinColors` y `TieColors` (tres colores cada uno, variables de la categoría *Arte*), comparte el traje y la piel con la cabeza y enseña la corbata con probabilidad `TieChance` (0,6). **Los colores son provisionales, puestos por el agente:** traje marrón, gris marengo o azul marino; piel clara, morena o gris; corbata blanca, granate o mostaza. Los elige el usuario.
  - Materiales `MI_Worker_Suit`, `MI_Worker_Tie` y `MI_Worker_Shoes` (hijos de `M_LT_BoilFlat`) y `MI_Worker_Skin` (hijo de `M_LT_ClothBoil`), asignados a las mallas.
  - **Comprobado en PIE:** 120 peatones con las tres piezas y la *leader pose*; en 40 peatones, los tres trajes salen 11, 13 y 16 veces y 25 llevan corbata. **No visto en pantalla.**
  - **Incidente (avisado por el usuario: «ningún personaje está animado»):** las tres FBX habían salido **sin esqueleto**, porque el rig está en la colección `Human`, oculta en la vista, y no se podía seleccionar al exportar. Al importarlas con `SKEL_Human`, Unreal reescribió el esqueleto compartido con un único hueso, y se guardó junto con las animaciones. Los avisos «Accessed None» al compilar eran esto. **Arreglo:** con Unreal cerrado, se restauran desde git `SKEL_Human`, `A_Walk`, `A_Run`, `A_HoldUmbrella`, `A_HoldBriefcase` y `A_ShiftAim`; se borran las `SK_Worker_*` rotas, se reexportan las FBX con esqueleto (comprobado reimportándolas en Blender), se reimportan (25 huesos en `SKEL_Human` antes y después; sin errores de AssetCheck) y se vuelven a poner en `BP_Pedestrian`. En PIE los `ABP_Human` de peatones e Ito funcionan (un peatón anda a `PlayRate` 1,3).
  - **Nota para agentes:** `build_worker.py` ya exporta él mismo: enseña la colección del rig y falla si no puede seleccionarlo. Antes de importar cualquier malla contra `SKEL_Human`, comprueba que la FBX trae el esqueleto, y después mira que `SKEL_Human` sigue con sus 25 huesos. No uses `save_assets` con la lista vacía, porque guarda todo lo que esté sucio.
  - **Nota para agentes:** en Blender, una acción se aplica relativa al reposo de cada rig; en Unreal, la rotación de la animación es absoluta. Para previsualizar en Blender hay que convertirla (`Rw⁻¹·Rh·delta`), o los brazos salen mal.
- **2026-11-26** — Playtest del usuario: los personajes ya andan. Con viento de cara o de espaldas el andar está bien, pero **de lado se ve raro**, tanto en el prota como en los peatones. El usuario pide **probar su primer andar (`A_Walk_Old`) para ese ángulo**:
  - **Exportado** desde `Human.blend` (rig original, con la malla) como `ArtSource/Export/Human/A_WalkSide.fbx`, fotogramas 1–13. Zancada medida: unos 13,9 cm por fotograma, es decir **≈ 333 cm/s**. `Human.blend` no se guarda.
  - **Importado** como `/Game/Paraguas/Meshes/Characters/Human/A_WalkSide` (0,5 s). La malla sobrante se borra. `SKEL_Human` sigue con 25 huesos y git no lo ve cambiado.
  - **`ABP_Human`:** variables nuevas `SideAlpha`, `WalkW`, `SideW` y `WalkSideRefSpeed` (333, categoría *Ajuste*). `UpdateLoco` calcula `SideAlpha` a partir del mismo ángulo viento–mirada que `RunAlpha`: vale 1 entre 60° y 120°, 0 por debajo de 30° y por encima de 150°, con suavizado de velocidad 3. Además, `WalkW` = (1 − `RunAlpha`) × (1 − `SideAlpha`) y `SideW` = (1 − `RunAlpha`) × `SideAlpha`. La velocidad de referencia de `PlayRate` mezcla `WalkRefSpeed` y `WalkSideRefSpeed` según `SideAlpha`. En el AnimGraph, un segundo Blend Multi mezcla `A_Walk` (peso `WalkW`) y `A_WalkSide` (peso `SideW`, mismo `PlayRate`) y entra por donde antes entraba `A_Walk`.
  - **Incidencia arreglada:** al reescribir `UpdateLoco` por DSL, los dos `BreakLinearColor` del viento quedaron con la salida R conectada donde iba G, lo que estropeaba el ángulo y la fuerza de la bufanda. Se reconectó G a mano y la relectura vuelve a decir `Atan2(_g, _r)`. **Nota para agentes:** después de reescribir una función por DSL, compara la relectura con el original; `(bind _g (BreakLinearColor ...))` no elige el pin G.
  - **Comprobado en PIE:** de 41 peatones en marcha, 14 usan el andar de lado, 15 el normal y 12 corren, sin errores. **No visto en pantalla.** Si el usuario lo aprueba, se apunta como decisión en §8.
  - El usuario lo prueba: va algo rápido y los pies patinan un poco. `WalkSideRefSpeed` pasa de 333 a **400**, así que el andar de lado se reproduce un 17 % más lento a la misma velocidad.
  - El usuario da la velocidad por buena. Avisa de que **varias caras de los peatones se ven transparentes**. Causa: normales invertidas en las piezas fuente, 30 caras en `Head` y 10 en `Body` una vez aplicado el espejo. Se invierten en la fuente (15 caras de `Head` y 5 de `Body` antes del espejo), comprobando contra un recálculo de la malla cerrada. `build_worker.py` avisa ahora de las normales invertidas. Remontado y reexportado (las FBX llevan el esqueleto), importado como `_New`, puesto en `BP_Pedestrian`, borradas las mallas antiguas y renombradas las nuevas. `SKEL_Human` sigue con 25 huesos. En PIE, la cabeza y los MID funcionan.
  — Siguiente paso: el usuario revisa los peatones.
- **2026-11-26** — H15 paso 5 / H25: **paraguas final** (concept y cara del usuario en `ArtSource/Reference/Umbrella/`; el usuario lo modela en `Worker.blend`, partiendo del `SK_Umbrella` de siempre):
  - **Modelo:** estrella de **8 puntas** (el concept tiene 9; el usuario hace 8), puntas a r = 91 cm y valles a 66 cm, 95 vértices. El agente le pone **dos materiales**, `M_Umbrella_Canopy` (tela amarilla) y `M_Umbrella_Handle` (mango negro, las caras del mango a menos de 2 cm del eje). El modificador *Smooth by Angle* pasa a aristas *sharp* (30°) para poder exportar las shape keys.
  - **UV:** proyección plana desde arriba con la escala del recorte del concept, así que las puntas quedan donde están en el dibujo. La cara mira a +Y local (Blender). El mango va a un rincón transparente de la textura.
  - **`Closed` rehecha:** la tela se pliega a lo largo del mango según la distancia de cada vértice al vértice superior (× 0,756, para que las puntas acaben a 6 cm de la empuñadura), con radio 2,5 + 0,05 · r. Comprobado en render.
  - **Textura `T_Umbrella_Face`:** primero se sacó de la cara sin transparencia, distinguiendo el blanco pintado (255, 253, 254) del fondo (255, 255, 255). Después el usuario pasa `Umbrella_Face.png`, ya con transparencia y sin bigote, y es la que se usa (`ArtSource/Paintings/Tools/maketex_umbrella.py`: recorta el cuadrado de la estrella del concept, escalado a 2480 × 3508). Importada en `/Game/Paraguas/LookTest/Textures/`.
  - **`M_Umbrella`:** el color base es Lerp(`Color`, cara, alfa de la cara × `FaceAmt` × saturate(`TwoSidedSign`)): la cara solo se ve por encima, y el aleteo del viento (WPO) sigue igual. `MI_Umbrella_Canopy` (amarillo, `FaceAmt` 1) y `MI_Umbrella_Handle` (negro, `FaceAmt` 0).
  - **FBX** en `ArtSource/Export/Umbrella/SK_Umbrella.fbx`, con `Armature`, la malla y la shape key `Closed` (comprobado reimportándolo en Blender). **La herramienta del MCP no importa morph targets** (como el 2026-11-21): la reimportación de `SK_Umbrella` la hace el usuario a mano (*Reimport With New File*; no hay que tocar ninguna opción, porque conserva la de *morph targets* de la importación original). Comprobado: morph `Closed`, 95 vértices, hueso `umbrella`, huecos `M_Umbrella_Canopy` y `M_Umbrella_Handle` con `MI_Umbrella_Canopy` y `MI_Umbrella_Handle`. En PIE, `UmbrellaSK` usa la malla nueva (en la pantalla de título está oculto). **No visto en pantalla.**
- **2026-11-26** — Playtest del paraguas: **sale muy por delante de la mano**, **la cara está al revés** y el usuario pide **el material plano con boil**:
  - **Desplazamiento:** el objeto `Armature` del paraguas en `Worker.blend` está en (−21,3; −33,0; 130,3), y el FBX se llevó ese desplazamiento (en Unreal los límites de la malla salían con centro en (−21; 33; 171)). Se reexporta poniendo el rig en el origen solo durante la exportación (comprobado reimportándolo en Blender: rig en 0, malla de z −6,6 a 88,1, con `Closed`). **Nota para agentes:** antes de exportar, pon el rig del paraguas en el origen.
  - **Cara:** `maketex_umbrella.py` gira la textura 180°. La estrella de 8 puntas es simétrica, así que las puntas siguen cuadrando.
  - **`M_UmbrellaBoil`** (nuevo, en `Materials/`): copia de `M_LT_BoilFlat` (sin luz, con boil), con doble cara, la cara encima (Lerp del color con boil y la textura × `FaceBright` 0,085, con alfa × `FaceAmt` × saturate(`TwoSidedSign`)) y el **aleteo de `M_Umbrella`** pasado a un Custom (sin(t·7 + d·0,12) · saturate(d/60) · `WindStrength01` · `FlutterAmp` · `WindDir`, con d = distancia en XY al origen del componente) sumado al temblor del boil. `MI_Umbrella_Canopy` (amarillo × 0,085 por ser sin luz) y `MI_Umbrella_Handle` (negro, `FaceAmt` 0) pasan a colgar de él. `M_Umbrella` se queda sin usar.
  - El usuario reimporta `SK_Umbrella`. Comprobado: los límites tienen el centro en (0; 0; 40,8), conserva el morph `Closed` y los dos MI. Falta el playtest.
- **2026-11-26** — El usuario da el paraguas por bueno («todo bien») y pide **probar un material con sombra** para ver más volumen. Nuevo **`M_UmbrellaLitBoil`**: copia de `M_LT_ClothBoil` (con luz y boil, como la piel y las manoplas de Ito), con doble cara, la cara encima en el color base (`FaceBright` 1, sin el ×0,085 de los materiales sin luz) y el mismo aleteo que `M_UmbrellaBoil`. Nuevo `MI_Umbrella_CanopyLit` (amarillo (0,85; 0,5; 0,02), Dark (0,47; 0,2; 0,01), Contrast 0,6), **puesto en la tela de `SK_Umbrella` para la prueba**. El mango sigue con el plano. Para volver al plano, basta con poner `MI_Umbrella_Canopy` en el hueco `M_Umbrella_Canopy`.
- **2026-11-26** — Lluvia, otra vuelta (pedido por el usuario): la lluvia casi horizontal (D66) ya no le convence con el arte nuevo. El agente explica el límite geométrico: con la cámara a −60° y FOV 90, para que el punto de fuga de la lluvia quede siempre fuera de pantalla hacen falta unos 62–69° de inclinación con viento hacia arriba de la pantalla, unos 45° de lado y casi nada con viento hacia la cámara. El usuario **cambia la cámara** (`CameraBoom`: pitch −50°, 1000 uu) y pide **guardar la lluvia actual** y empezar con **una lluvia vertical simple que cae desde el cielo, fuera de cámara**, para ir añadiendo cosas:
  - **Guardada:** `NS_Rain` y `RainTick` quedan intactos (modo C y vertical antiguo, con sus interruptores).
  - **Nuevo:** `VFX/NS_RainSky` (copia de `NS_Rain`, con gotas y salpicaduras), componente `RainSkyFX` en `BP_PlayerCharacter` (sin autoactivar, rotación absoluta) y función `RainSkyTick`. Velocidad (0, 0, −`RainFallSpeed`), sin viento. Caja de `RainSkyLength` × `RainSkyWidth` × 2 m a la altura `RainSkyHeight`, por encima de la cámara (≈ 856 uu), así que las gotas nacen fuera de cuadro. La caja va adelantada `RainSkyAhead` en +X, hacia donde mira la cámara. Vida = altura / caída, para que lleguen al suelo; salpicaduras en z ≈ 3. Ritmos de las rampas de siempre.
  - **Interruptor** `bRainSky` en `DA_GameTuning` (*Lluvia*): activado usa `RainSkyTick`; desactivado, `RainTick` como antes. Valores: `RainSkyHeight` 1800, `RainSkyLength` 3400, `RainSkyWidth` 5600, `RainSkyAhead` 600.
  - **Comprobado en PIE:** variables de usuario correctas (velocidad (0, 0, −2000), vida 0,9 s, 4500 gotas/s, caja 3400 × 5600 × 200), sin errores. La primera vez Niagara dio «Error initializing data interfaces» porque la copia aún no estaba compilada; después de compilarse, ya no. **No visto en pantalla** (la captura sale del mundo del editor).
- **2026-11-26** — **Commit** `2e4b9c2` en `h25-ito-tapa` y push (40 objetos LFS, 20 MB). Incluye `L_City.umap`, que salió modificado. — Siguiente paso: el usuario prueba la lluvia vertical y seguimos añadiéndole cosas.
- **2026-11-26** — Lluvia vertical, paso 2 (pedido por el usuario: que se incline con el viento, según la dirección y no la fuerza). El usuario sube la densidad por su cuenta (`RampRainSpawnRate`). Con la cámara nueva (−50°), la lluvia vertical ya no tiene el punto de fuga en pantalla. Con viento hacia la cámara o de lado, ninguna inclinación lo mete; con viento hacia arriba de la pantalla, lo mete cualquier inclinación de 11° a 69°.
  - **`RainSkyTick`:** inclinación = Lerp(`RainSkyTiltMax` 30°, `RainSkyTiltUp` 8°, componente del viento hacia arriba de la pantalla, +X, limitada a 0–1) + `RainSkySway` 2° · sin(2π · `RainSkySwaySpeed` 0,6 · t). Velocidad = dirección del viento × `RainFallSpeed` · tan(inclinación) en horizontal + `RainFallSpeed` hacia abajo. La caja se desplaza contra el viento `RainSkyUpwind` (0,7) × lo que recorre una gota en horizontal; las salpicaduras se desplazan a la inversa. Ajustes nuevos en *Lluvia*.
  - **`NS_RainSky`:** `AddVelocity` pasa a modo *In Cone*: eje `User.RainVelocity`, velocidad `User.RainSpeed`, ángulo `User.RainJitter` (`RainSkyJitter` 4°). Así cada gota nace con su propia desviación. El *Set Parameters* que copiaba la velocidad en cada fotograma queda **desactivado**, y cada gota conserva la velocidad con la que nace. Sin errores en la pila.
  - **Comprobado en PIE:** con viento (−0,73; −0,68), es decir, hacia abajo de la pantalla, la velocidad es (−871; −809; −2000), unos 31°. Sin errores. **No visto en pantalla:** las capturas del editor no muestran las partículas. Para probarlo se puso y quitó un `NiagaraActor` temporal en `L_City` (sin guardar el nivel).
- **2026-11-26** — Lluvia vertical, paso 3. El usuario ve mejor la inclinación, pero le preocupa que la lluvia **se vea estilizada y no pegue con el arte**, y que **siga escasa** aunque ha subido mucho `RampRainSpawnRate` (7000 → 10 000 → 15 000). Causas: las gotas pasaban más de media vida por encima de la cámara (invisibles), la caja era mayor que el encuadre y las gotas eran finísimas (1–2 uu, valor del usuario). Pide además **colores pastel al azar: rosa, amarillo y cian**.
  - **Densidad:** `RainSkyHeight` 1800 → **950** (la cámara está a unos 856 uu, así que siguen naciendo fuera de cuadro), caja **2400 × 4400** (antes 3400 × 5600) y `RainSkyAhead` 575, ajustadas al encuadre con pitch −50° y FOV 90. Gotas en *Sprite Size* 3 × 35 – 5 × 65 (antes 1 × 28,5 – 2 × 52,8). Con el mismo ritmo de aparición, hay unas 1,8 veces más gotas por superficie y la mitad de partículas vivas.
  - **Colores:** nuevo `M_RainSky` (copia de `M_Rain`; la lluvia guardada sigue con `M_Rain`/`MI_Rain`). Un Custom elige `ColorA` (rosa 1; 0,48; 0,64), `ColorB` (amarillo 1; 0,89; 0,32) o `ColorC` (cian 0,38; 0,89; 1) según `ParticleRandom`, que *Initialize Particle* ya escribía, y lo multiplica por `Tint`. `MI_RainSky` (`Brightness` 2,5) puesto en el renderer de `Streaks` de `NS_RainSky`.
  - **Comprobado en PIE:** caja 2400 × 4400 × 200, vida 0,475 s y 7000 gotas/s, sin errores. **No visto en pantalla.**
  - **Estilo pintado** (pedido por el usuario; además pide que **la caída también vaya a 12 fps**). En `M_RainSky`:
    - Custom `RainStroke`: sustituye a la máscara esférica en la opacidad. Pincelada afinada en las puntas, con anchura variable y las fibras de `T_Paint_Stroke_Mask` a lo largo. La forma y las fibras saltan a `FPS` 12 (*boiling*), con semilla por gota (`ParticleRandom`).
    - Parámetros `Fiber` 0,7, `Contrast` 2, `Swap` 0 (gira las fibras si salen atravesadas) y `Blob` 0 (1 = mancha redonda para salpicaduras).
    - Custom `RainStepMotion` en WPO: −dirección × velocidad × frac(t · `FPS`) / `FPS`. Cada gota se queda quieta y salta 12 veces por segundo, todas a la vez, como en *stop motion*. `StepMotion` (1/0) lo activa o lo quita.
    - Nuevo `MI_RainSplashSky` (hijo de `M_RainSky`, `Blob` 1, `StepMotion` 0, `Fiber` 0,6, `Brightness` 2,5, `FadeSharpness` 2,5) en el renderer de `Splashes`. Las salpicaduras salen como manchas de pincel con los tres colores.
    - PIE sin errores. **No visto en pantalla.**
- **2026-11-27** — El usuario no quiere las gotas «redondas» del primer trazo: las quiere **rectas y más largas**, como pinceladas. `RainStroke` pasa a una barra de ancho constante con los bordes irregulares por las fibras de `T_Paint_Stroke_Mask`, un arranque corto y una punta que se deshace como pincel seco. *Boiling* a 12 fps como antes. `Fiber` 0,7 → 0,45 y `Contrast` 2 → 1,5, para que las fibras no rompan el trazo en trozos. *Sprite Size* 3 × 70 – 5 × 130 (antes 35–65 de largo). Sin errores al compilar. **No visto en pantalla.**
- **2026-11-27** — **Cuelgue de Unreal** mientras el usuario editaba `NS_RainSky` en el editor de Niagara: `Assertion failed: System->GetCompileForEdit()` (`NiagaraSystemViewModel.cpp`, línea 1176), tras cuatro recompilaciones seguidas; el agente no estaba tocando nada en ese momento. Causa probable: el sistema lo había modificado el agente por herramientas del MCP fuera del editor de Niagara. **Arreglo:** commit de seguridad `63d6923` (subido); copia `NS_RainSky_Clean` que el usuario abre, compila y guarda en el editor de Niagara; `RainSkyFX` pasa a usarla; se borra la vieja y la copia recupera el nombre `NS_RainSky`. Comprobado en PIE: asset correcto, variables bien y sin errores.
  - **Nota para agentes:** no modifiques un sistema de Niagara por herramientas mientras el usuario lo tiene abierto en su editor. Si un sistema editado por herramientas da problemas en el editor, haz una copia, ábrela y guárdala una vez en el editor de Niagara. `GetSystemCompileState` sobre una copia recién hecha puede quedarse esperando hasta que alguien la abra.
- **2026-11-27** — **Workers: resto de piezas** (modeladas por el usuario en `Worker.blend`, copiando las piezas ya pesadas dentro de `Worker_Export`): `SKW_Body_Flared` (cuerpo estrecho), `SKW_Head_HatDog` (sombrero con orejas de perro), `SKW_Head_BigEyes` (con gafas) y `SKW_Head_Bunny` (conejo). Las caras con textura, pendientes.
  - **Rematado por el agente:** las orejas (`HatDog_ears`, `HatBunny_ears.001`) con el espejo aplicado, material `M_Worker_Skin` y unidas a su cabeza. Las tres cabezas, rígidas a `head` (a `BigEyes` le faltaba el peso en 326 de 399 vértices). En el cuerpo estrecho se aplica el espejo, y el lado derecho queda pesado a los huesos `_r`. Sin normales invertidas.
  - **`build_worker.py`:** ya solo rehace las piezas de `BUILD` y respeta las demás `SKW_*` de la colección (antes la vaciaba entera y habría borrado las piezas del usuario). `export()` exporta todas las `SKW_*` y enseña el rig y la colección mientras exporta. Si se ejecuta como librería (`__name__` distinto de `'__main__'`), no hace nada solo.
  - **Unreal:** importadas `SK_Worker_Body_Flared`, `SK_Worker_Head_HatDog`, `SK_Worker_Head_BigEyes` y `SK_Worker_Head_Bunny` (`SKEL_Human` con 25 huesos después de cada importación), con los MI de los Workers.
  - **`BP_Pedestrian`:** `BodyMeshes` (2) y `HeadMeshes` (4) en *Arte*. `RandomizeLook` sortea cuerpo y cabeza, y guarda los tres colores en `LookSuit`, `LookSkin` y `LookTie` antes de usarlos. **Error arreglado:** el nodo de azar es puro y se recalculaba en cada uso, así que `Dark` salía de otro color distinto que `Color`; ahora cuadran en 20 de 20. `Dark` = Lerp(negro, color, 0,55).
  - **Comprobado en PIE:** en 40 peatones, 17 de cuerpo ancho y 23 de estrecho; cabezas 10 / 11 / 5 / 14. Sin errores. **No visto en pantalla.** Ojo: la corbata se modeló sobre el cuerpo ancho; en el estrecho puede quedar algo separada del pecho.
- **2026-11-27** — **Plazas de césped** (D90; el usuario pide dejar **una franja de acera** de baldosas alrededor):
  - **Sorteo de plazas compartido:** la fórmula de `Hash01` (seno de números grandes) no da lo mismo en la GPU que en la CPU, así que el suelo no podía saber qué manzanas son plaza. Nueva función `BP_CityGenerator.PlazaRoll(X, Y)` con enteros: ((X·92821) XOR (Y·68917) XOR trunc(Seed·7)) mod 1000 / 1000, con X el índice de manzana en X del mundo. Sustituye a `Hash01(…, 30)` en `BuildCityContent` y en `BuildFurniture` (en `BuildCityContent` también sortea edificio grande y dos mitades, igual de uniforme). Con `Seed` 19566 y 38 × 38 manzanas salen 79 plazas (5,5 %, `PlazaChance` 0,05) salteadas.
  - **`MPC_LT_Ground`:** escalares nuevos `CitySeed7`, `CityHalf`, `PlazaChance` y `CityBlocks`. Los pone `SetGroundMPC`, llamada al principio de `BuildCity`.
  - **`M_LT_Ground`:** calcula la manzana con floor((WP.xy + `CityHalf`) / `Pitch`) y el mismo sorteo entero. Si es plaza, la zona interior (`inner`, por baldosas) pasa a césped entero (`grass` = máx(grass, inner)); la franja de acera (`side`) conserva las baldosas.
  - **Árboles:** en cada una de las 3×3 posiciones de la plaza hay árbol si frac(R·7,31) < `PlazaTreeChance` (0,45, *Mobiliario*), con R el `Hash01` que ya desplazaba el árbol; unos 4 de media. Nueva función `PlazaTreeOn`.
  - **Comprobado:** el material compila sin errores. En la captura cenital de la manzana (12, 10), la plaza sale de césped con la franja de baldosas, sin edificios y con unos pocos árboles: el generador y el suelo coinciden. Falta verlo jugando.
- **2026-11-27** — **Hierba 3D, primera versión** (D90; las matas definitivas las está modelando el usuario: 3–4 matas de 6–12 hojas de 3 tramos, en `ArtSource/Grass.blend`, `SM_GrassClump_A…`, origen en la base y en cm):
  - **Mata provisional** `SM_GrassClump_Temp` (`/Game/Paraguas/Meshes/City/Grass/`): 9 hojas, 63 vértices y 45 triángulos, generada por `ArtSource/Tools/make_grass_placeholder.py` como OBJ. **Ojo:** el importador de OBJ de Unreal convierte (x, y, z) en (x, −y, z), así que el script escribe Z arriba directamente.
  - **`M_GrassField`** (`Materials/`, con luz, doble cara, normal hacia arriba en espacio de mundo, para ISM): todo se calcula en la GPU por mata.
    - Custom `GrassWPO`: toma el pivote de la instancia (Transform Position Local → World de (0, 0, 0)) y le añade un desplazamiento estable por celda (`Spacing`). Repite **el mismo cálculo que `M_LT_Ground`** (zonas, Voronoi de baldosas, sueltas, huecos y plazas con el sorteo entero de D90) y suma: calzada a parches (`RoadAmt`), juntas de baldosa (`GroutAmt`), huecos de losa (`HoleAmt`) y plaza (`PlazaAmt`). Aparece con probabilidad `Density`; si no, la mata se encoge a cero. Giro y tamaño al azar por celda.
    - Viento: `MPC_Wind` (`WindDir` × `WindStrength01` × `BendAmt`, con racha y vaivén `Sway`) a saltos de `FPS` 12, curvando según la altura (h²).
    - Custom `GrassColor`: de `GrassA` × `Dark` en la raíz a `GrassB` × `Tip` en la punta (`MPC_LT_Ground`), con variación por mata.
    - Los parámetros de zona (`Pitch`, `StreetW`, `SideW`, `TileSize`, `LooseChance`, `LooseDist`, `MissingChance`) se copian de `MI_LT_Ground`. **Si cambian en el suelo, hay que cambiarlos también aquí.** `GrassAmt` del suelo está en negativo (el usuario quitó los parches pintados); la hierba 3D no depende de él.
  - **`BP_GrassField`** (en `L_City`): HISM `Grass` (sin sombras, `BoundsScale` 2, *Movable*). El script de construcción crea la rejilla, de `BackX` 900 detrás a `AheadX` 2100 delante y ±`HalfY` 2300, con `Spacing` 35 (unas 11 000 matas), y le pasa `Spacing` al material. En cada *Tick*, el actor se coloca en la posición del jugador redondeada a `Spacing`, así que las matas no resbalan.
  - **Comprobado:** en el editor (con el actor movido a la plaza 12, 10), la plaza sale llena de matas, hay matas sueltas en las juntas y en los huecos y el resto queda limpio. En PIE, el actor sigue al jugador (−9625, −9625) sin errores. **Sin medir el rendimiento**; tampoco se ha visto el viento doblándolas.
- **2026-11-27** — **El usuario mide la hierba 3D: va fatal de rendimiento.** Causa: el cálculo entero de zonas y baldosas (fbm de 5 octavas ×3, Voronoi 3×3, ruidos, plazas) se hacía en el WPO **por vértice**: unas 11 000 matas × 63 vértices, unas 700 000 veces por fotograma y por pasada. **Arreglo: máscara horneada en textura.**
  - **`M_GrassMaskBake`** (sin luz): el mismo cálculo, por píxel, de un cuadrado de `GrassMaskSize` (60 m) centrado en (`GrassMaskX`, `GrassMaskY`). Son escalares nuevos de `MPC_LT_Ground`. La cantidad de cada zona (`RoadAmt`, `GroutAmt`, `HoleAmt`, `PlazaAmt`) y los parámetros de zona están **ahora en este material**.
  - **`M_GrassField`:** el WPO solo lee la textura `Mask` (`Texture2DSampleLevel`) en la posición de la mata, más el viento. Fuera del cuadrado, nada. Sin textura (en el editor, por defecto la negra del motor), **no se ve hierba fuera del juego**.
  - **`BP_GrassField`:** en *BeginPlay* crea un render target R8 de `MaskRes` (1024, unos 6 cm por píxel) y un MID de la hierba con esa textura. En *Tick*, si el centro (el jugador adelantado (`AheadX` − `BackX`) / 2, redondeado a 1 m) se aleja más de `MaskRecenter` (6 m), actualiza el MPC y redibuja la máscara con `DrawMaterialToRenderTarget`. Es decir, un dibujo cada 6 m recorridos.
  - **Comprobado en PIE:** textura, MID y centro bien (−9000, −9600), sin errores nuevos (los avisos de división por cero de `BP_CityGenerator` son de antes). **Sin ver ni medir**: lo prueba el usuario.
- **2026-11-27** — Playtest: **no se ve la hierba y los personajes no se mueven.**
  - **Personajes atascados:** el HISM `Grass` tenía la colisión por defecto (`BlockAllDynamic`). Las 11 000 matas tenían cuerpo físico con la forma sin doblar, y el registro se llenaba de «is stuck and failed to move … Component: Grass». Además, eso explica parte del mal rendimiento de antes. Las propiedades de `BodyInstance` puestas con el MCP no se guardaban, así que la colisión se apaga con nodos (`SetCollisionEnabled` y `SetCollisionProfileName` = `NoCollision`) en el script de construcción y en *BeginPlay*. Comprobado: 0 atascos nuevos y peatones andando.
  - **Hierba invisible, causa probable:** el centro de la máscara pasaba por `MPC_LT_Ground` y se dibujaba en el mismo fotograma; los cambios de un MPC no llegan a la GPU hasta el fotograma siguiente, así que la máscara salía del centro anterior. **Arreglo:** al recentrar, *Tick* pone el centro en el MPC y marca `PendingDraw`; en el fotograma siguiente dibuja la máscara (`M_GrassMaskBake`, que lee el MPC) y pasa el centro a la hierba por su MID (`GrassMaskX/Y/Size` son ahora parámetros escalares de `M_GrassField`, que se aplican en el acto). Un intento con un MID del material de horneado no funcionó (no se puede crear desde el BP sin un componente), y se quitó.
  - **Comprobado en PIE:** el centro (−9000, −9600) coincide en el MPC y en el MID, sin errores ni atascos. **La hierba no se ha visto**: lo prueba el usuario.
- **2026-11-27** — Playtest: al empezar no hay hierba en la zona de salida, pero aparece al rato (con la mata provisional). Causa probable: el primer dibujo de la máscara llega antes de que `M_GrassMaskBake` esté compilado, y no se redibuja hasta alejarse 6 m. **Arreglo:** la máscara se redibuja también cada `MaskRefresh` (2 s), contados con `LastDraw`.
  - **Matas del usuario** (`ArtSource/Grass.blend`: `Mata_1`, `Mata_2`, `Mata_3`, hechas en metros y con 90° en Y sin aplicar). Se exportan **copias** con la transformación aplicada y × 0,25, sin tocar las originales, a `ArtSource/Export/Grass/SM_GrassClump_A/B/C.fbx`. Importadas en `/Game/Paraguas/Meshes/City/Grass/`: 44, 45 y 73 cm de alto; 18, 27 y 36 triángulos.
  - **`M_GrassField`:** parámetros `Variant` y `VariantCount`. Cada celda elige variante con su hash (h5), así que cada sitio del suelo usa siempre la misma mata.
  - **`BP_GrassField`:** tres HISM (`Grass` con A, `Grass2` con B, `Grass3` con C) con la misma rejilla, cada uno con su MID (`GrassMID`, `GrassMID2`, `GrassMID3`), su `Variant` 0/1/2, la máscara y el centro. Sin colisión los tres. Unas 33 000 instancias en total, la mayoría encogidas.
  - **Comprobado en PIE:** los tres MID con su variante y el centro correcto, sin colisión, sin errores ni atascos. **No visto en pantalla.**
- **2026-11-27** — Playtest: **la hierba sigue sin verse**, pero en el reflejo de un charco aparece una **rejilla regular de matas**. Diagnóstico: los reflejos de Lumen usan las mallas **sin el WPO**, así que enseñan las 33 000 instancias en su sitio de la rejilla. En la vista normal el WPO encoge todas las matas, así que **la máscara da 0 en todas partes**: o la textura sale vacía (el dibujo con `DrawMaterialToRenderTarget` no escribe nada) o la hierba la lee en otro sitio (UV o centro).
  - **En curso (sin probar):** función de depuración `BP_GrassField.ProbeMask`, que lee 25 píxeles de la máscara con `ReadRenderTargetUV` y suma el canal R en la variable `MaskProbe`. Falta llamarla justo después de `DrawMaterialtoRenderTarget` (en la rama `PendingDraw` del *Tick*) y leer `MaskProbe` en PIE: si es 0, el fallo está en el dibujo o el horneado; si es mayor que 0, en la lectura de `M_GrassField`. Hay que quitarla al terminar, porque leer la textura detiene el renderizado.
  - **Pendiente también:** quitar la hierba de los reflejos y de Lumen en los tres HISM (`bVisibleInReflectionCaptures`, `bVisibleInRayTracing`, `bAffectDistanceFieldLighting` y `bAffectDynamicIndirectLighting` a false), porque ahora el charco refleja la rejilla entera.
  - El usuario cerró Unreal guardando: `BP_GrassField` lleva `ProbeMask` sin conectar, y por fin están en disco `SM_GrassClump_A/B/C/Temp` (la importación no los había guardado).
- **2026-11-27** — H25, **`A_CatchWind` (volar, D82): `Ito.blend` preparado para que el usuario la anime** (bucle corto):
  - Acción nueva **`A_CatchWind`** (*fake user*) en `HeroRig`, que antes tenía puesta `A_ShiftAim` (no se toca). Todos los huesos salvo la bufanda tienen clave en reposo en los fotogramas 1 y 13. Rango manual 1–13 con *Cyclic Animation*, modificador *Cycles* en cada curva y *Cycle-Aware Keying* activado: al cambiar el fotograma 1, el 13 lo sigue y el bucle se cierra solo. Escena de 1 a 13 a 24 fps (0,5 s, como `A_Walk`). El usuario probó a alargarlo a 1–16 y **lo deja otra vez en 1–13**, con el 13 igual que el 1. El rig estaba en *Rest Position* desde la exportación de `SK_Ito` y no dejaba posar; se pasó a *Pose Position*.
  - Se parte del **reposo de Ito** y no de `A_HoldUmbrella`: esa pose se hizo sobre el rig anterior, y en el reposo de Ito no se ve como en el juego. Animada sobre `HeroRig` (reposo de Ito), lo que se ve en Blender es lo que saldrá en Unreal.
  - **Paraguas final de referencia:** `Umbrella_Ref` y `Umbrella_Ref_Rig`, añadidos desde `Worker.blend` a la colección nueva `CatchWind_Ref`, emparentados a `hand_r` a 5,3 a lo largo del hueso, como `UmbrellaSocket` (en `BP_PlayerCharacter`, `UmbrellaSK` no lleva desplazamiento propio). Abierto (`Closed` 0). No se exporta.
  - Ocultas las guías y los concepts. `HeroRig` en *Pose Mode* y con los huesos delante. Guardado.
  - **Para conectarla:** la bufanda la mueve `UpdateScarf` y la elevación de la malla es procedural (D82), así que la animación no necesita subir la pelvis. La capa 4 (IK del brazo) y `A_HoldUmbrella` pisarían el brazo derecho; al conectarla hay que bajarles el peso mientras dura.
- **2026-11-27** — H25, **`A_CatchWind` animada por el usuario y conectada** (D82): Ito en horizontal, «volando» detrás del paraguas, con poses en 1, 4, 7 y 10 y cierre en 13.
  - **Exportada** como `ArtSource/Export/Ito/A_CatchWind.fbx` (`HeroRig` renombrado a `root` solo durante la exportación, junto con `SK_Ito`, sin huesos hoja, solo esta acción, fotogramas 1–13). Comprobado reimportándola en Blender: `root` con 24 huesos y animación.
  - **Unreal:** importada contra `SKEL_Human` como `/Game/Paraguas/Meshes/Characters/Ito/A_CatchWind` (0,5 s, 13 claves); se borra la malla sobrante. `SKEL_Human` sigue con 25 huesos y git no lo ve cambiado. La pelvis tiene retargeting `AnimationScaled`, así que su desplazamiento en la animación se aplica.
  - **`ABP_Human`:**
    - Función nueva `UpdateCatch(Wind, Strength)`, llamada en el EventGraph después de `UpdateArmIK`, con `WindStrength` absoluta leída de `MPC_Wind` en un nodo nuevo.
    - Calcula el ángulo viento–mirada como `UpdateLoco` (relectura comprobada: Atan2 con G en Y y R en X). `bCatch` tiene histéresis: entra con fuerza ≥ `CatchStrengthOn` (480, como `GustStrongMin`) y ángulo ≤ `CatchAngleOn` (25°), y sale con fuerza < `CatchStrengthOff` (440) o ángulo > `CatchAngleOff` (40°).
    - `CatchAlpha` = FInterpTo hacia `bCatch` × `UmbrellaWeight` (solo el prota), a `CatchBlendSpeed` 4. Además, `CatchKeep` = 1 − `CatchAlpha`, `ArmIKOff` = máx(`ShiftWeight`, `CatchAlpha`) y `CatchLiftVec` = (0, 0, `CatchLift` × `CatchAlpha`), con `CatchLift` = 15. Los ajustes están en *Ajuste*.
    - **AnimGraph:** un Blend Multi nuevo mezcla la cadena de siempre (salida de `LayeredBoneBlend_3`, peso `CatchKeep`) con `A_CatchWind` en bucle (peso `CatchAlpha`), antes de pasar a espacio de componente. Lo que va después sigue igual: inclinación, warp, bufanda, etc.
    - Un Transform (Modify) Bone nuevo sobre `root` suma `CatchLiftVec` en espacio de componente (elevación de la malla, sin mover la cápsula).
    - El alfa del Two Bone IK del brazo pasa de (1 − `ShiftWeight`) a (1 − `ArmIKOff`), para que el IK no pise el brazo de la animación.
  - **Comprobado:** compila sin errores y en un PIE abierto (no lanzado por el agente) `UpdateCatch` corre (`CatchKeep` 1, `UmbrellaWeight` 1, `bCatch` falso sin ráfaga). **No visto volando**: no se puede forzar una ráfaga desde el agente.
  - **Ojo, guardado:** a las 12:02, con el agente a medio trabajo, alguien guardó `ABP_Human` (probablemente otra sesión con `save_assets` y la lista vacía). La versión en disco está a medias (sin `CatchKeep` ni el Blend del AnimGraph). La versión completa está en memoria y no se pudo guardar con el PIE abierto. **Resuelto:** después del PIE, `ABP_Human` quedó guardado completo (12:11; contiene `UpdateCatch`, `CatchKeep` y `A_CatchWind`, con los valores de *Ajuste* correctos).
  - El usuario la da por **perfecta** y pide que **volando no se caiga en las alcantarillas (D93)**. En `BP_CityGenerator`, función nueva `PlayerFlying` (jugador → malla → AnimInstance → cast a `ABP_Human` → `bCatch` o `CatchAlpha` ≥ 0,5). En el Tick, entre el Branch `IfThenElse_15` y el bucle de alcantarillas `MacroInstance_26`, una llamada a `PlayerFlying` y un Branch: si vuela, no entra en el bucle (la salida *Completed* del bucle no tenía nada conectado). **Ojo:** el EventGraph tiene **tres copias muertas** de la comprobación de caída (los `PlayerFell` de `CallFunction_28`, `_112` y `_172`, sin conexión al Tick); la viva es la de `CallFunction_199`. Compila y está guardado. Se hizo con otra sesión trabajando en el editor (hierba, `BP_PlayerCharacter`), sin tocar sus assets. **Probado por el usuario: «funciona genial».**
  — Siguiente paso: playtest del usuario con una ráfaga fuerte de espaldas (umbrales, `CatchLift`, velocidad de mezcla y si la inclinación o el warp quedan raros con el cuerpo en horizontal). Si se aprueba, apuntar los detalles en D82.
- **2026-11-27** — **Causa de la hierba invisible encontrada: el render target R8.**
  - `ProbeMask` conectada tras `DrawMaterialToRenderTarget`: con el render target en **`RTF_R8`** la máscara leía **0**; el mismo cálculo de `M_GrassMaskBake` repetido en Python da hierba en un 18 % del cuadrado (y unos 969 de suma en los 25 puntos de la sonda). Con **`RTF_RGBA8`** la sonda lee **733**, así que la máscara ya se escribe. `M_GrassMaskBake` compila bien (Surface, Unlit, emisivo) y la lectura de `M_GrassField` (UV, centro y tamaño) cuadra con el horneado.
  - **Arreglo:** `CreateRenderTarget2D` en *BeginPlay* con `RTF_RGBA8` (4 MB a 1024², asumible). `ProbeMask`, su llamada y la variable `MaskProbe` quitadas.
  - **Hierba fuera de Lumen:** los cambios en las plantillas de los componentes no llegan a la instancia del nivel (igual que la colisión), así que *BeginPlay* llama, en los tres HISM, a `SetVisibleInRayTracing`, `SetAffectDistanceFieldLighting` y `SetAffectDynamicIndirectLighting` con false. Comprobado en PIE: los tres a false. `bVisibleInReflectionCaptures` no tiene nodo en BP; no hace falta para el reflejo del charco (es de Lumen, no de una captura).
  - **Sin ver en pantalla**: la captura del MCP enseña el mundo del editor, no el del PIE. Lo comprueba el usuario: que se vean las matas (y que el charco ya no refleje la rejilla).
- **2026-11-27** — Playtest: la hierba se ve al empezar (con la mata provisional), pero al andar parece que desaparece.
  - **Comprobado en PIE (moviendo al jugador por el MCP):** la máscara exportada a PNG con `ExportRenderTarget` es correcta en las dos posiciones (las calles caen justo en los múltiplos de `Pitch`, y al moverse 15 m la textura se desplaza 15 m). Los MID tienen el centro bueno. Con la máscara forzada a 1, hay matas en todas partes incluso a 60 m del inicio, y los límites del actor lo siguen: **no hay fallo de recorte ni de máscara**.
  - **Fallo real:** en la instancia de `L_City`, `Grass` tenía `SM_GrassClump_Temp` y `Grass2`/`Grass3` no tenían malla. La plantilla del BP sí tiene A/B/C, pero la instancia del nivel guardaba valores propios que la tapaban (lo mismo que pasó con la colisión y los ajustes de render). Solo se pintaba un tercio de las celdas (la variante 0), con la mata provisional. **Arreglo:** A/B/C puestas en la instancia y `L_City` guardado. Comprobado en PIE: las tres mallas cargadas y bastante más hierba.
  - **Ojo para el futuro:** los cambios en los componentes de `BP_GrassField` hechos desde el MCP no llegan a la instancia de `L_City`. Hay que cambiarlos también en la instancia (o por nodos en *BeginPlay*).
  - Lo que sigue pareciendo "desaparecer" es seguramente el diseño de la máscara: en las calles solo hay hierba en parches de calzada y en las juntas de las aceras; las zonas verdes pintadas del suelo no coinciden con los parches de la máscara. **Pendiente de que lo vea el usuario.**
- **2026-11-27** — El usuario confirma que ya se ve la hierba y pide **más densidad y movimiento fluido, como en *Breath of the Wild***. Elige: movimiento continuo con olas, alfombra donde hay hierba y que se aparte al pasar el prota → **D91** (cambia D90).
  - **`M_GrassMaskBake`:** devuelve dos canales: **R** = hay hierba (como antes) y **G** = alfombra (parches de calzada, huecos de losa y plazas; las juntas solo van en R).
  - **`M_GrassField`** (Custom `GrassWPO` reescrito):
    - Alfombra: en G salen todas las celdas y un poco más grandes (`CarpetScale` 1,2); en las juntas solo una parte (`Thin` 0,4), para que no queden más tupidas que antes.
    - Viento **continuo** (fuera los saltos de `FPS`): flexión base `WindStrength01` × `BendAmt` más **olas** que avanzan en la dirección del viento (`WaveLen` 900 cm, `WaveSpeed` 500 cm/s × (0,4 + fuerza), `WaveAmp` 0,7, ondulación lateral `CrossLen` 1800). Con viento 0 queda una ola mínima (como si la fuerza fuera 0,15) y el vaivén `Sway` continuo.
    - **El prota aparta la hierba:** parámetro vectorial `PlayerPos`, radio `PushRadius` 110 cm, fuerza `PushAmt` 1. La flexión total se limita a `MaxBend` 1 (× `RefH`).
    - Quitados los parámetros que ya no usaba (los de zonas, que viven en el horneado desde la versión con máscara, más `FPS`, `Variant` y `VariantCount`).
  - **`BP_GrassField`:**
    - `Spacing` 22 (antes 35). La rejilla ya no es un rectángulo sino un **trapecio con la forma de lo que ve la cámara**: de `BackX` 800 detrás a `AheadX` 1950 delante, con media anchura de `HalfYNear` 1100 (variable nueva) a `HalfY` 2450.
    - **Cada celda va a uno solo de los tres HISM**, según (i + 2j) mod 3, en vez de repetir la rejilla entera en los tres. Para que el reparto no cambie al moverse, el actor salta de 3 × `Spacing` en 3 × `Spacing` (66 cm).
    - Resultado: **20 112 instancias en total** (antes unas 33 000), con unas 2,5 veces más celdas por metro cuadrado.
    - *Tick* pasa la posición del prota a los tres MID (`PlayerPos`). *BeginPlay* ya no pone `Variant`. El *EventGraph* y el script de construcción se rehicieron enteros.
  - **Comprobado en PIE:** sin errores, tus tres matas, ajustes de render a false, `PlayerPos` llega a los MID; se ven alfombras en los parches y matas sueltas en las juntas. **Sin comprobar:** el movimiento (en el menú el viento está a 0 y la captura del MCP es una foto fija) ni el rendimiento.
- **2026-11-27** — El usuario graba una partida (vídeo en `Videos/Captures`, 11-59-27): **la hierba sigue desapareciendo** al andar.
  - Fotogramas sacados con Blender en segundo plano (no hay ffmpeg instalado). No se vio un borde recto claro. Hipótesis: la rejilla se anclaba al prota y la cámara va con retraso (`CameraLagSpeed` 5, FOV 90, brazo 1000, pitch −50), y las esquinas de arriba tenían ~1,3 m de margen. Se cambió el anclaje a la cámara (`BackX` 100, `AheadX` 2800, `HalfYNear` 1050, `HalfY` 2650; 21 899 instancias).
  - Tras ese cambio **no salía hierba en PIE** (ni con la máscara forzada a 1), aunque en el editor sí. Sin resolver: en PIE las variables, los MID y las instancias estaban bien; en Simulate *BeginPlay* no creaba ni el render target ni los MID.
  - **El usuario decide dar pasos atrás y empezar poco a poco: se quita la hierba 3D del nivel.** `BP_GrassField` sale de `L_City` (el generador no la usaba). Los assets se quedan en disco sin usar: `BP_GrassField` (versión anclada a la cámara), `M_GrassField` (D91, sin la línea de depuración), `M_GrassMaskBake` (R/G) y `SM_GrassClump_A/B/C/Temp`. D90/D91 siguen como objetivo, pendientes de rehacer por pasos.
- **2026-11-27** — **Cámara adelantada (D92)**, pedido por el usuario antes de volver a la hierba.
  - `BP_GameTuning`: variables nuevas en la categoría *Camara*: `LookAheadSide` 330, `LookAheadDown` 300 y `LookAheadSpeed` 2 (también puestas en `DA_GameTuning`).
  - `BP_PlayerCharacter`: función nueva `CameraLookAhead`, llamada en el *Tick* de juego justo después de `UpdateArt` (no en el modo guionizado de los menús). Objetivo = (mín(`TargetDir.X`, 0) × `LookAheadDown`, `TargetDir.Y` × `LookAheadSide`, 0); `CameraBoom.TargetOffset` va hacia él con VInterpTo (delta del mundo). `BeginEntry` y `EnterMenuState` ponen `TargetOffset` a 0, para que el encuadre de los menús no quede desplazado.
  - Cuentas: con la cámara mirando al prota, el prota está en el centro. Para dejarlo a 1/3 del borde: a los lados, 1/3 de la media anchura a 10 m de la cámara (tan 45° × 1000 / 3 ≈ 333 cm); hacia abajo, el rayo 10,6° por encima del centro (16:9) llega al plano del prota 290 cm más lejos que el centro (≈ 300).
  - **Sin probar jugando:** desde el MCP no se puede empezar la partida (la tecla no llega al juego). Comprobado que compila y que el *Tick* llama a la función. **Ojo con el ratón:** al desplazarse la cámara, el punto del suelo bajo el cursor también se mueve, así que al apuntar con ratón el giro puede notarse algo distinto; lo valora el usuario.
  - `DA_GameTuning` y `BP_PlayerCharacter` aparecían como modificados al recompilar `BP_GameTuning` (dependen de él). La sesión de animación que tocaba `ABP_Human`/`A_CatchWind` ya no estaba activa para confirmar si eran cambios suyos; se guardaron por nombre.
  - **Probado por el usuario:** «funciona genial». Valores sin cambiar (330 / 300 / 2).
- **2026-11-27** — **Hierba colocada por el generador (D101).** El usuario pregunta si la hierba la ponía el generador: no, era el actor aparte `BP_GrassField`, que solo copiaba el cálculo de zonas del suelo (`M_GrassMaskBake`) con los datos que `SetGroundMPC` deja en `MPC_LT_Ground`. Se rehace desde `BP_CityGenerator`.
  - **`M_Grass`** (`Materials/`): material sencillo, sin máscara ni viento. Doble cara, normal hacia arriba en espacio de mundo y color de `GrassA` × `Dark` (0,8) en la raíz a `GrassB` × `Tip` (1,15) en la punta (`MPC_LT_Ground`), según la altura local hasta `RefH` (40), con variación por instancia (`PerInstanceRandom`). Rugosidad 0,8. Marcado para instancias. Asignado a `SM_GrassClump_A/B/C`, que traían el material de rejilla del motor.
  - **Piezas** (`Meshes/City/Grass/`), hechas en Unreal uniendo actores (`merge_actors`) con las matas del usuario. La primera mata va en el centro, para que el pivote quede centrado. `merge_actors` antepone `SM_` al nombre: se renombraron.
    - `SM_GrassPatch`: alfombra de 2 × 2 m con 49 matas (rejilla de 7 × 7 con desplazamiento, giro y tamaño al azar). Unos ±1,3 m y 86 cm de alto.
    - `SM_GrassCluster`: montón de 8 matas en ~80 cm (±0,55 m).
  - **`BP_CityGenerator`:**
    - Cinco HISM nuevos: `GrassPatches`, `GrassClusters` y `GrassTuftsA/B/C`.
    - Variables nuevas en la categoría *Hierba*: `GrassSideW` 164, `GrassPatchStep` 190, `GrassPatchMargin` 110, `GrassBaldMin/Max` 100/220, `GrassRoadGroups` 4, `GrassGroupTufts` 3, `GrassLoneTufts` 6, `GrassCurbStep` 120, `GrassCurbChance` 0,25 y `GrassGapTufts` 12.
    - `AddTuft(X, Y)`: mata suelta con variante A/B/C (40/40/20 %), giro y tamaño (0,8–1,25) a partir de `Hash01` de la posición.
    - `BuildGrass`, llamada en `BuildCity` después de `BuildFurniture`, recorre las 38 × 38 manzanas:
      - **Plazas** (`PlazaRoll`): parches cada `GrassPatchStep`, con desplazamiento de ±25 cm, giro en múltiplos de 90° ± 15° y algo de escala. Se saltan dentro de 1–3 calvas redondas de radio `GrassBaldMin`–`GrassBaldMax`.
      - **Calzada:** de 0 a `GrassRoadGroups` grupos por manzana, cada uno con un montón y `GrassGroupTufts` matas a menos de 1,6 m, más `GrassLoneTufts` matas sueltas.
      - **Borde de la acera:** unas 20 matas por manzana (4 × lado / `GrassCurbStep` × `GrassCurbChance`), a ±20 cm de la línea de la calzada.
      - **Huecos entre adoquines:** `GrassGapTufts` matas en la franja de la acera.
    - Resultado: **75 687 piezas** (9 223 parches, 2 898 montones y 63 566 matas sueltas). La ciudad entera se reconstruye en **3,3 s**.
  - **Problemas resueltos:**
    - *Runaway loop*: el límite de 1 000 000 de vueltas cuenta todo el script de construcción de la ciudad. El borde de acera recorría 80 posiciones por manzana para quedarse con el 25 %; ahora sortea unas 20 directamente.
    - Igual que con `BP_GrassField`, la instancia de `L_City` tapaba la malla y la sombra de los componentes nuevos (salían sin malla y con sombra, aunque `BuildGrass` las pone por nodos). Se fijaron en la instancia: malla, `CastShadow` y `bCastDynamicShadow` a false.
    - El `DSL` largo se pasó al editor por un `.txt` en `Saved/` (`read_file` solo admite ciertas extensiones). El archivo se borró después.
  - **Comprobado** con capturas del editor: plaza llena con calvas a la vista y matas por calzada, bordes y aceras. **Pendiente:** el usuario lo ve jugando. Algunas matas caen dentro de los charcos, porque el generador no sabe dónde están. Hierba sin viento. Rendimiento sin medir.
- **2026-11-27** — El usuario: «me encanta como está ahora». Pide el color **más verde oliva, más saturado y más oscuro** (con la luz del juego brilla mucho) y **variación de colores**: matas más grises, otras como ahora y algunas anaranjadas.
  - **`M_Grass`** reescrito: el color ya no sale de `MPC_LT_Ground`, sino de una **paleta propia de cuatro tonos**, cada uno con raíz y punta (parámetros vectoriales):
    - Oliva (base): `OliveRoot` / `OliveTip`.
    - Gris: `GreyRoot` / `GreyTip`.
    - Amarillo-verdoso (el de antes, más apagado): `YellowRoot` / `YellowTip`.
    - Naranja: `OrangeRoot` / `OrangeTip`.
  - **Reparto:** un valor *t* = ruido suave del mundo en manchas de `NoiseScale` (160 cm) × 0,75 + `PerInstanceRandom` × 0,25. Así varía también dentro de un mismo parche de plaza, no solo entre piezas. Pasa de oliva a gris en `GreyFrom` (0,5), a amarillo en `YellowFrom` (0,72) y a naranja en `OrangeFrom` (0,84), con transiciones suaves.
  - **Menos brillo:** `Bright` 0,8 (multiplica todo), `Specular` 0,2 (nuevo) y `Roughness` 0,9.
  - **Visto en capturas del editor:** manchas oliva, grises, amarillentas y naranjas. Lo claro que asoma entre matas en las plazas es el césped pintado del suelo (`M_LT_Ground`), no la hierba 3D. **Pendiente** de ver con la luz del juego.
- **2026-11-27** — El usuario pide **oscurecer el suelo de las plazas** y que **puedan salir charcos en ellas**. Cambios en el Custom `LT_Ground` de **`M_LT_Ground`**:
  - `pz` = `inner` × `plaza`. El color de la hierba pintada se multiplica por el nuevo parámetro vectorial **`PlazaGrassTint`** (0,42 / 0,5 / 0,28, oliva oscuro) solo en las plazas.
  - **Charcos en plazas** (nuevo escalar **`PlazaPuddles`**, 1 = sí): en las plazas, el charco ya no se anula por la hierba (`grass × (1 − pz × PlazaPuddles)`) ni por estar sobre losa sin junta. La rugosidad de la hierba ya no tapa el agua (`lerp(Rough, 0.8, grass × (1 − puddle))`), para que refleje.
  - **Visto en capturas del editor:** plaza más oscura y charcos con ondas en las calvas y entre la hierba. La hierba 3D crece también encima de los charcos, porque el generador no sabe dónde caen (el ruido del charco es de la GPU); queda como césped encharcado. Si se quiere que la hierba los evite, habría que repetir ese ruido en el generador.
- **2026-11-28** — **Viento en la hierba del generador** (D91 sobre la técnica de D101):
  - **`MPC_Wind`:** vector nuevo `PlayerPos` (por defecto muy lejos, z −100 000, para que en el editor no aparte nada).
  - **`M_Grass`:** Custom nuevo `GrassWind` en World Position Offset. La flexión crece con la altura local (`hf` = altura / `BendH`, al cuadrado), así que la raíz no se mueve.
    - **Viento base:** `WindStrength01` × `BendAmt` en la dirección de `WindDir`.
    - **Olas** que avanzan con el viento: `WaveLen` 900, `WaveSpeed` 500 × (0,4 + fuerza), `WaveAmp` 0,6 y ondulación lateral `CrossLen` 1800. Con el viento a 0 queda una ola mínima, como si la fuerza fuera 0,15.
    - **Vaivén** por instancia y posición (`Sway` 0,06).
    - **Ito aparta la hierba:** `PushRadius` 110 y `PushAmt` 1.
    - Flexión limitada a `MaxBend` 1. La punta baja un poco al doblarse.
    - Grupo de parámetros *Viento*. El ruido de las olas usa la posición de cada vértice, así que dentro de un parche las matas no se mueven todas igual.
  - **`BP_PlayerCharacter`:** función `UpdateGrassMPC` (pone `PlayerPos` en `MPC_Wind` con la posición del actor), llamada en el *Tick* de juego después de `CameraLookAhead`.
  - **Comprobado en el editor:** la hierba se dibuja bien con el desplazamiento y se mueve (un 12 % de los puntos de la hierba cambia entre dos capturas con 1,5 s de diferencia). **Sin ver jugando** (con viento real e Ito empujando); rendimiento sin medir.
- **2026-11-28** — **Ráfaga al cambiar el viento (D103).**
  - **`MPC_Wind`:** `GustTime` (escalar, por defecto −1000, así que no hay ráfaga hasta el primer cambio), `GustOrigin` y `GustDir` (vectores).
  - **`BP_PlayerCharacter.HandleWindChanged`** (ya sonaba `SFX_WindGust` y temblaba la cámara): además pone `GustTime` = `GetGameTimeInSeconds` (misma base que el nodo *Time* del material), `GustOrigin` = posición de Ito y `GustDir` = `NewDir`, la dirección nueva. Se usa esa y no `WindDir`, porque el MPC gira poco a poco durante la transición.
  - **`M_Grass`, Custom `GrassWind`:** un frente recto perpendicular a `GustDir`, que empieza `GustStart` (3000) a barlovento de `GustOrigin` y avanza a `GustSpeed` (2500 cm/s). Duración = 2 × `GustStart` / `GustSpeed` ≈ 2,4 s; se apaga en el último 20 %. Dobla la hierba `GustAmp` (1,2) en la dirección nueva, con una campana de ancho `GustWidth` (450) delante del frente y el doble detrás (estela). `MaxBend` pasa de 1 a 1,6 para que la ráfaga destaque. Parámetros en el grupo *Rafaga*.
  - **Comprobado:** compila y en PIE la hierba sale con su material, sin errores de Blueprint. **Sin ver la ráfaga en pantalla** (no se puede empezar la partida desde el MCP); lo prueba el usuario. En el menú también hay ráfagas, así que puede verse allí.
  - Al añadir entradas a un Custom antes que el código, el editor avisa de «Failed to compile» en ese paso intermedio; no es un error del estado final (ya pasó el 2026-11-27).
  - **Probado por el usuario:** viento, ráfaga y apartarse al pasar Ito «funciona muy bien». Valores sin cambiar.
- **2026-11-27** — El usuario pasa sus primeras piezas pintadas de UI: **números del contador** (0–9 y `:`), **cursores** (flecha amarilla y mano con rayitas de pulsado) y **reloj con flecha** para la meta. Decide cómo se usan → **D94** (reloj de meta), **D95** (cursores) y **D96** (números). Fotos guardadas en `ArtSource/Paintings/Reference/UI/` (`UI_Digits.jpg`, `UI_Cursors_GoalClock.jpg`). **Solo apuntado**: se implementa cuando el usuario lo pida (tarea en H23). Antes se le propuso la lista de piezas del pack de menús (logo, fondos de botón sin texto con estados, marca de foco, slider, panel, fuente; extras: títulos pintados, borde del iris, variantes para *boiling*, iconos de entrada).
- **2026-11-27** — El usuario quiere un **juego sin palabras**. Define iconos de menús, opciones y pausa, la nueva secuencia de inicio con el reloj, la cajita de power-ups y la victoria; el agente pregunta por título, derrota, tiempo de la victoria y power-ups instantáneos → **D97–D100**. Solo apuntado (tarea en H23), sin implementar. Confirmado después: altavoz para el slider general. Luego confirma: flecha curva para atrás, Restart se queda en la pausa (icono repetir), el prota entra por el borde y recibe el control al acabar la secuencia, y se suman al tiempo los segundos de la animación (el timer corre durante ella para meter urgencia).
- **2026-11-28** — El usuario entrega el pack de iconos en digital (contorno en 3 fotogramas, relleno, fondo en 4) → **D102** (asignaciones, slider boca/cremallera, cualquier tecla en el título). El relleno de la cajita será la barra de tiempo, en vez del círculo.
  - Recorte con Blender en segundo plano: color a alfa contra el gris de fondo de las láminas; las fotos de cera (EXIF girado 90°) con estimación del papel, huecos de las cifras transparentes, corte entre flecha amarilla y mano, y reloj/flecha separados por perfil radial reflejado. 40 texturas importadas (UI, sin mips).
  - `M_UI_Boil` (UI, translúcido, nodo Custom): tira de fotogramas, `BoilFPS` en `MPC_UI`, `Fill`, `Split`/`SplitIdx` para el slider. Primer intento no compilaba (`Tint.a` en un float3; arreglado).
  - `WBP_Menu`: iconos, filas horizontales, sliders con boca y cremallera, `T_PressPad`, `B_EndHome`. El DSL de grafos reescribe mal algunos nodos al releerlos (`Class|BPSGSettings|…` en vez de `Class|BPGIParaguas|…`; corregido). Se probó un `IA_AnyKey` con la tecla AnyKey, pero el editor no ofrece su nodo hasta reiniciar: se borró y se hizo con `OnKeyDown` en el widget.
  - PIE: menú principal con iconos hirviendo, visto. Sin probar: opciones, pausa, final y cualquier tecla.
- **2026-11-28** — **HUD sin palabras** en `BP_HUD_Paraguas`: `DrawTimer`, `DrawPowerUps` y `DrawGoalMarker` reescritos con las texturas pintadas (`DrawTexture`/`DrawMaterial` de Canvas; la barra de la cajita se recorta con el ancho de UV del `DrawMaterial`). Funciones nuevas `DrawDigits` y `TimerText`; variables `DigitTex` y `DigX`. Probado en PIE arrancando con `StartMode` 2 (devuelto a 0): timer 4:52, cajita vacía, reloj en el borde con flecha y 726 m.
- **2026-11-28** — **Secuencia de inicio, finales y cursores sin palabras** (D98, D100, D95). `M_UI_Iris` con las rayas pintadas; intro dibujada por el HUD; `IntroTimerTick` en el GameMode (enganchado al principio de `IntroTick` sin reescribir la función); `IntroTimeBonus` nuevo en `BP_GameTuning` (5 s); `DA_GameTuning`: `IntroTextTime` 1,2 y `IntroFlyTime` 2,5. Finales con reloj y cifras (`M_UI_Digit`, atlas `T_UI_DigitAtlas`, script `ui_digit_atlas.py`). Cursores por widget con `SetMouseCursorWidget`.
  - Lecciones del DSL de grafos: `(if (Utilities|IsValid x) …)` pierde el cuerpo (hay que usar la forma `(:"Is Valid" …)`); `bind` de un literal no vale; las variables bool se llaman sin la «b» (`GetEndLost`); los `GetScalarParameterValue` y `SetBrushFrom…` ambiguos se resuelven a la clase equivocada; releer y reescribir un grafo entero cambia algunos nodos (`BPSGSettings`, `|GetbX`), así que se corrigen a mano antes de escribir.
  - Probado con capturas de PIE (intro con `IntroTextTime` 8 y derrota con `TimeLimit` 2, ambos devueltos a 1,2 y 300; `StartMode` devuelto a 0). Sin errores de ejecución en el log.
- **2026-11-28** — **Correcciones del usuario a la UI**: flecha del reloj limpia y más metida bajo el reloj, mano como único cursor de menús, iris al caer por la alcantarilla, más exposición en los iconos, sin ceros fantasma, Quietos/Ligero como icono que se desvanece (D95 y D99 concretadas).
  - `ShowPanel 4` de `EndTick` se escribió como 0 (los literales de `CallFunction` posicionales no siempre llegan; se corrigió el pin a mano). El *EventGraph* de `WBP_Menu` arrastraba nodos huérfanos de reescrituras anteriores: limpiados (los eventos y sus cadenas siguen completos).
  - Comprobado en PIE: flecha del reloj sin trazos negros y cifras más claras. Sin probar: cursores, iris en alcantarilla, Quietos/Ligero.
- **2026-11-28** — H25, **`ArtSource/City_Props.blend` preparado para que el usuario modele el mobiliario, los voladores y la alcantarilla** (vía Blender MCP, guardado antes y después):
  - Unidades en cm (*Unit Scale* 0,01), recorte del visor 1–100000; cubo por defecto borrado.
  - Colección **`Props`**: 12 piezas provisionales con la medida y el pivote de §12.8, en fila sobre X: `SM_Tree_Trunk/Canopy/Stump`, `SM_Bin`, `SM_Mailbox`, `SM_Sign_Pole/Plate`, `SM_Base`, `SM_Manhole`, `SM_ManholeCover`, `SM_Debris_Box`, `SM_Debris_Bucket`. Pivote en la base salvo copa, placa, tapa, caja y cubo (centro; **el de la caja y el cubo está por confirmar** con `BP_FlyingDebris` al importar). La copa a 396 sobre el tronco y la placa recta junto al poste, solo para verlas juntas.
  - **`Guides`** (las mismas piezas en alambre, sin poder seleccionarse) y **`Ref_Escala`** (Ito 177 y peatón 160).
  - Materiales `M_Props`, `M_Manhole_Hole` (negro) y `M_ManholeCover` con `T_Paint_Manhole_BC` en las tapas (cilindro con UV).
  - Textos **`LEEME`** (reglas) y **`export_props`** (cada pieza de `Props` a `ArtSource/Export/Props/<nombre>.fbx` con los ajustes de §12.3; salta las que tengan giro o escala). Probado exportando a una carpeta temporal.
- **2026-11-28** — H25, **alcantarilla como pozo falso con peldaños (D106)**:
  - **Blender:** `SM_Manhole` pasa a ser un disco plano de 32 lados (r 104, cara a +Z) con UV planas centradas. El material no las necesita (va por posiciones), pero quedan para un posible marco o textura.
  - **Unreal:** material nuevo **`/Game/Paraguas/LookTest/M_LT_ManholeShaft`** (Default Lit, Specular 0, Roughness 1, `bUsedWithInstancedStaticMeshes`). `MI_Manhole` pasa a ser hija suya (antes de `M_LT_Hole`; su parámetro `Color` queda sin uso). Funciona sobre el cilindro actual del ISM `Manholes`, sin tocar `BP_CityGenerator`.
  - **Cómo funciona:** un nodo Custom (`ManholeShaft`) lanza el rayo de la cámara desde cada píxel del disco y lo corta con un tubo de radio `Radius` (104) que baja. Con la profundidad del choque dibuja hiladas de ladrillo (22 × 40, juntas de 2,5) en `WallColor` y una escalera de peldaños (cada 30, de 6 de grueso y 48 de ancho, desde 12 de profundidad) en `RungColor`, con sombra bajo cada peldaño y un labio algo más claro arriba. Todo se oscurece con `pow(1 − d / MaxDepth, Falloff)` hasta negro. La escalera cae en un lado distinto en cada alcantarilla (semilla por posición, ±50° alrededor de +X, el lado que ve la cámara).
  - **Parámetros** (se pueden tocar en `MI_Manhole`): `Radius` 104, `MaxDepth` 150, `Falloff` 2,6, `WallTint` (1,1,1; multiplica el color de pared), `RungColor` (0,17; 0,14; 0,24).
  - **Correcciones del usuario (mismo día):**
    - **Ladrillos morados de la paleta:** la pared lee `MPC_LT_Ground.GroundA` (el morado del suelo; *Component Mask* RGB, porque el parámetro de colección sale en float4) × `WallTint`.
    - **Agujero más oscuro:** `MaxDepth` 210 → 150 y `Falloff` 2,2 → 2,6.
    - **Peldaños que se movían:** la semilla del lado de la escalera salía de la posición relativa a la cámara y cambiaba al moverse. Ahora sale de un segundo *Transform Position* (Instance → World absoluto). Comprobado con la cámara desplazada: la escalera se queda en su sitio.
    - **Antialias:** juntas, peldaños y borde de la escalera suavizados con `fwidth`; el dibujo de ladrillos y peldaños se apaga cuando las hiladas miden menos de unos 3 píxeles (hacia el fondo), para que no parpadee.
    - **Escalera quitada** a petición del usuario (no le gustaba): el código de los peldaños se borra del nodo Custom. `Seed` y `RungColor` siguen conectados pero sin uso (el compilador los descarta).
  - **Notas para agentes:**
    - En un ISM, el centro de cada instancia es *Transform Position* de (0,0,0) con origen **`TRANSFORMPOSSOURCE_Instance`**; con `Local` y con *Object Position* sale el origen del componente.
    - Las dos posiciones van relativas a la cámara (`World Position` en `WPT_CameraRelative` y destino `TranslatedWorld`).
    - Con un emisivo *unlit* la pared salía negra por la exposición de la escena; por eso es *Default Lit*.
    - El array `Inputs` del nodo Custom solo se deja ampliar de uno en uno con `set_properties`.
  - Comprobado en el visor de `L_City` (cámara a −55°): de cerca se ven ladrillos, escalera y fondo negro, y a distancia de juego se lee como un agujero hondo con el contorno igual que antes. **Sin probar en PIE ni por el usuario.** La pared sigue algo clara con el sol de mediodía: queda para ajustar `WallColor`/`MaxDepth` a su gusto.
- **2026-11-28** — **Rayas de viento al cambiar el viento (D104) y outline de portadores (D105)**, a petición del usuario (preguntas: rayas de colores, outline visible siempre, colores sincronizados).
  - **`VFX/NS_WindGust`** (copia de `NS_RainSky` sin `Splashes`): un emisor, *Loop Behavior* Once (0,5 s), `SpawnBurst_Instantaneous` con `User.GustCount` (70). Caja `User.GustBoxSize` (2000 × 8000 × 300) en ejes del viento con pivote `User.GustBoxMidpoint` (3; 0,5; 0,2), es decir, de 6000 a 4000 uu a barlovento de Ito y 80 m de ancho. Velocidad en cono: eje `User.GustDir`, `User.GustSpeed` 5000, `User.GustJitter` 2°; vida `User.GustLifetime` (2 s). Rayas de 8–14 × 400–900 uu, alineadas con la velocidad.
  - **`MI_WindGust`** (copia de `MI_RainSky`, mismos tres colores): `Opacity` 0,6, `FadeSharpness` 4, `Brightness` 1,2 (con 2,5 salían casi blancas).
  - **`BP_PlayerCharacter`:** función nueva **`SpawnWindGust(Dir)`** (`SpawnSystemAtLocation` en Ito, girado con `RotationFromXVector` de la dirección plana, y `GustDir` al Niagara), llamada al final de `HandleWindChanged` con `NewDir`.
  - **`Materials/M_PickupOutline`** (postproceso, `BL_SceneColorAfterDOF`, nodo Custom): un píxel es contorno si **no** tiene el stencil `StencilID` (10) pero sí lo tiene algún vecino en un anillo de 16 direcciones a `Thickness` px (4, escalado a 1080p) y a la mitad. Como el Custom Stencil no se tapa con la escena, la silueta se ve a través de los edificios y el interior no se rellena. Color `ColorA/B/C` (rosa, celeste, amarillo) por `floor(Time × FPS) mod 3` con `FPS` 12; `Intensity` 1,6 y `Strength` 1. Puesto en *Weighted Blendables* del `PostProcessVolume` de `L_City` (`PP_Look`, ilimitado).
  - **Proyecto:** *Custom Depth-Stencil Pass* = *Enabled with Stencil* (`r.CustomDepth=3` en `DefaultEngine.ini`).
  - **`BP_Pedestrian.SetPickup`** reescrita: guarda `PickupType`, oculta `HeadMesh` siempre y activa *Render CustomDepth* con stencil 10 en el cuerpo, `HeadSK` y `TieMesh` si `Type` > 0 (lo apaga con 0, que es lo que llama `PickupTick` al cogerlo). Ya no usa los `MI_Pickup*` (siguen en disco).
  - **Comprobado en PIE** (`StartMode` 2, devuelto a 0): ambos Blueprints compilan, sin errores en el log; se ve el contorno rosa en la silueta de un portador y la ráfaga cruzando la pantalla. **Sin ver todavía:** el ciclo de colores en movimiento, el contorno detrás de un edificio, la ráfaga con el brillo nuevo y si el ancho (80 m) y la distancia cubren toda la pantalla con la cámara adelantada. Lo prueba el usuario.
  - **Probado por el usuario:** el outline «está genial». Se le explica cómo ajustar la ráfaga desde los *User Parameters* de `NS_WindGust` y `MI_WindGust`.
- **2026-11-28** — **Las rayas avisan del cambio de viento (D107)**, a petición del usuario (preguntas: llega todo, no solo los efectos; ~1 s de antelación).
  - **`BP_WindManager`:** `ChangeWind` ya no aplica el viento: tras elegir dirección y fuerza llama a **`BeginWindChange`** (en lugar de `SetTransitionAlpha 0` + `OnWindChanged` + `ScheduleNextChange`, que pasan a **`ApplyWindChange`**). `BeginWindChange` llama a **`SpawnWindWarning(Dir)`**, que lanza `NS_WindGust` en Ito girado a la dirección nueva y **devuelve el retraso** = (X de `GustBoxMidpoint` − 0,5) × X de `GustBoxSize` / `GustSpeed`, leídos del propio Niagara (1 s con los valores actuales; 1 s si no puede leerlos). Así, si el usuario cambia la velocidad o la caja, el aviso se ajusta solo. Después pone la ola de la hierba en `MPC_Wind` (`GustTime` = ahora + retraso − **`GrassGustLead`** (1,2 s, lo que tarda el frente de `M_Grass` en llegar a Ito), `GustOrigin` = Ito, `GustDir`) y un temporizador a `ApplyWindChange`. Mientras espera, `TransitionAlpha` sigue en 1, así que el viento no se mueve.
  - **`ForceWind`** (Shift Wind y arranque) limpia antes el temporizador `ApplyWindChange`, para que un aviso pendiente no pise el viento del jugador.
  - **`BP_PlayerCharacter`:** se borra `SpawnWindGust` (las rayas las lanza el WindManager). `HandleWindChanged` sigue con sonido y temblor, y solo pone la ola de hierba si `GustTime` del MPC tiene más de 2,5 s (es decir, en el Shift Wind; en los cambios avisados ya la puso el WindManager). El `GetScalarParameterValue` de MPC volvió a salir del DSL con la clase de *MaterialInstance*; se rehizo con `create_node` y `declaring_class` = `KismetMaterialLibrary`, y es impuro: hay que meterlo en la cadena de ejecución.
  - **Comprobado en PIE** (`StartMode` 2, devuelto a 0): compila, sin errores nuevos en el log (los *Divide by zero* son de `BP_CityGenerator`, de antes). Midiendo `FromYaw` y `TransitionAlpha`: en tres cambios seguidos, aviso → cambio ≈ 1,33 s de reloj, con el PIE a menos de tiempo real (la transición de 0,3 s midió ~0,33 s), o sea ≈ 1–1,2 s de juego. **Sin ver en pantalla** si las rayas cruzan justo por Ito en el cambio y si la ola de hierba coincide. **Probado por el usuario:** «funciona guay por ahora».
- **2026-11-28** — H25, **mobiliario, voladores y alcantarilla del usuario en el juego** (modelados por él en `ArtSource/City_Props.blend`):
  - **Revisión en Blender** (guardado antes y después). Arreglado por el agente:
    - `SM_Tree_Canopy` estaba fuera de `Props`, con escala 1,42 sin aplicar y sin material: movida, escala aplicada, `M_Props`.
    - Pieza nueva del usuario **`SM_Manhole_Border`** (aro de r 100–126, z −9,6 a 13,6): escala aplicada y material `M_Manhole_Border`. Sale unida a `SM_Manhole` como segundo material (`MERGE` en `export_props`).
    - `SM_ManholeCover` no tenía UV: UV planas desde arriba (0–1 de borde a borde) para la cara pintada (D87).
  - **Medidas reales frente a las de la tabla** (el usuario las hizo así; el juego conserva la colisión de antes):
    - papelera 109 × 104 × 98 (tabla Ø 60 × 108; lleva salientes);
    - buzón 75 × 83 × 171 (68 × 53 × 165);
    - tronco Ø 55 × 269 (42 × 264) y copa 353 × 365 × 422 (360 × 360 × 288);
    - tocón Ø 60 × 58 (45 × 50), poste Ø 17 × 268 (12 × 260), placa 72 × 9 × 54, base 30 × 30 × 43;
    - cubo Ø 72 × 79 (60 × 80), caja 63 × 50 × 44, tapa Ø 208 × 14 (8);
    - la caja tiene solapas de una cara (aristas abiertas).
  - **Exportación:** `export_props` a `ArtSource/Export/Props/` (tamaño real, fuente) y texto nuevo **`export_props_game`** a `ArtSource/Export/Props/Game/` (**normalizada**).
  - **Normalizada, por qué:** el generador y `BP_FlyingDebris` colocan primitivas del motor (cilindro/cubo/esfera de 100, pivote en el centro) y las escalan a la medida de §12.8. Cada pieza se mete en esa caja de 100 (`v' = (v − OFF) / S`), así la escala que ya pone el juego la devuelve a su tamaño real **sin tocar ninguna escala ni posición de los Blueprints**. Cada una lleva como colisión `UCX_` **la primitiva de antes** (cilindro o cubo de 100), así se choca igual que antes. Tabla `T` (S y OFF por pieza) dentro del script.
  - **Unreal:** 12 mallas en **`/Game/Paraguas/Meshes/City/Props/`** (`SM_Bin`, `SM_Mailbox`, `SM_Tree_Trunk/Canopy/Stump`, `SM_Sign_Pole/Plate`, `SM_Base`, `SM_Manhole`, `SM_ManholeCover`, `SM_Debris_Box/Bucket`). Colisión `UCX_` comprobada (convex de ±50).
    - `BP_CityGenerator`: `StaticMesh` de los ISM `Bins`, `Mailboxes` y `Manholes` (plantilla e instancia de `L_City`), y los seis `SetStaticMesh` de **`SetupFurnitureMeshes`** (árboles, señales, tocones y bases; esa función pisa la malla de los componentes al reconstruir). Los materiales siguen siendo los de antes (`MI_Bin`, `MI_TreeTrunk`…); el aro de la alcantarilla usa `MI_SignPole` provisional.
    - `BP_FlyingDebris.Setup`: los siete `SetStaticMesh` de los tipos 0–6 (caja, cubo, tapa, copa, papelera, buzón, placa). Los voladores usan sus escalas de siempre (papelera y buzón algo más pequeños que en la calle, como antes), salvo el árbol y el poste (ver abajo).
  - Comprobado en el visor del editor (calle, plaza con árboles, alcantarilla con aro) y PIE sin errores nuevos. Los avisos «Divide by zero» de `BP_CityGenerator` ya salían desde las 12:21. **Sin ver aún los voladores en vuelo ni probado por el usuario.** Al importar la tapa salen avisos de tangentes degeneradas (el canto, con UV planas).
- **2026-11-28** — Correcciones del usuario a las piezas de ciudad:
  - **Normales del aro de la alcantarilla al revés:** recalculadas en `City_Props.blend` (`SM_Manhole_Border`), `SM_Manhole` reexportado. La herramienta de importación no sobrescribe: se importó como `SM_Manhole_New`, se apuntaron a ella los ISM `Manholes` (plantilla e instancia de `L_City`), se borró la vieja y se renombró a `SM_Manhole`. El aro vuelve a llevar `MI_SignPole`. Comprobado en el visor.
  - **Árbol volador del tamaño del de la calle** (`BP_FlyingDebris.Setup`, tipo 3): la copa pasa de esfera uniforme `DebrisHugeRadius / 50` a **(3,6; 3,6; 2,88)** y el tronco de (0,35; 0,35; 2,2) a **(0,42; 0,42; 2,64)**, las escalas de la calle. El tronco se coloca a X local 73,333 de la copa (264 cm reales, la distancia de la calle). La esfera de golpe (`DebrisHugeRadius`) no cambia.
  - **Tronco y poste voladores con su malla:** dos `SetStaticMesh` nuevos sobre `DebrisMesh2`, uno en la rama del árbol (`SM_Tree_Trunk`) y otro en la de la señal (`SM_Sign_Pole`), tras su `SetMaterial`. El poste volador pasa de alto 2,0 a **2,6** (el de la calle) y se coloca a Z local −210 (105 cm bajo el centro de la placa, como en la calle). La colisión del tronco volador (`PhysicsActor`) usa la `UCX_` cilíndrica de la malla.
  - PIE arranca sin errores nuevos; **sin ver todavía un árbol ni una señal volando** (solo salen con ráfagas fuertes).
- **2026-11-28** — **Medición de rendimiento de `L_City` en partida** (PIE con `StartMode` 2, *Use Less CPU when in Background* desactivado y `BP_DebugConsole` temporal, todo devuelto a como estaba; `stat dumpframe` ×3 y `ProfileGPU`; visor del editor a 1290 × 928 con TSR desde 1158 × 834):
  - **Fotograma: ~31 ms (~32 FPS), limitado por el hilo de juego.** Las tres muestras dan lo mismo.
  - **Hilo de juego:** `TG_PrePhysics` ~23 ms, de ellos **~18 ms en animar a los Workers** (120 `SkeletalMeshComponent`: 60 cuerpos `SK_Worker_Body_Wide/Flared` con `ABP_Human` y sus cabezas). La cabeza ya sigue al cuerpo (*leader pose*); el coste es el `ABP_Human` de cada cuerpo, unos 0,3 ms cada uno, en el hilo de juego. Los cuerpos están en **`AlwaysTickPose`** (se animan aunque no se vean) y **sin *Update Rate Optimizations***. Movimiento de personajes ~0,8 ms; Slate del editor ~3,5 ms (no existe en el juego empaquetado).
  - **GPU: ~22 ms** (cola gráfica) más ~16 ms en paralelo (cómputo asíncrono). Casi todo es iluminación:
    - **Lumen** ~10 ms (*Screen Probe Gather* 9,6, con trazado por hardware) + escena de Lumen 4,8 + reflejos 1,9;
    - **sombras virtuales** ~5 ms (profundidades 2,4 + proyección del sol 3,0);
    - **TSR** 3,1 ms, niebla volumétrica 1,4 ms.
    - **BasePass** (toda la geometría, hierba incluida) solo **2,7 ms**: la hierba y el kit de edificios no son el problema.
  - **Ojo:** el visor es pequeño; a 1920 × 1080 la parte de GPU que depende de la resolución crecerá (Lumen, sombras, TSR), probablemente por encima de 30 ms.
  - **Propuestas (sin aplicar, pendientes del usuario):**
    - **Peatones:** hecho, ver la entrada siguiente.
    - **GPU:** comparado en la entrada «Opciones de GPU» de más abajo.
- **2026-11-28** — **Optimización de la animación de los peatones** (lo previsto en §12.7; pedido por el usuario tras la medición):
  - `BP_Pedestrian`: el cuerpo (`CharacterMesh0`, plantilla de la CDO) y la cabeza (`HeadSK`) pasan a **`VisibilityBasedAnimTickOption` = *Only Tick Pose When Rendered*** (antes *Always Tick Pose* y *Always Tick Pose And Refresh Bones*) con **`bEnableUpdateRateOptimizations`**. Los peatones inactivos ya se escondían (`ApplyActiveState`), pero su malla se seguía animando; ahora no. Los lejanos se animan con menos frecuencia (URO).
  - **Medido después** (mismo método, 3 muestras):
    - animación de los 120 componentes: 18 ms → **3,3–3,9 ms**;
    - `TG_PrePhysics`: 23 → **8,5 ms**;
    - hilo de juego: **31 → 18 ms** (~55 FPS en el editor).
    - El `ProfileGPU` de esta vez da 11,7 ms de GPU (24,4 antes), pero es una sola muestra: no se toma como mejora segura hasta medirla con calma.
  - **A comprobar por el usuario:** que los peatones lejanos no se vean a saltos por el URO y que nadie se quede congelado al entrar en pantalla.
- **2026-11-28** — **Opciones de GPU comparadas** (sin aplicar nada; decisión del usuario):
  - **Método fiable:** PIE con `StartMode` 2 y la partida casi congelada con `slomo 0.0001`, para que la vista no cambie. Mediana de 3 `ProfileGPU` (con `r.ProfileGPU.ShowUI 0`) por configuración y una `HighResShot 1` de cada una (`Saved/Screenshots/WindowsEditor/HighresScreenshot00022–29`). La configuración actual al principio y al final da lo mismo (29,3 y 29,9 ms).
  - **Descartado:**
    - con el jugador moviéndose, cada medida sale en una vista distinta;
    - en *Simulate* la ciudad se genera alrededor de la cámara del editor y la deja dentro de un edificio;
    - con `pause`, `BP_DebugConsole` deja de recibir tick. Se le puso `bTickEvenWhenPaused` en la clase, pero los actores ya colocados no lo heredan.
  - **Resultados** (tiempo de GPU del fotograma, visor de 1290 × 928):
    - actual (Lumen por hardware, calidad épica, sombras virtuales, TSR épico): **29,3–29,9 ms**;
    - Lumen por software: 30,2 (no mejora);
    - Lumen en calidad alta (`sg.GlobalIlluminationQuality`/`sg.ReflectionQuality` 2): **25,0**;
    - sombras en cascada (`r.Shadow.Virtual.Enable 0`): 27,6;
    - Lumen alta + cascada: **22,8**;
    - TSR en calidad alta (`sg.AntiAliasingQuality 2`): 27,6;
    - **las tres juntas: 21,5 ms (−8 ms, −27 %)**.
  - **Aspecto:** la captura con las tres juntas es casi igual que la actual. Las sombras en cascada marcan algo más la sombra de Ito y de la señal.
  - **Sin Lumen** (`r.DynamicGlobalIlluminationMethod 0`) **no sirve**: todo lo que está a la sombra se queda casi negro, porque la escena no tiene otra luz ambiental.
  - **Para aplicarlo:**
    - en Project Settings: *Shadow Map Method* = *Shadow Maps* (`r.Shadow.Virtual.Enable 0`);
    - escalabilidad por defecto del juego: GI, reflejos y antialiasing en «alto» (2), en `DefaultScalability.ini` o en los ajustes de usuario por defecto;
    - y medir de nuevo a 1920 × 1080.
- **2026-11-28** — **Rebajas de GPU aplicadas** (aprobadas por el usuario):
  - **Sombras en cascada:** Project Settings > Rendering > *Shadow Map Method* = *Shadow Maps* (`r.Shadow.Virtual.Enable=0` en `DefaultEngine.ini`).
  - **Lumen y TSR en «alto»:** nuevo `Config/DefaultGameUserSettings.ini` con `[ScalabilityGroups]`: `sg.GlobalIlluminationQuality=2`, `sg.ReflectionQuality=2`, `sg.AntiAliasingQuality=2`; el resto de grupos, en épico (3).
  - **Tras reiniciar el editor:** `r.Shadow.Virtual.Enable` = 0, pero los `sg.*` seguían en 3, porque el editor y PIE usan su propia escalabilidad (configuración `EditorSettings`). Se añadió `Config/DefaultEditorSettings.ini`, pero no funcionó; ver la corrección del 2026-11-29 (`DefaultScalability.ini`).
  - **Medido después** (PIE congelado con `slomo`, partida en marcha, reloj a 4:43): **GPU 15,1–15,6 ms** en dos pasadas; hilo de juego 16,6 ms (tope de 60 FPS del editor). Antes, 29,3–29,9 ms de GPU. **Ojo:** tras el reinicio la ruta salió distinta (897 m a la meta frente a 587), así que la vista no es la misma y la comparación es aproximada.
  - **Visto de paso:** una copa de árbol (la nueva, de 422 de alto) tapa a Ito entero; los árboles no se desvanecen como los edificios.
  - **Pendiente:** comprobar al siguiente arranque que el editor lee `DefaultEditorSettings.ini` (`sg.*` = 2 sin tocar nada) y medir a 1920 × 1080.

- **2026-11-29** — **H26 propuesto** (pedido por el usuario): hito de postproceso y gradación de color. Recoge el LUT de H25 (tachado allí). Sin cambios en el proyecto.
- **2026-11-29** — **Escalabilidad del editor corregida:** al reiniciar el editor, los `sg.*` volvían a 3: el editor aplica al arrancar el nivel épico de cada grupo y no lee ni `DefaultGameUserSettings.ini` ni `DefaultEditorSettings.ini` (este último se borra). Solución: **`Config/DefaultScalability.ini`** redefine las secciones `[AntiAliasingQuality@3]`, `[GlobalIlluminationQuality@3]` y `[ReflectionQuality@3]` con las variables del nivel alto (`@2`) del `BaseScalability.ini` de UE 5.8. Así el nivel épico se comporta como el alto en el editor, en PIE y en el juego empaquetado. `DefaultGameUserSettings.ini` se queda (en el juego pide el nivel 2, que es lo mismo). **Se comprueba al próximo arranque del editor** (en esta sesión se pusieron a 2 por consola).
- **2026-11-29** — **Desvanecido de las copas de los árboles** (pedido por el usuario: una copa tapaba a Ito entero):
  - **Material nuevo `/Game/Paraguas/LookTest/M_LT_PropFade`** (copia de `M_LT_Prop`, *Masked*, clip 0,333) e instancia **`/Game/Paraguas/Materials/MI_TreeCanopy`** (copia de `MI_DebrisHuge`, mismo verde). El árbol que vuela sigue con `MI_DebrisHuge`, sin desvanecido.
  - **Cómo funciona:** un nodo Custom traza la línea de la cámara (`CameraPositionWS`) a Ito (`MPC_Wind.PlayerPos` + `FadeLift` 90 cm). Cada píxel de copa a menos de `FadeRadius` (220) + `FadeSoft` (80) de esa línea, y por delante de Ito, baja a `FadedOpacity` (0,08). Lo dibuja con el mismo punteado de semitono que los edificios (`DotSize` 5). Un *ShadowReplace* mantiene la sombra entera. `FadedOpacity` y `DotSize` son parámetros propios con los valores de `MPC_Buildings`, porque un material solo puede usar dos colecciones (ya usa `MPC_LT_Ground` y `MPC_Wind`). Todo es material: sin Blueprint ni datos por instancia.
  - `BP_CityGenerator.SetupFurnitureMeshes`: el `SetMaterial` de `TreeCanopies` pasa a `MI_TreeCanopy` (y el material del componente, en la plantilla y en la instancia de `L_City`).
  - **Comprobado en PIE** (Ito colocado delante de un árbol): la copa se desvanece y se ve a Ito con su paraguas; sin el desvanecido, la copa lo tapa entero. **Ojo para pruebas:** mover al jugador editando su componente desde la herramienta vuelve a ejecutar su *construction script* y deja `WindManager` a None (errores en bucle); es cosa de la prueba, no del juego.
  - **Sin medir:** el coste en GPU de pasar las copas a *Masked*. **Pendiente del usuario:** verlo jugando y ajustar el radio (en `MI_TreeCanopy`, grupo *Fade*).
- **2026-11-29** — **Colores del mobiliario y los voladores (D108)**, con los colores que da el usuario:
  - **Blender** (`City_Props.blend`): el usuario separa zonas con materiales `M_Prop_<Objeto>_<Zona>`. El agente completa:
    - materiales propios para las piezas de un solo color (`M_Prop_Base`, `M_Prop_Tree_Copa/Tronco/Tocon`);
    - asigna las caras que se habían quedado en `M_Props` (cubo, placa y poste);
    - en el buzón: la cara de abajo a piedra y 8 caras del interior de la ranura a metal;
    - quita ranuras vacías y unifica el prefijo `M_Prop_`.

    Reexportadas las 12 piezas (`export_props` y `export_props_game`).
  - **Reimportación sin romper referencias:** cada malla se importa como `_New`, se repuntan los ISM (plantilla e instancia de `L_City`) y los `SetStaticMesh` de `SetupFurnitureMeshes` y `BP_FlyingDebris.Setup`, se comprueba que la vieja no tiene referenciadores (hubo que volver a guardar `BP_FlyingDebris` para que se actualizara el registro), se borra la vieja y se renombra la nueva.
  - **Materiales:**
    - **`M_LT_PropVar`:** copia de `M_LT_Prop` en la que `Color` se sustituye por un Custom `PickColor` que elige entre `ColorA–D` con `PerInstanceRandom` y los cortes `VarT1–3`.
    - **`M_LT_PropFade`** (copas): recibe el mismo selector.
    - **Fuera del ISM** (los voladores), `PerInstanceRandom` vale 0, así que sale `ColorA`.
  - **Instancias** en **`/Game/Paraguas/Materials/Props/`** (color en sRGB):
    - papelera: `MI_Prop_Bin_Outside` `#5F8A86`, `MI_Prop_Bin_Inside` `#A56E70`;
    - buzón:
      - `MI_Prop_Mailbox_Painted` (variantes a tercios: naranja `#D07A38`, rojo rosado `#C45A66`, verde `#6F9A55`);
      - `MI_Prop_Mailbox_Metal` `#6E7D9A`;
      - `MI_Prop_Mailbox_Stone` (`GroundA` × 1,4);
    - tronco y tocón: `MI_Prop_Tree_Tronco` `#776A84`;
    - señal: `MI_Prop_Sign_Placa` `#C45E6A`; poste y base: `MI_Prop_VerdeGris` `#7D8C77`;
    - caja: `MI_Prop_Caja` `#9A6234` y `MI_Prop_Caja_Tape` (mismo color, `Wetness` 1, `TexAmt` 0,35: brillante y más liso);
    - cubo: `MI_Prop_Bucket` `#6A6E9C`;
    - aro: `MI_Prop_Manhole_Border` (variantes `TileA`/`TileB` × 1,3, mitad y mitad);
    - **`MI_TreeCanopy`:** los cuatro tonos de punta de `M_Grass` × 2,2 (oliva, gris, amarillento, naranja), con los cortes de la hierba (0,5 / 0,72 / 0,84).
  - **Asignación:**
    - cada zona en su ranura de la malla;
    - sin `OverrideMaterials` en los ISM `Bins` y `Mailboxes`, para que se vean todas las zonas;
    - en `SetupFurnitureMeshes` y `BP_FlyingDebris.Setup`, los `SetMaterial` repuntados (`MI_TreeTrunk` → tronco, `MI_SignPole` → verde grisáceo, `MI_DebrisHeavy` → placa, `MI_DebrisLight` → caja, `MI_DebrisMedium` → cubo, `MI_Bin` → papelera, `MI_Mailbox` → pintura, `MI_DebrisHuge` → `MI_TreeCanopy`).
    - Los MI antiguos quedan sin usar en el mobiliario.
  - **Comprobado en el visor:** buzones de tres colores, papeleras de dos, señal, copas oliva y naranja, y el aro con los tonos de los adoquines. **Sin ver aún en partida ni volando.**
  - **De paso, `DefaultScalability.ini` comprobado tras el reinicio:** con `sg.*` = 3 se aplican las variables del nivel alto (`r.Lumen.ScreenProbeGather.DownsampleFactor` 32, atlas 3584, `r.TSR.History.ScreenPercentage` 100).
- **2026-11-29** — **Árbol en color plano con *boiling*** (pedido por el usuario, como la ropa de Ito; cambia la copa y el tronco de D108):
  - **`/Game/Paraguas/LookTest/M_LT_BoilFlatTree`:** copia de `M_LT_BoilFlat` (*unlit*, pinceladas `T_Paint_Stroke_Mask` que saltan a `FPS`, temblor de vértices por celdas), con estos cambios:
    - marcada para ISM y *Masked*;
    - `MeshScale` multiplica las dos posiciones locales: las mallas están normalizadas, y así pinceladas y celdas salen a tamaño real;
    - `Color` sale del selector de variantes (`ColorA–D`, `VarT1–3`, `PerInstanceRandom`) y `Dark` = color × `DarkMul` (0,45);
    - el desvanecido de las copas (`MPC_Wind.PlayerPos`, punteado, *ShadowReplace*);
    - `JitterCell` (tamaño de celda del temblor, antes 4 cm fijo) sacado a parámetro, en el grupo *Deformacion* junto a `Jitter` y `FPS`.
  - **Instancias:**
    - `MI_TreeCanopy`: tonos de la hierba × 2,2 × 0,085, el factor de la ropa de Ito, porque es *unlit*; `MeshScale` (3,6; 3,6; 2,88);
    - `MI_Prop_Tree_Tronco`: `#776A84` × 0,085, `MeshScale` (0,42; 0,42; 2,64);
    - nueva **`MI_Prop_Tree_Tocon`**: mismo color, `MeshScale` (0,45; 0,45; 0,5). Va en la ranura de `SM_Tree_Stump` y en el `SetMaterial` de `Stumps` en `SetupFurnitureMeshes`.
  - El árbol sigue proyectando sombra en el suelo (solo deja de recibir luz y sombreado).
  - **Visto en el visor:** copas planas con pinceladas, en oliva, naranja y gris verdoso. El tronco sale en gris violeta claro. **El usuario va a ajustar la deformación de la copa** en `MI_TreeCanopy` (*Deformacion*: `Jitter`, `JitterCell`, `FPS`).
- **2026-11-29** — **Variación de color dentro de cada árbol** (pedido por el usuario: «se ve raro que sea todo el mismo color»). En el Custom de color de `M_LT_BoilFlatTree`, grupo *Color*:
  - **Degradado de sombra plana:** se oscurece hacia abajo según la altura local real. `GradBottom` (0,45: multiplicador abajo), `GradHeight` (211 en la copa: media altura) y `GradPow` (1).
  - **Manchas:** un ruido suave fijo (`PatchScale` 70 cm) lleva unas zonas hacia `PatchTint` (1,35; 1,2; 0,7: cálido y claro) y otras hacia `PatchTint2` (0,7; 0,82; 1,0: frío y oscuro). `PatchAmt` 0,8 y `PatchBright` 0,18 (brillo, ±). Las manchas no hierven; las pinceladas siguen encima.
  - **Tronco** (`GradHeight` 132) **y tocón** (25): `GradBottom` 0,7, `PatchAmt` 0,25, `PatchScale` 60.
  - **Visto en el visor:** copas con zonas claras y oscuras y la parte baja más oscura. Los parámetros se ajustan en `MI_TreeCanopy` y en las instancias del tronco y el tocón.
- **2026-11-29** — **H26 empezado: inventario de postproceso y exposición fija** (detalle en H26):
  - **Inventario:** en `L_City` solo está `PP_Look`. Sus overrides son saturación, sombras violeta, viñeta, grano y el contorno de los portadores. El resto viene del proyecto: autoexposición por histograma, *Bloom* y *Local Exposure* activos; *Motion Blur* y *Lens Flares* desactivados.
  - **Exposición fija:** `PP_Look` con Min = Max = −3,3 EV100 (lo que medía la autoexposición). La imagen queda igual y ya no se adapta al pasar por zonas claras u oscuras.
  - **Método:** PIE con `StartMode` 2, `BP_DebugConsole` temporal, `slomo 0.0001`, `show VisualizeHDR` y captura del editor. Todo devuelto a como estaba (`StartMode` 0, consola quitada). Guardados `L_City` y `BP_GI_Paraguas`.
  - **Siguiente:** sesión guiada de ajustes con capturas antes/después; el usuario elige.
- **2026-11-29** — **H26: sesión guiada de postproceso** (valores en H26). Con PIE congelado se probaron variantes en la copia de PIE de `PP_Look` y el usuario eligió: tinte magenta +0,15, saturación 1,1, luces cálidas, *bloom* solo en lo muy brillante (4, umbral 1), viñeta 0,45, grano 0,6 y efecto maqueta (f/0,85, foco a 1000, sensor 200; coste ~0,33 ms de GPU). Aplicado en `PP_Look`; `StartMode` devuelto a 0, consola temporal quitada, guardados `L_City` y `BP_GI_Paraguas`. **Sin ver jugando** ni con los menús de H23. *(Después: el usuario lo probó jugando y le dio el visto bueno.)*
- **2026-11-29** — **H26: LUT preparado para el usuario.** `ArtSource/LUT/LUT_Captura.png` (la captura del look aprobado, `H26_DOF_elegido`, con la tira LUT neutra de 256 × 16 abajo a la derecha) y `LUT_Neutro.png`. Generadas con un script de Python sin dependencias. Siguiente: el usuario retoca la captura y exporta la tira; el agente la importa como `T_LUT_Look`.
- **2026-11-29** — **H26: LUT del usuario en el juego.** `T_LUT_Look` importado desde `LUT_Ajustado.png` (ajustes de LUT del motor) y puesto en `PP_Look` a intensidad 1,0, elegida por el usuario con capturas a 0, 0,5 y 1 (`H26_LUT_*`). Comprobado numéricamente que Unreal aplica la tira igual que el retoque (error medio 1,7/255). `StartMode` devuelto a 0, consola temporal quitada, guardados `L_City`, `BP_GI_Paraguas` y `T_LUT_Look`.
- **2026-11-29** — **H26: filtro de lienzo probado y descartado** (opcional; detalle en H26). Con el relieve de los cuadros sobre la pantalla el cambio era muy pequeño (6–9/255) y las baldosas lo tapaban; el usuario apenas lo notaba. `M_PP_Canvas` y `MI_PP_Canvas` borrados, sin referencias. `PP_Look` sin cambios.
- **2026-11-29** — **H26: comprobación final** (detalle en H26). El look completo cuesta ~0,5 ms de GPU (7,2–7,3 frente a 6,7 ms). Lo jugable se lee bien. Visto: el desenfoque deja muy borroso lo que está muy cerca de la cámara (fachadas junto a Ito y copas altas); pendiente de decisión del usuario. Menús sin capturar, por limitación de la herramienta. Todo devuelto a como estaba (`StartMode` 0, consola quitada, `PP_Look` activo) y guardado.
- **2026-11-29** — **H26: desenfoque cercano limitado** (pedido por el usuario): `r.DOF.Kernel.MaxForegroundRadius=0.012` en `DefaultScalability.ini` (épico y cine; antes 0,025). En esta sesión del editor ya está aplicado por consola; desde el próximo arranque lo lee del ini. Sin captura que lo demuestre: en las pruebas no había nada pegado a la cámara. **El usuario lo probó jugando: «está genial».**
- **2026-11-29** — **Copas todas del mismo color tras los ajustes del usuario:** el material estaba bien. Al ajustar `MI_TreeCanopy`, los cortes `VarT1–3` habían quedado por encima de 1 (1,02 / 1,17 / 1,37), y como `PerInstanceRandom` va de 0 a 1, todas las copas caían en `ColorA`. Devueltos a 0,5 / 0,72 / 0,84; el resto de ajustes del usuario se conservan (`DarkMul` 0,65, `GradHeight` 71, `GradPow` 2,56, `PatchAmt` 0,58, `PatchScale` 40, `FPS` 2, `Jitter` 20, `JitterCell` 0,5, `Contrast` 1,47, `TexScale` 188 y los dos `PatchTint`). **Regla:** los `VarT` son cortes entre 0 y 1, en orden creciente; si `VarT1` ≥ 1, solo se ve `ColorA`.
- **2026-11-29** — **Borde deshilachado en las copas** (pedido por el usuario: que el borde no parezca tan sólido). En `M_LT_BoilFlatTree`, Custom `EdgeFade`, grupo *Borde*; se multiplica con el desvanecido antes del punteado (`DotSize`):
  - **Borde de la silueta:** 1 − |N·V|. La normal mezcla la del vértice con una normal de elipsoide calculada desde el centro de la instancia (`EdgeSphere` 0,7, `EdgeExtent` 180 × 180 × 210), así la copa, que es *low poly*, no se ve a facetas.
  - Se rompe con ruido (`EdgeNoise` 0,35, `EdgeNoiseScale` 35 cm) que hierve con el `FPS` del material (`EdgeBoil` 1; con 0 queda quieto).
  - `EdgeWidth` 0,45 (ancho de la franja) y `EdgeAmt` 1 (0 lo apaga). El tronco y el tocón llevan `EdgeAmt` 0.
  - **Coste:** unas pocas operaciones por píxel sobre un material que ya era *Masked*; sin geometría ni pasadas nuevas. Sin medir.
  - **Visto en el visor:** contorno punteado e irregular en las copas y tronco sólido. Sin ver en movimiento.
- **2026-11-29** — **Marcador de meta, puerta de meta y pared del borde (D109–D111)** (pedido por el usuario; sesión de Olmo con su copia al día con el commit `b57cba1` de Jero):
  - **Por qué el reloj «tenía en cuenta el borde»:** `GoalDistanceMin/Max` estaban a 500 000 (5 km) y el mapa mide 1 178 m (38 manzanas × 3 100). `RandomStreetPoint` sumaba 5 km en una dirección al azar y `WrapPoint` lo devolvía al mapa dando vueltas, así que la meta salía en un sitio casi al azar (680–883 m en las pruebas) y a veces **fuera del mapa** (hasta 3,5 km, en el caso de emergencia de 80 intentos). El HUD (`GoalPos`, `DrawClockAt`) ya medía en línea recta; el fallo era la colocación.
  - **`PlaceGoal`:** nueva condición `InRange(Float)(Distance2D(candidato, SafeA), GoalDistanceMin, GoalDistanceMax)` en el AND que acepta la fachada, para no aceptar metas que den la vuelta por el borde. Intentos de 80 a 200. Probado en 8 partidas: 750–845 m, todas colocadas (hasta 40 intentos).
  - **`DA_GameTuning`:** `GoalDistanceMin/Max` 75 000 / 85 000 y `TimeLimit` 300 → 210 s (provisional, D109; recta a 5 m/s = 160 s).
  - **Mapa grande descartado por ahora:** con `Blocks` 78 (2,4 km) el script de construcción de `BP_CityGenerator` pasa el límite de 1 000 000 de pasos de Blueprint y deja la ciudad a medias. Subir `MaximumLoopIterationCount` no se aplica sin reiniciar el editor; se volvió a 38 y `DefaultEngine.ini` quedó como estaba. Para un mapa grande hay que generar por manzanas cercanas (ver D109).
  - **Puerta de meta (D110):** en `BP_Goal`, componentes nuevos `DoorMesh` (`SM_Bld_Ground_Door`, yaw −90, sin colisión, *Render CustomDepth* con stencil 10 = contorno de `M_PickupOutline`; ranura `M_Bld_Window` con `M_GoalGlow`), `DoorLight` (luz puntual cálida, 8 000, radio 700, sin sombras, a 120 delante y 160 de alto) y `DoorSparkles` (`VFX/NS_GoalSparkles`). `GoalPole` y `GoalPad` ocultos en el juego. La copia de `BP_Goal` del nivel no recogía los valores nuevos: se sustituyó por una nueva (`BP_Goal_C_1`).
    - **`M_GoalGlow`** (unlit) y **`M_GoalSparkle`** (unlit aditivo, estrella de cuatro puntas, `bUsedWithNiagaraSprites`): el mismo Custom de color que `M_PickupOutline` (ColorA/B/C, `FPS` 12, con `Time`), `Intensity` 1,6 y 2.
    - **`NS_GoalSparkles`:** plantilla *HangingParticulates*; 40/s, vida 0,6–1,4 s, tamaño 28–50, caja 240 × 140 × 300 centrada, viento hacia arriba (0, 0, 80). Hecho por herramientas: si da guerra en el editor de Niagara, abrirlo y guardarlo una vez (§9, 2026-11-27).
    - **Hueco en el kit:** función nueva **`KitGoalSlot(X, Y, Z)`** en `BP_CityGenerator`, llamada al principio de `KitAddPiece`: si la pieza está en planta baja (Z < 150), a menos de 100 de `GoalLoc` a lo largo de la fachada y a menos de 150 en la normal, **no se pone** y la meta se mueve al sitio de esa pieza (`SetActorLocation`). Así la puerta ocupa un módulo del kit. Probado: la meta se movió 35 cm y la puerta queda alineada con las ventanas de la fachada.
  - **Pared del borde (D111):** `BP_GM_Paraguas` ya no envuelve al jugador (la rama de su *Tick* que lo teletransporta tiene `Condition` = false; el resto del código sigue ahí). `BorderWalls`: colisión `BlockAll`, sin sombras, material nuevo **`M_BorderGlow`** (unlit aditivo, a dos caras; mismo ciclo de colores, brillo más fuerte abajo y franjas que suben a 12 fps: `Intensity` 0,45, `Bands` 30, `Speed` 0,6). `BorderWallThickness` 10 → 100 y **`BorderWallHeight` 400 → 5 000** (pedido por el usuario: que salga de cámara). Probado: el prota se para en x = 58 816 contra el borde de 58 900 y no reaparece al otro lado. Los peatones siguen con su `WrapTick`.
  - **Probado con capturas en PIE** (`BP_DebugConsole` con `slomo` y `HighResShot`, prota llevado delante de la meta): puerta en su hueco, interior encendido, contorno y destellos; pared de colores hasta fuera de cámara. **Sin ver en movimiento** ni con el usuario.
  - **Por revisar con el usuario:** el marco de la puerta usa el material de fachada sin el color por edificio del kit (sale amarillo, no del color del edificio); la pared se ve bastante opaca (bajar `Intensity` si molesta); `TimeLimit` 210 s.
  - **Playtest del usuario (2026-11-29):** «guay». Tras probarlo, el usuario baja la distancia de la meta a **700–800 m** (`GoalDistanceMin/Max` 70 000 / 80 000); `TimeLimit` sigue en 210 s.
  - **Notas:** `BP_GI_Paraguas.StartMode` estaba a **2** en el commit de Jero (arranca directo en la secuencia de inicio, sin título ni menú); **devuelto a 0 el 2026-11-29** a petición del usuario. En `L_City` hay un `BP_DebugConsole_C_0` colocado, también del commit anterior.
- **2026-11-29** — **Reloj de meta y cursor con los dibujos nuevos del usuario (D112):**
  - **Hojas:** `ArtSource/Paintings/Reference/UI/UI_ClockCursor_Line_F1–F3.png` (líneas, 3 frames) y `UI_ClockCursor_Fill.png` (fondos de color y blanco), A4 a 2480 × 3508 con **fondo transparente**.
  - **Recorte:** `ArtSource/Paintings/Tools/ui_clock_cursor.ps1` (PowerShell + C#, sin Blender ni Python: en este equipo no hay ninguno de los dos). Pone cada frame de líneas encima del fondo y saca en `ArtSource/Export/UI`:
    - `T_UI_ClockFace` (tira de 3 × 256): aro y esfera, centrada.
    - `T_UI_ClockHandShort` / `T_UI_ClockHandLong` (tiras de 3): cada aguja en un cuadro centrado en su punto de giro, apuntando arriba, a la misma escala que la esfera (lado = 0,566 y 0,8054 del reloj).
    - `T_UI_ClockPointer` (tira de 3 × 640): el triángulo girado para apuntar a +X en un cuadro 2,5 veces el reloj y centrado en él, como pide `DrawClockAt`.
    - `T_UI_ClockStatic` (256): esfera con las dos agujas a las 12, para el reloj de los finales.
    - `T_UI_Hand` y `T_UI_HandClick` (112 × 128): la mano (frame 1) y la mano pulsando (frame 2, el que tiene rayitas), alineadas por la punta del dedo.
    - Importadas en `/Game/Paraguas/UI/Textures` con los ajustes de UI (`TC_EditorIcon`, sin mipmaps, grupo UI). Las antiguas (`T_UI_GoalClock`, `T_UI_GoalPointer`, `T_UI_GoalArrow`, `T_UI_Cursor_*`) siguen en el proyecto pero ya no se usan, salvo nodos muertos de `DrawGoalMarker`/`DrawClockAt`.
  - **`BP_HUD_Paraguas.DrawClockAt`:** la flecha y la esfera usan las texturas nuevas con `TextureUWidth` 1/3 y `TextureU` = frame de hervido (`floor(RealTime × 6) mod 3 / 3`, como `MPC_UI.BoilFPS` 6). Tras la esfera dibuja la aguja corta (ángulo = segundos que quedan × 0,5°) y la larga ((segundos mod 60) × 6°), con los segundos redondeados hacia abajo (avanza a saltos de un segundo) y sumando `Rot` (vibración del reloj). El tiempo sale de `GameModeRef.RemainingTime`. Sirve también para el reloj grande de la secuencia de inicio.
  - **Cursor:** `WBP_CursorHand` con `T_UI_Hand`/`T_UI_HandClick` a 56 × 64. **Unreal dibuja el cursor por software centrado en el ratón** (con su tamaño deseado), así que el widget lleva un `Spacer` «Size» de 112 × 128 en (0, 0) y las dos imágenes en (38, 4): la punta del dedo queda en el centro (56, 64) = el punto de clic. Para afinarlo a ojo se mueven `Img` y `Click` a la vez (antes, con posiciones negativas y sin tamaño fijo, la mano salía muy desplazada del punto de clic); al pulsar se oculta la mano normal (`Img` pasa a variable) y se ve la pulsada. En `WBP_Menu`, el `Select` del cursor de partida usa `CurHand` en vez de `CurArrow`: **la mano es el cursor en menús y en partida**. `EndClock` usa `T_UI_ClockStatic`.
  - **Probado en PIE** (captura): esfera, agujas (3:26 → corta casi en el 3, larga en el 5) y triángulo apuntando a la meta. **Sin ver:** el cursor (no sale en las capturas), el hervido en movimiento, la secuencia de inicio y los finales.
- **2026-11-29** — **H24: sonidos placeholder conectados y música por capas** (pedido por el usuario: «preparar los sonidos y la música para implementarlos del tirón»):
  - **Placeholders:** `ArtSource/Audio/Tools/gen_placeholders.ps1` (PowerShell + C#; en este equipo no hay Python) genera 44 WAV de 48 kHz en `ArtSource/Audio/Placeholder/` (ruido filtrado, campanas inarmónicas y tonos por familia). Copiados a `Content/Paraguas/Audio` e importados con el aviso del editor. Un asset por sonido con su **nombre definitivo**; lista completa, momentos y formato en **`ArtSource/Audio/LISTA_SONIDOS.md`**. Todos en `SC_SFX` salvo las capas de música (`SC_Music`). Loops: lluvia, aleteo, reloj vibrando y capas. **Límite de voces** con *Override Concurrency* en el propio asset (el MCP no crea Sound Concurrency): gritillos 3, choques 3 por tipo, prota 2, arrancar 2–3, clic 2, slider 1, tic 1, con `StopOldest` y un tiempo mínimo entre repeticiones. **Sin Sound Cues ni MetaSounds:** la variación de tono y volumen la hace el Blueprint (más simple y el compañero solo reimporta WAV).
  - **Función común `BP_GM_Paraguas.PlaySfx(Sound, Location, bAtLocation, VolumeVar, PitchVar, Volume)`:** volumen y tono al azar, baja con la distancia al prota (`SfxHearNear`/`SfxHearFar`) si `bAtLocation`, no suena por debajo de 0,01 y usa `bIsUISound` (se oye en pausa). Cada Blueprint tiene un `Sfx` que hace el *cast* al GameMode y la llama. Los sonidos «condicionales» se apagan con el volumen (0 = no suena), para no meter ramas.
  - **Dónde suena cada uno:** `BP_FlyingDebris.HitSfx` (al principio de `HandleHit`; sonido por `Kind` en la lista `HitSounds`, el 8.º = golpe a peatón; volumen por velocidad; espera `DebrisSfxCooldown`); `BP_PlayerCharacter`: `PlayerHitSfx` (`ApplyPush`), `PickupSfx(Type)` (en las 5 ramas de `TryPickup` que de verdad cogen el power-up; lista `PickupSounds` por tipo 1–5), `ShiftStartSfx`/`ShiftEndSfx` (cerrar/abrir paraguas + tiempo bala), `PowerupEndSfx` (`EndLight`), `InitAudio` (BeginPlay: crea los loops de aleteo y lluvia) y `AmbientAudio` (en `UpdateWindAudio`: aleteo con el volumen del viento); `UsePush` usa `SFX_PushBlast` en vez de `SFX_WindGust`. `BP_Pedestrian.ScreamSfx(bAlways)` en `ApplyPush` y `StartFall`. `BP_CityGenerator.UprootSfx(Kind, Loc)` en `LaunchFurniture` (lista `UprootSounds`) y `PowerupEndSfx` en `UnfreezeWorld`. `BP_WindManager`: `WarningSfx` (`SpawnWindWarning`, D107) y `GustSfx` (`TriggerGust`, ráfagas de menú). `BP_GM_Paraguas`: `IntroStartSfx` (`StartIntro`: empezar partida + reloj vibrando en `ClockAudio`), `IntroTimerSfx` (`IntroTimerTick`: para el reloj y abre el iris), `AddTimeSfx` → `TimeBonusSfx` a los `PopupDuration` s, `TimerTickSfx` (últimos 10 s; lo llama la música en cada frame) y `PlayerFell` usa `SFX_ManholeFall`. `BP_PC_Paraguas`: `MenuSfx(Action)` (lista `MenuSounds`: clic, atrás en la acción 4, nada en Play porque suena el de empezar), `IrisSfx` (iris + jingle de alcantarilla si `bFell`) y `EndPanelSfx` (victoria o derrota + reloj vibrando). `WBP_Menu`: `SFX_UI_Slider` en los tres sliders. `SFX_WindLoop` y `SFX_WindGust` siguen como estaban.
  - **Música por capas, `BP_MusicManager`** (actor `MusicManager` en `L_City`). Analogía: es una mesa de mezclas con 6 pistas que arrancan a la vez y nunca se paran; el manager solo sube y baja faders. Así no se pueden descuadrar.
    - `Init` (BeginPlay): crea un `AudioComponent` por capa de `MusicLayers` con `SpawnSound2D` (todas en el mismo frame), las deja a 0,001 salvo la base (a 0 exacto Unreal destruye el componente) y apunta el tiempo de inicio. Capas con `VirtualizationMode` = *Play When Silent* y carga *Force Inline*, para que no se reinicien en silencio.
    - `MusicTick` (Tick): reloj de compases con **`GetAudioTimeSeconds`** (es el reloj del audio: no lo ralentiza el tiempo bala y se para con la pausa igual que la música). Cada `MusicChangeEveryBars` compases llama a `Rearrange`. Sin Quartz: el MCP no puede atar sus delegados de forma fiable; con loops de la misma duración exacta no hace falta.
    - `Rearrange`: máximo = `Round(Lerp(MusicLayersMin, N, Clamp(caos / MusicFullChaos)^MusicCurvePower))`; caos 0 en los menús (fase 0) y `MusicEndLayers` en los finales (fase 3); con `MusicDropChance` una menos. Elige qué capas suenan dando a cada una una nota al azar (+1 − `MusicSwapChance` si ya sonaba, +10 a la base) y quedándose con las más altas; cada capa hace `AdjustVolume(MusicFadeTime)` hacia 1 o 0,001.
    - **Pausa:** la música se para con el juego (los componentes no son de UI; el MCP no expone `bIsUISound` en ellos). **Tiempo bala:** no cambia ni el tono ni el reloj. **Reinicio:** se recrea con el nivel y empieza desde la base.
    - **HUD de debug** (`bShowDebug`): `BP_HUD_Paraguas.DrawMusicDebug` escribe debajo de «Caos N» la línea «Musica max N» seguida de un 1 o 0 por capa.
  - **Probado en PIE** (sin oírlo: el agente no tiene audio): sin errores de Blueprint nuevos (solo los «Divide by zero» de `BP_CityGenerator`, que ya salían). En el menú suena solo la base (`Active` 1 0 0 0 0 0) y el reloj avanza (compás 6 a los ~12 s). Con `ChaosOverride` 0,8 y `StartMode` 2 (devueltos a −1 y 0) pasan a sonar las 6 (`Target` 6). **Sin comprobar:** que cada sonido salga en su momento (hay que escucharlo), el mando y la pausa.
  - **Notas para agentes:** el editor está **en español** y el DSL de grafos usa los nombres traducidos (`Utilidades|ControlDeFlujo|Rama`, `Utilidades|Operadores|Multiplicar`, `Variables|Predeterminado|ObtenerX`, `Clase|BPGameTuning|ObtenerX`, `Funcióndellamada|X`; los bool sin la b: `ObtenerFell`). `if`, `select`, `+ - * <` y las continuaciones `(:then …)` del DSL fallan porque generan los nombres en inglés; las macros sí van en inglés (`Utilities|Array|ForEachLoop`). El DSL **no conecta los cables de ejecución**: hay que unirlos a mano (`connect_pins`). Para la salida de un nodo impuro: `(bind (then valor) (Nodo …))`. Los comodines (`Restar`, `Añadir`) no aceptan un literal en A si aún no tienen tipo: usar `MakeLiteralFloat`. `Actor` ya tiene una propiedad `Layers` (la variable salió como `Layers_0`). No hay librería de funciones (el MCP no la crea) ni importador de audio: los WAV se importan copiándolos a `Content` y pulsando *Importar* en el aviso.
  - **Propuestas pendientes de confirmar** (no están en §8): música por capas en vez de un tema en loop; capa base siempre sonando y el resto al azar cada 4 compases sin pasar del máximo; en los menús solo la base; en los finales solo la base; la música se para en pausa; sonidos nuevos de la tabla «Propuestos» de la lista.
- **2026-11-29** — **Fusión de `main` en `h25-ito-tapa` y postproceso de H26 recuperado** (pedido por el usuario): `git merge origin/main` (H24 sonido y meta D109–D112). Conflictos en binarios: `BP_GI_Paraguas` y `L_City` con la versión de `main`, como pidió el usuario; `GDD.md` combinado a mano (texto de `main` + estado de H26). Con eso `PP_Look` volvió a como estaba antes de H26, así que se volvieron a poner por MCP los valores apuntados en H26: exposición −3,3 (Min = Max), tinte +0,15, saturación 1,1, ganancia de luces (1,06; 1; 0,9), *bloom* 4 con umbral 1, viñeta 0,45, grano 0,6, desenfoque f/0,85 a 1000 con sensor 200, aberración 0 y `T_LUT_Look` a intensidad 1. Se mantienen las sombras violeta y `M_PickupOutline`. `BP_GI_Paraguas` ya tenía `StartMode` 0. Guardado `L_City`. **Sin comprobar jugando.** Los cambios sin guardar en git de `BP_CityGenerator`, `BP_Goal` y `MI_TreeCanopy` quedan en `git stash` («copia local antes de fusionar main»). Después el usuario lo probó («todo funciona bien») y la rama se unió a `main` con avance directo.
- **2026-11-29** — **H24: música con los 12 stems del compañero (D113)** (pedido por el usuario):
  - **Stems:** `ArtSource/Audio/Music/` (12 WAV tal como llegaron: 44,1 kHz, 24 bit, estéreo, 33,3913 s = 16 compases a 115 BPM; entre algunos hay 1 muestra de diferencia). Copiados a `Content/Paraguas/Audio/Music/` como `SFX_Music_<NOMBRE>` e importados con el aviso del editor (lo pulsó el usuario: los clics simulados en ese aviso no funcionan). Con bucle, `SC_Music`, *Play When Silent* y *Force Inline*, como las capas de prueba. El aviso también reimportó los 44 WAV de prueba (mismo contenido, ajustes intactos); esos `.uasset` se devolvieron a su versión de git.
  - **`MusicLayers`** (CDO y actor de `L_City`): AMB, KICK_BASS_01, KICK_BASS_02, BONGOS, HHCDO, HHODO, JAMBLOCK, SHAKER, SNARE, TAMBOURINE, TOM, Wurlit. Variables nuevas `ExclusiveA` = 1 y `ExclusiveB` = 2 (categoría *Musica*, editables en el actor; −1 lo desactiva).
  - **`RearrangePre`:** máximo = `Round(Lerp(MusicLayersMin, N − 1, Clamp(caos / MusicFullChaos)^MusicCurvePower))` (N − 1 por la pareja excluyente; en menús caos 0; en finales `MusicEndLayers`). El objetivo ya no es el máximo: `Target = Clamp(Target + RandomInt(−MusicStepMax, MusicStepMax) + push, MusicLayersMin, máximo)`, con `push` = `MusicEarlyPush` antes del 50 % y 0 después.
  - **`RankStep`:** de la pareja excluyente pierde la de nota más baja: suma 100 a su puesto (nunca suena) y no cuenta por delante de las demás, así no quita sitio a otra capa.
  - **Tuning:** `MusicBPM` 115, `MusicFullChaos` 0,5, `MusicLayersMin` 2, `MusicEndLayers` 2; nuevas `MusicStepMax` 2 y `MusicEarlyPush` 1. `MusicDropChance` queda sin uso.
  - **Probado en PIE** (sin oírlo): con caos 0,1, máximo 4 y suenan AMB + 1; con caos 0,6 y un cambio por compás (temporal), objetivo 2→2→3→3→4→2 y siempre suenan exactamente esas, con AMB; forzando 11 suena una sola kick y se alternan entre cambios; en el menú, máximo 2 (AMB + 1). Sin errores en el log. Devueltos `ChaosOverride` −1, `MusicChangeEveryBars` 4 y `StartMode` 0.
  - **Notas para agentes:** el DSL de grafos **sí** acepta `+ - * / < > == and or not select` y encadena la ejecución entre sentencias (la nota anterior estaba desfasada). Las variables con categoría se leen como `Variables|<Categoría>|GetX`. Los nodos puros se evalúan en cada uso: un `RandomIntegerInRange` usado dos veces da dos números (por eso el texto de depuración lee `Target` después de guardarlo). Para cambiar el tamaño de un array de assets con `set_properties`, pasar los elementos como `{"refPath": …}`.
  - **Sin comprobar:** cómo suena (el agente no oye), si la mezcla satura con 11 pistas y si la diferencia de 1 muestra entre stems se nota con el tiempo.
- **2026-11-29** — **H24: música por bloques (D114)** (pedido por el usuario; sustituye a D113). El usuario confirma: duraciones distintas en compases, azar sin repetir, reinicio en el bloque 1, sin capas ni caos.
  - **Bloques:** `ArtSource/Audio/Music/BLOQUE0–7.wav` (del músico: 44,1 kHz, 24 bit, estéreo, 115 BPM; el 0 dura 8 compases (736 279 muestras) y del 1 al 7, 16 (1 472 556–557)). Copiados a `Content/Paraguas/Audio/Music/SFX_Music_Block0–7` e importados con el aviso del editor (aquí el clic + barra espaciadora en el aviso sí funcionó). `SC_Music`, **sin loop**, *Force Inline*. El aviso reimportó también los 12 stems (mismo contenido); esos `.uasset` no entran en el commit.
  - **`BP_MusicManager` rehecho** (se borran todas las funciones y variables de capas, también `ExclusiveA/B`). Analogía: un DJ con un metrónomo: cuando falta medio compás para que acabe el disco, deja el siguiente preparado para que entre justo en el siguiente compás.
    - `InitMusic` (BeginPlay): crea el reloj **Quartz** «Music» (4/4 con `MusicBeatsPerBar`, `MusicBPM`) y lo arranca. `FirstBlock` = 1 si `BP_GI_Paraguas.StartMode` = 2 (reinicio), si no 0. Estado inicial: bloque −1 de 1 compás (silencio), así el primer bloque entra en el compás 1 (~2 s de silencio al cargar).
    - `ReadPos`: posición en compases a partir de `GetCurrentClockTimestamp` (compás + (pulso − 1 + fracción) / pulsos).
    - `MusicTick` (Tick, también en pausa): `PauseCheck` → `ReadPos` → `TimerTickSfx` → si queda ≤ medio compás para el final y no hay nada programado, `ScheduleNext`; si se llega al final, `Advance`.
    - `ScheduleNext`: siguiente = `FirstBlock` si no ha sonado nada; desde el 0, 0 mientras el GameMode está en fase 0 (menús) y 1 después; desde el 1 o más, al azar entre 2 y el último sin repetir el actual. `CreateSound2D` + **`PlayQuantized`** en el siguiente compás (`Bar` × 1, relativo al compás).
    - `Advance`: suma la duración (`MusicBlockBars` del tuning, por bloque) y pasa al bloque programado.
    - `PauseCheck`: con el juego en pausa para el reloj Quartz (`PauseClock`) y lo reanuda al salir (la música se para en pausa, como antes).
    - Debug: «Musica bloque N» en el HUD con `bShowDebug`.
  - **Tuning:** nueva `MusicBlockBars` (8, 16, 16, 16, 16, 16, 16, 16); borradas las 10 variables de capas. Lista `MusicBlocks` en el CDO y en el actor de `L_City`.
  - Borradas las capas de prueba `SFX_Music_Layer1–6` y, a petición del usuario, los 12 stems de D113 (sin referencias; los originales quedan en `ArtSource/Audio/Music/`). **Nota para agentes:** `AssetTools.delete` solo borra el paquete en memoria («Force Deleting») y deja el `.uasset` en disco, así que al reiniciar el editor vuelve a aparecer; hay que borrar también el archivo.
  - **Probado en PIE** (sin oírlo): en el menú, bloque 0 del compás 1 al 9 y vuelta a empezar; con `StartMode` 2 (devuelto a 0), bloque 1 del compás 1 al 17 y luego el 2 (al azar). Sin errores de Blueprint. **Sin comprobar:** el paso del 0 al 1 al pulsar Play (el MCP no pulsa botones en el juego), la pausa, y que el encadenado no tenga clic (hay que escucharlo).
  - **Notas para agentes:** en el editor de Olmo (en español) el DSL **no** acepta `+ - * if select` ni encadena la ejecución: ver la nota del 2026-11-29 (placeholders). La clase del reloj es `/Script/AudioMixer.QuartzClockHandle`. Un pin `Name` por referencia (`InClockName`) no admite literal: usar `Utilidades|Nombre|MakeLiteralName`. `Actor` ya tiene `Layers`.
- **2026-11-29** — **H24: efectos del compañero con variantes (D115)**:
  - **Fuentes:** `ArtSource/Audio/SFX/<objeto>/<objeto> N.wav` y `Lluvia.wav`. Copiados a `Content/Paraguas/Audio/SFX/DebrisHit/` (`SFX_DebrisHit_Box_1–4`, `Bucket_1–6` = papelera volando, `Bin_1–6` = papelera estática, `Mailbox_1–6`, `Cover_1–6`, `Sign_1–6`) y `SFX/Wind/` (`SFX_WindGust_1–12` = cambio de viento, `SFX_WindLoop_1–5` = viento), e importados con el aviso del editor. La lluvia se copió encima de `SFX_RainLoop.wav` (reimportado: 306 s, conserva loop y clase). Todos en `SC_SFX`; choques y ráfagas con 2 copias como máximo por variante; vientos de fondo en loop.
  - **Choques (`BP_FlyingDebris`):** `HitSounds` pasa a ser la lista de todas las variantes seguidas (36), con `HitStart` y `HitCount` por tipo (caja, cubo, tapa, árbol, papelera, buzón, señal, peatón). Nueva función `SetHitIdx(K)` (al principio de `HitSfx`) = `HitStart[K]` + entero al azar de 0 a `HitCount[K]` − 1, guardado en `HitIdx`. El tono ya variaba con `SfxPitchVar`. Árbol y peatón siguen con placeholder.
  - **Ráfaga:** en `BP_PlayerCharacter.HandleWindChanged` y `BP_WindManager.GustSfx`, el sonido sale de `GustSounds` (las 12) con un índice al azar; tono 0,9–1,1 en el prota y ±8 % en el menú.
  - **Viento de fondo (`BP_PlayerCharacter`):** el componente `WindAudio` queda sin sonido (se deja para no tocar `UpdateWindAudio`). `InitWind` (al final de `InitAudio`) crea con `CreateSound2D` una pista al azar de `WindTracks` y la funde. `NextWind` (al principio de `HandleWindChanged`): funde la actual a 0 (`FadeOut`, se destruye sola), elige otra sin repetir (`RandTmp` de 0 a N − 2, +1 si ≥ la actual) y la funde de entrada con `WindTrackFade`; tono 0,97–1,03. `WindVol` (al principio de `UpdateWindAudio`) aplica a `CurWind` el mismo volumen que antes (fuerza / `StrengthMax`).
  - Borrados (assets y archivos) los placeholders que ya no usa nada: `SFX_WindLoop`, `SFX_WindGust`, `SFX_DebrisHit_Box`, `_BinMailbox`, `_Cover`, `_Sign`.
  - **Probado en PIE** (con `StartMode` 2, devuelto a 0): la pista de fondo pasa 1 → 0 → 3 → 0 → 3 con los cambios de viento, sin repetir, y su volumen sigue al viento. Sin errores de Blueprint. **Sin oírlo** y sin ver los choques en concreto.
- **2026-11-29** — **Shift Wind: sonido ralentizado con filtro y temblor direccional (D116)**:
  - **`Audio/SCM_SlowMo`** (Sound Mix duplicada de `SCM_Volumes`; el MCP no crea mezclas): sobre `SC_SFX` (y sus hijas) tono ×0,6 y paso bajo a 1200 Hz, entra en 0,15 s y sale en 0,3 s. La música (`SC_Music`) no cambia. `BP_PlayerCharacter.SlowMoMixOn` (`PushSoundMixModifier`, al final de `ShiftStartSfx`) y `SlowMoMixOff` (`PopSoundMixModifier`, al final de `ShiftEndSfx`).
  - **`BP_CameraShake_ShiftGust`** (duplicado de `BP_CameraShake_WindGust`, patrón cambiado a *Wave Oscillator*): solo eje X, 30 uu a 8 Hz desde cero, 0,6 s (entrada 0,02 s, salida 0,4 s). `ShiftShake` (al final de `ShiftEndSfx`) lo lanza con `ClientStartCameraShake` en espacio *UserDefined* con el yaw del prota, que es hacia donde sale la ráfaga de `ShiftRelease`: la cámara se mueve adelante y atrás en esa dirección. Escala `ShiftShakeScale`. Se suma al temblor general de `HandleWindChanged`.
  - **Probado:** compila y PIE sin errores. **Sin probar:** pulsar Shift Wind (el MCP no puede pulsar teclas en el juego), cómo suena y cómo se ve. **El usuario lo prueba: «va bien».**
  - **Música en el tiempo bala (pedido por el usuario, sin romper el ritmo):** `SCM_SlowMo` lleva también `SC_Music` con **solo filtro** (paso bajo a 700 Hz y volumen ×0,85), **sin bajar el tono**: el tono en Unreal cambia la velocidad de reproducción, y el bloque acabaría después del compás en que Quartz pone el siguiente (se solaparían y se descuadraría todo). **Probado por el usuario: «va bien».**
- **2026-11-29** — **Primera build empaquetada** (pedido por el usuario): `Build/Windows/ShiftingWinds.exe` (Win64, *Development*, ~1 GB; `Build/` no va a git).
  - **Comando:** `RunUAT.bat BuildCookRun -project=<uproject> -noP4 -platform=Win64 -clientconfig=Development -build -cook -map=/Game/Paraguas/Maps/L_City -stage -pak -archive -archivedirectory=<proyecto>/Build -utf8output -unattended` (`C:\Program Files\Epic Games\UE_5.8\Engine\Build\BatchFiles\`). Con los shaders ya compilados tarda ~2 min.
  - **Arreglos:**
    1. Los plugins del MCP (`MCPClientToolset`, `AllToolsets`, `ModelContextProtocol`) pasan a `TargetAllowList: Editor` en el `.uproject`. Si no, arrastran `CommonConversation` y el proyecto se trata como C++, que pide el SDK de Windows (en este equipo no hay Visual Studio).
    2. `DefaultGame.ini`: regla de `AssetManagerSettings` para `GameFeatureData` (carpeta `/Game/Unused`, solo editor). Sin ella el cocinado acaba con 2 errores.
  - **Probado:** el ejecutable arranca en ventana, carga `L_City` en 1,1 s y no da errores en su registro (`Build/Windows/ShiftingWinds/Saved/Logs`). Solo salen los «Divide by zero» de `BP_CityGenerator`, que ya existían. **Sin jugar** una partida en la build.
- **2026-11-30** — **Arreglos para la build** (pedidos por el usuario tras probarla):
  - **Teclas 1–5 de power-ups desactivadas:** `BP_PC_Paraguas.bDebugKeys` = false (ya controlaba `DebugKeysTick`). Para usarlas en el editor, ponerlo a true en el Blueprint (y volver a false antes de la build).
  - **Sin cursor con mando, también en los menús:** en `WBP_Menu` (*Tick*), el `bShowMouseCursor` de los menús, que era siempre true, pasa a ser NO `bGamepad`, como ya hacía en partida. Con mando el ratón (oculto) sigue saltando al botón con foco.
  - **El prota sigue al ratón sin tener que hacer clic:** `bUsingMouse` empezaba en false y solo se activaba al recibir movimiento del ratón (`IA_AimMouse`). Con `SetInputMode_GameOnly` y la captura «al primer clic» (`DefaultInput.ini`), ese movimiento no llega hasta clicar. Nueva función `BP_PlayerCharacter.MouseAtStart` (al principio de `GiveControl`): `bUsingMouse` = NO `BP_PC_Paraguas.bGamepad`. El apuntado usa `ConvertMouseLocationToWorldSpace`, que funciona sin captura.
  - **Probado:** build nueva sin errores. **Probado por el usuario en la build: «todo bien»** (las tres cosas).
- **2026-11-30** — **Sonido: caída por distancia y mezcla por grupos** (pedido por el usuario: los golpes se oían muy cerca y los niveles estaban desbalanceados):
  - **Distancia (`BP_GM_Paraguas.PlaySfx`):** entre el `MapRangeClamped` y el `Lerp` entra un `Power` con `SfxFalloffPower` (2). `SfxHearNear` 500 y `SfxHearFar` 3500: a todo volumen hasta 5 m, ~45 % a 15 m, ~10 % a 25 m y nada a 35 m.
  - **Grupos:** seis *Sound Classes* nuevas, hijas de `SC_SFX` (duplicadas de ella; `ParentClass` = `SC_SFX` y añadidas a `SC_SFX.ChildClasses`): `SC_Ambient` (7), `SC_Wind` (13), `SC_Hits` (41), `SC_Voices` (1), `SC_Powerups` (12) y `SC_UI` (11). Cada efecto pasa a su grupo; la música sigue en `SC_Music`. Los sliders (`ApplyVolumes`, con *Apply To Children*) y `SCM_SlowMo` (también con hijos) siguen aplicándose. Volumen por grupo en la clase (**Properties › Volume**) y por sonido en el asset (**Sound › Volume**). Cómo verlos en tabla (matriz de propiedades) en `LISTA_SONIDOS.md`, sección *Mezcla*.
  - **Probado:** PIE sin errores. **Sin oírlo**; comprobar que los sliders de opciones siguen mandando sobre los grupos. **El usuario lo prueba: «va bien».**
- **2026-11-30** — **Tiempo bala con barrido** (pedido por el usuario: el cambio de sonido se oía instantáneo): `SCM_SlowMo` pasa de 0,15 / 0,3 s a **0,5 s de entrada y 0,5 s de salida** (`FadeInTime` / `FadeOutTime` del asset), para que el tono y el filtro bajen y vuelvan como una automatización corta. Sin oírlo. Si aun así suena de golpe, la alternativa es mover el tono y el filtro a mano en cada fotograma con `SetSoundMixClassOverride`. **El usuario lo prueba: «va bien».**
- **2026-11-30** — **Choques contra árbol y peatón del compañero:** `ArtSource/Audio/SFX/Arboles` (6) y `Pedestrians` (23) importados como `SFX/DebrisHit/SFX_DebrisHit_Tree_1–6` y `SFX_DebrisHit_Pedestrian_1–23` (`SC_Hits`, máx. 2 por variante). `BP_FlyingDebris`: `HitSounds` con 63 variantes, `HitStart` 0, 4, 10, 16, 22, 28, 34, 40 y `HitCount` 4, 6, 6, 6, 6, 6, 6, 23. Borrados los placeholders `SFX_DebrisHit_Tree` y `SFX_DebrisHit_Pedestrian` (assets y archivos). PIE sin errores; sin oírlo.
- **2026-11-30** — **Golpe de peatón también al chocar con el prota y al caer por una alcantarilla** (pedido por el usuario; el de los voladores sigue igual): `BP_Pedestrian.PedHitSfx` (variante al azar de la lista nueva `PedHitSounds`, las 23 de `SFX_DebrisHit_Pedestrian_*`, con distancia y tono). Se llama en `PushTick` (al empujar al prota, justo antes de su `ApplyPush`; respeta `PedPushCooldown`) y al principio de `StartFall`. El gritillo de prueba (`ScreamSfx`) sigue donde estaba. PIE sin errores; sin oírlo.
  - **Gritillo quitado** (pedido por el usuario): fuera las llamadas a `ScreamSfx` en `ApplyPush` y `StartFall` (se reconecta la ejecución), la función `ScreamSfx`, el asset `SFX_PedScream`, el grupo `SC_Voices` (quitado de `SC_SFX.ChildClasses`) y el parámetro `PedScreamChance`. Ahora el peatón solo suena con el golpe de peatón. PIE sin errores.
- **2026-11-30** — **Flecha de la meta en línea recta** (pedido por el usuario: «tiene en cuenta los bordes del mapa y el teletransporte»):
  - **Causa:** no había envolvente; `BP_HUD_Paraguas.GoalPos` proyectaba la posición de la meta a pantalla (`Project`). Con la cámara inclinada, una meta lejos «hacia abajo» queda **detrás del plano de la cámara** y la proyección sale invertida: la flecha apuntaba hacia arriba, como si hubiera que dar la vuelta por el borde.
  - **Arreglo:** función nueva `CalcGoalDir` (al principio de `GoalPos`). Toma la dirección en el suelo del prota a la meta (normalizada, sin Z) y proyecta el prota y un punto a 500 uu en esa dirección; la diferencia en pantalla es `GoalDX` / `GoalDY`. Así la dirección no depende de la distancia y el punto siempre está delante de la cámara. También calcula `bGoalFront` (meta delante de la cámara: producto escalar con el vector *forward* de la cámara > 0). `GoalPos` usa `GoalDX/DY` en vez de «meta proyectada − centro», y solo da la meta por vista en pantalla si además `bGoalFront`.
  - **Probado en PIE** moviendo la meta alrededor del prota: izquierda 179°, detrás 90° (abajo, `bGoalFront` falso), detrás a la derecha 47°, delante −90° (arriba), y la meta real (arriba a la derecha en el mundo) −30°. Sin errores.
- **2026-11-30** — **Quitado `SFX_DebrisHit_Pedestrian_4`** (al usuario no le gusta): fuera de `BP_FlyingDebris.HitSounds` (62) con `HitCount` de peatón 22, y de `BP_Pedestrian.PedHitSounds` (22); asset y archivos borrados. El original `ArtSource/Audio/SFX/Pedestrians/Pedestrians 4.wav` se queda. PIE sin errores.
- **2026-11-30** — **Reverb al reiniciar o volver al menú** (pedido por el usuario, para que la salida no suene seca; acepta 1 s más de espera, «si vemos que es mucho lo cambiamos»):
  - **Ruta:** submix nuevo `Audio/SMX_ExitReverb` (duplicado de `/ResonanceAudio/ResonanceSubmixDefault` y vaciado; el MCP no crea submixes) como *Base Submix* de los 8 bloques de música, las 5 pistas de viento, la lluvia y el aleteo. Sin efecto, no cambia nada.
  - **`BP_GM_Paraguas.ExitAudio`** (al principio de `ReloadWith`, que usan Play again, Restart, Main menu y la caída): crea un `SubmixEffectReverbPreset` con `Construct Object` y le pone `Settings` (`DecayTime` = `ExitReverbDecay` 3,5 s, `WetLevel` = `ExitReverbWet` 0,7, `DryLevel` 1, `Gain` 1), lo pone en `SMX_ExitReverb` con `SetSubmixEffectChainOverride` y hace *push* de `Audio/SCM_Exit` (copia de `SCM_SlowMo`: volumen 0 en `SC_Music` y `SC_Ambient`, entrada 0,8 s). Así la música, el viento y la lluvia se apagan en 0,8 s y queda sonando la cola de la reverb.
  - **Espera:** en `BP_PC_Paraguas.FadeTick`, la recarga ya no salta al llegar el fundido a 1. Espera a que el tiempo pase de `FadeTime` + `ExitHold` (1 s), comparando la proporción sin limitar con 1 + `ExitHold` / `FadeTime`.
  - **Limpieza:** `BP_MusicManager.ResetExitAudio` (al principio de `InitMusic`) quita la reverb y hace *pop* de `SCM_Exit`, porque las dos cosas sobreviven a la recarga del nivel.
  - **Tuning (*Audio*):** `ExitHold` 1, `ExitReverbDecay` 3,5, `ExitReverbWet` 0,7.
  - **Probado:** compila y PIE arranca sin errores. **Sin probar pulsando los botones** (el MCP no puede) ni oírlo.
  - **Ajuste (pedido por el usuario: «que suene un poco antes y más fuerte»):** la reverb quita parte del sonido directo nada más pulsar (`DryLevel` = `ExitReverbDry` 0,3), más reverb (`ExitReverbWet` 1,5), cola más larga y densa (`ExitReverbDecay` 4, `LateGain` = `ExitReverbLateGain` 2) y la música y el ambiente se apagan antes (`SCM_Exit` entrada 0,8 → 0,5 s), así la cola llega antes. `ExitHold` lo había bajado el usuario a 0,5 s.
  - **Cola entera tras recargar** (pedido por el usuario: «no cortes el sonido de la reverb al volver a empezar»): `BP_MusicManager.ResetExitAudio` quitaba la reverb en 0 s al cargar el nivel nuevo. Ahora la quita en `ExitReverbDecay` s (`ClearSubmixEffectChainOverride` con ese fundido, leído del tuning a través del GameMode): la cola sigue sonando durante la carga y se apaga sola. Efecto secundario: la lluvia y el viento del nivel nuevo pasan por la reverb durante esos segundos, cada vez menos (entran desde volumen 0 al hacer *pop* de `SCM_Exit`). **Sin oírlo:** si aun así se corta, es la propia recarga del nivel la que lo corta y habría que alargar `ExitHold`.
  - **El usuario lo prueba:** se sigue cortando (lo corta la recarga del nivel; la alternativa de reiniciar sin recargar se descarta por riesgo). Ajusta él la reverb (`ExitReverbWet` 1, `ExitReverbDry` 1, `ExitReverbLateGain` 7) y lo deja así por ahora: «no consigo el efecto que quería». **`ExitHold` vuelve a 0** a petición suya (recarga al acabar el fundido, como antes).
- **2026-11-30** — **Ráfaga al perder y al salir** (pedido por el usuario): `BP_GM_Paraguas.GustSfx(Volume)` (una de las 12 `SFX_WindGust_*` de la lista nueva `GustSounds`, con `SfxPitchVar`, a través de `PlaySfx`). Suena al principio de la rama real de `EndGame` con volumen NO `bWin` (solo al perder: tiempo o alcantarilla) y al principio de `ExitAudio` (Play again, Restart, Main menu) con volumen NO `bFell`, para que tras caer por una alcantarilla no suene dos veces. PIE sin errores; sin oírlo ni pulsar los botones.
  - **Reloj de meta clavado en el centro** (bug que vio el usuario tras reiniciar el editor): en `BP_HUD_Paraguas.CalcGoalDir`, el 500 escrito a mano en el pin B del `vector*vector` se había perdido al recargar el Blueprint (en los operadores comodín, *PromotableOperator*, un valor puesto con `set_pin_value` no siempre se guarda). Con B = 0, `GoalDX/DY` = 0: el reloj se quedaba en el centro y la flecha apuntaba siempre al mismo lado. Ahora B sale de un `MakeVector(500, 500, 500)`. Probado en PIE con tres metas: flecha a 35°, −53° y −24° (esperados ~36°, −66° y −31°, por la perspectiva). **Nota para agentes:** no dejar números escritos en pines de operadores comodín cuando el número importe; usar un nodo literal (`MakeLiteralFloat`, `MakeVector`). Revisados los demás: los vacíos que quedan valen 0, que es lo correcto.
  - **Ráfaga de derrota más tarde** (pedido por el usuario: «casi cuando se ha cerrado el círculo»): ya no suena en `EndGame`. `BP_PC_Paraguas.IrisSfx` (cuando empieza a cerrarse el iris) llama a `BP_GM_Paraguas.LoseGustLater`, que programa `LoseGust` a `IrisTime` × `LoseGustAt` (1 × 0,85 s). `LoseGust` = `GustSfx` con volumen NO `bWon` (en la victoria no suena). Vale para la derrota por tiempo (iris a los 0,6 s → ráfaga a ~1,45 s) y por alcantarilla (iris a los 0,15 s → ~1 s). PIE sin errores; sin oírlo.
- **2026-11-30** — **Música: tras el bloque 1, primero el 3, el 5 o el 7** (pedido por el usuario; amplía D114): los `MusicIntroCount` (2) primeros bloques al azar salen solo de `MusicIntroPool` (3, 5, 7), sin repetir; después, al azar entre 2 y el último sin repetir el actual, como antes. `BP_MusicManager.PickRandomBlock` (al principio de `ScheduleNext`) calcula los dos sorteos (el general y el de la lista, con `FindItem` para no repetir el actual) y guarda en `RandPick` el que toca según `PlayedRandom` (`CountRandom`, al final de `Advance`, cuenta los bloques ≥ 2 que han sonado). **Probado en PIE** con el tempo ×10 (devuelto a 115): `1 → 3 → 7 → 2, 6, 7, 2, 7, 5, 6` y `1 → 7 → 5 → 4, 3, 5, 2, 7, 5, 3`. Sin errores.
- **2026-11-30** — **Power-ups que se guardan, sonidos de power-ups, paraguas y pasos, y golpes espaciales** (D117, pedido por el usuario):
  - **Importados** (30, desde `ArtSource/Audio/SFX/…` con el aviso del editor): `SFX/PowerUps/SFX_PickPowerUp_1–6`, `SFX_UseTime_1–3`, `SFX_UseFreeze_1–3`, `SFX_UseLight_1–3`, `SFX_UsePush_1–4`; `SFX/Umbrella/SFX_UmbrellaOpen_1–2`, `SFX_UmbrellaClose_1–2` (todos `SC_Powerups`); `SFX/Footsteps/SFX_Footstep_1–7` en el grupo nuevo **`SC_Footsteps`** (duplicado de `SC_Hits`, hijo de `SC_SFX`; añadido a `ChildClasses` de `SC_SFX`). Máx. 2 por variante.
  - **`BP_PlayerCharacter`:** variable `HeldPower` (0 nada; 1 tiempo, 2 Shift Wind, 3 Quietos, 4 Empuje, 5 Ligero). `TryPickup` reescrita sin ramas: solo coge si `HeldPower` = 0 (`bPickOk`), guarda el tipo, `bHasShift` = (tipo 2) y suena `PickSfx` (volumen 0 si no coge). Nuevas: `UsePower` (si no hay fin de partida, tiempo bala ni empujón pendiente, lanza por nombre `PowerFuncs[HeldPower]` con un temporizador de 0,001 s y vacía la cajita), `UseTime`, `UseFreeze`, `UseLight` (lo que antes hacía `TryPickup` al coger, más su sonido), `StartPush` (estornudo al azar y `DoPush` a `UsePushDelays[variante]` s) y `DoPush` → `UsePush` (sin `SFX_PushBlast`), `RandSfx(Sounds)` (variante al azar, tono ±4 %), `FootstepSfx` y `NoPower`. `ShiftStartSfx`/`ShiftEndSfx` usan las variantes de cerrar/abrir paraguas. Borrados `PickupSfx` y `PickupSounds`.
  - **`BP_PC_Paraguas.HandleShift`:** al pulsar llama a `UsePower` (antes `ShiftStart`); al soltar ya no lanza `ShiftRelease`: la ráfaga sale en `ShiftUpdate` a los `ShiftMaxHold` (3 s reales). `MenuSounds`: abrir paraguas (variantes 1 y 2) en los clics y cerrar paraguas en el atrás; `MenuSfx` con tono ±5 %.
  - **HUD (`DrawPowerUps`):** la rama de la cajita que antes miraba `bHasPush` ahora mira `HeldPower > 0` y pinta `PowerIcons[HeldPower]` (los `MI_UI_PU_*`). Shift Wind sigue con su rama y su barra.
  - **`BP_Pedestrian`:** `PickedAt` (se apunta al quitarle el power-up) y `PlayerHitPedSfx` en `PushTick` (antes `PedHitSfx`): volumen 0 si el peatón es portador y la cajita está vacía, o si se le quitó hace menos de 1 s. La caída por alcantarilla sigue con `PedHitSfx`.
  - **Golpes espaciales:** `BP_GM_Paraguas.PlaySfxSpatial` (como `PlaySfx`, pero con `SpawnSoundAtLocation` + `AdjustAttenuation`: sin atenuación del motor, espacializado, centrado a menos de 150 uu y estéreo completo desde 450). La usan los envoltorios `Sfx` de `BP_FlyingDebris` y `BP_Pedestrian` (solo golpes). `BP_PC_Paraguas.UpdateListener` (cada tick, tras `HandleShift`) pone el oyente en Ito con el giro de la cámara. No se pudo crear un asset de atenuación: `BlueprintTools.create` con un tipo que no es Blueprint abre una ventana modal y bloquea el editor (**nota para agentes:** no usarlo así).
  - **Pasos:** notify `Blueprints/AN_Footstep` (`Received_Notify` → dueño como `BP_PlayerCharacter` → `FootstepSfx`). **Falta colocarlo a mano** en las animaciones: el MCP no puede leer ni escribir `Notifies` de un `AnimSequence`.
  - **Borrados** (sin referencias; asset y `.wav`): `SFX_Pickup_Time/Shift/Light/Freeze/Push`, `SFX_PushBlast`, `SFX_UmbrellaOpen`, `SFX_UmbrellaClose`, `SFX_UI_Click`, `SFX_UI_Back`.
  - **Probado en PIE** (cajita llena por defecto y `UsePower` enganchado un momento al tick, ya quitado): los cinco tipos vacían la cajita; Quietos fija `FreezeEnd`, Ligero `LightEnd`, Empuje elige variante y empuja a los 0,69 s, Shift Wind termina su tiempo bala. Sin errores nuevos. **Sin probar:** pulsar Shift de verdad, coger de un portador, el HUD, los menús ni oír nada (el MCP no llega al foco del juego ni oye).
- **2026-11-30** — **Arreglos tras probarlo el usuario y tecla bajo la cajita** (D118):
  - **Error de `AdjustAttenuation`** en `PlaySfxSpatial` (muchos golpes seguidos: el motor descarta el sonido por concurrencia y el componente ya no existe): `IsValid` + rama antes de ajustarlo.
  - **Pasos dobles:** Ito mezcla `A_Walk`, `A_WalkSide` y `A_Run` (`MultiWayBlend` en `ABP_Human`) y cada una dispara sus notifies aunque pese poco. `AN_Footstep` ahora solo suena si la animación del notify es la dominante: `A_Run` si `RunAlpha` ≥ 0,5; si no, `A_WalkSide` si `SideW` > `WalkW`, y si no `A_Walk` (lista `BP_PlayerCharacter.FootAnims`). En `AN_Footstep` queda una variable `FootAnims` sin usar (el MCP no la deja borrar).
  - **Estornudo antes:** `UsePushDelays` 0,40 / 0,37 / 0,43 / 0,43 s (antes ~0,7–0,8).
  - **Mando:** en `IMC_Default`, `IA_ShiftWind` pasa de `Gamepad_LeftTrigger`/`RightTrigger` a `Gamepad_FaceButton_Left` (X de Xbox).
  - **HUD (`DrawPowerUps`):** tras pintar la cajita, cast a `BP_PC_Paraguas` y, según `bGamepad`, `DrawTexture` de `T_UI_Pad_Button` (46 × 45) o `T_UI_Key_Shift` (72 × 44), centrado bajo la cajita (Y 210), con el mismo fotograma de hervido que los iconos de Quietos y Ligero y tinte 1,3 con alfa `Lerp(0,35; 1; HeldPower > 0)`. PIE sin errores; **sin verlo en pantalla** ni probar el mando.
  - **Con mando salía Shift al empezar** (lo vio el usuario): `bGamepad` solo se activaba con `AnyGamepadPressed` (`WasInputKeyJustPressed` de botones), y en los menús los botones de UMG se quedan la pulsación y el stick no contaba. En `MenuInput`, la condición pasa a ser (`AnyGamepadPressed` O el último dispositivo usado es un mando: `InputDeviceSubsystem.GetMostRecentlyUsedHardwareDevice(GetPlatformUserId).PrimaryDeviceType` = `Gamepad`) Y NO `bGamepad`. `AnyGamepadPressed` no se toca (en la pantalla de título sigue siendo «pulsa un botón»). Sigue siendo de ida: una vez con mando no vuelve a teclado, como antes.
  - **Sin recuadro azul de foco en los menús** (pedido por el usuario): `RenderFocusRule=Never` en `[/Script/Engine.UserInterfaceSettings]` (`DefaultEngine.ini`; antes `NavigationOnly`). El botón con foco se sigue viendo por la mano. PIE sin errores; sin probarlo con el mando.
  - **Cursor visible al empezar con mando** (lo vio el usuario): el *Tick* de `WBP_Menu` ya pone `bShowMouseCursor` = NO `bGamepad`, pero Unreal no esconde el cursor hasta que el ratón se mueve. En `BP_PC_Paraguas.ShowPanel`, al pasar al panel de juego (5, tras `SetInputModeGameAndUI`): `bShowMouseCursor` = NO `bGamepad` y, si `bGamepad`, `SetMousePosition` al centro del visor (`GetViewportSize` / 2) para que el cursor se actualice y desaparezca. Con ratón no se toca nada. PIE sin errores; sin probarlo con el mando.
  - **No bastaba** (el usuario seguía viendo el cursor): `SetInputModeGameAndUI` sin widget no da el foco al visor, y sin foco ni captura `UGameViewportClient::GetCursor` devuelve el cursor normal sin mirar `bShowMouseCursor`. Ahora, con `bGamepad`, tras eso se llama a **`SetInputModeGameOnly`** (foco al visor, captura del ratón y cursor oculto) y luego `SetMousePosition`. Con ratón sigue `GameAndUI`. En los menús con mando se sigue viendo la mano (sin foco en el visor), que es lo que marca el botón con foco. **El usuario confirma que funciona.**
  - **Volúmenes** (pedido por el usuario): `SC_Footsteps` 1,6 → 1,2; `SFX_PickPowerUp_1–6` a 1,5 (`Volume` de cada onda; la 3 ya lo estaba).
  - **Peatones suenan con el estornudo** (pedido por el usuario): en `BP_CityGenerator.PushAround`, tras `ApplyPush` de cada peatón del radio, `PedHitSfx` (golpe de peatón al azar, espacial). Si son muchos, el límite de 2 por variante los recorta. PIE sin errores; sin oírlo.
  - **Estornudos más fuertes** (pedido por el usuario: «se escuchan bajito»): `SFX_UsePush_1–4` de 1 a 1,5.
- **2026-12-01** — **El reloj de meta ya no tapa la cajita** (lo vio el usuario; elige apartarlo): en `BP_HUD_Paraguas.DrawGoalMarker`, entre `GoalPos` y `DrawClockAt`, si el reloj cae a menos de 125 px en horizontal del centro de la pantalla y con Y < 330 (cajita, tecla y margen), su X pasa a centro ± 125 hacia el lado en que estaba. La flecha y los metros no cambian. PIE sin errores; **sin verlo en pantalla**.
- **2026-12-01** — **Logos de Gente del Mar y de ULY** (D119, dibujos del usuario):
  - **Originales** en `ArtSource/Paintings/Reference/UI/Logos/` (`GenteDelMar.png`, `ULY_Frame1–3.png`, `ULY_Blur.png`; blanco sobre transparente). Recortes en `ArtSource/Export/UI/`: `T_UI_Logo_ULY` (tira de 3 × 1480 × 400, mismo encuadre que el desenfoque), `T_UI_Logo_ULY_Blur` (1480 × 400) y `T_UI_Logo_GDM` (800 × 1295). Importados en `/Game/Paraguas/UI/Textures` con los ajustes de UI. `MI_UI_Logo_ULY` (copia de `MI_UI_Key_Shift`, `Tex` = la tira) para el hervido de `M_UI_Boil`.
  - **`WBP_Menu`:** en `P_Title`, el texto «WIND SHIFT» (`T_Logo`) se sustituye por el overlay `ULY_Logo` (`ULY_Blur` detrás y `ULY_Frames` encima, 962 × 260). Nueva capa `Splash` en `Root` (entre el switcher y `Fade`): fondo negro a pantalla completa (`SplashBG`) y `SplashLogo` centrado (380 × 615). Plegada por defecto.
  - **Flujo (`BP_PC_Paraguas`):** `InitFlow` llama a `StartTitle` en vez de `ShowPanel(0)`. `StartTitle`: si `BP_GI_Paraguas.bSplashShown` (nueva), `ShowPanel(0)`; si no, lo marca, muestra `Splash`, `ShowPanel(5)` (sin menú ni entrada) y programa `SplashFadeOut` a `SplashTime` − 0,5 s (funde a negro) y `EndSplash` a `SplashTime` (pliega `Splash`, funde desde negro y `ShowPanel(0)`). `SplashTime` = 5 (categoría *Menu*). El logo entra con el fundido inicial de siempre.
  - **Probado en PIE:** tras arrancar, `bSplashShown` = true, `Splash` plegada y panel 0; sin errores nuevos. **Sin verlo en pantalla** (tamaños y posición por revisar).
- **2026-12-01** — **Agujas del reloj al empezar la partida** (pedido por el usuario): en `BP_PC_Paraguas.InitFlow`, tras `StartIntro` (cuando aparece el reloj grande de la secuencia de inicio), `BP_PlayerCharacter.RandSfx(UseTimeSounds)`: una de las tres `SFX_UseTime_1–3` (carpeta `Tiempo`) al azar, con tono ±4 %, en 2D. Probado en PIE con `StartMode` 2 (devuelto a 0): elige variante y sin errores; sin oírlo.
  - **No sonaba** (lo vio el usuario): «Jugar» en el menú principal llama a `BP_GM_Paraguas.StartIntro` desde `MenuAction`, sin pasar por `InitFlow`; solo sonaba al reiniciar. Movido al principio de **`StartIntro`** (cast del pawn → `RandSfx(UseTimeSounds)` → `IntroStartSfx`, que ya existía y sigue sonando: `SFX_UI_StartGame` y `SFX_ClockShake`). Quitado de `InitFlow`. PIE sin errores; sin oírlo.
- **2026-12-01** — **Repositorio público y primera build:**
  - El usuario hace público `JeroniMomo/ShiftingWinds` (requisito de la jam: código en GitHub antes del 1 de diciembre, 13:37 PST). `README.md` en inglés y español, `LICENSE` (MIT: código y Blueprints) y `LICENSE-ASSETS.md` (CC BY-NC 4.0: arte, sonido y música; nombre y logo de Gente del Mar reservados).
  - **Antes de empaquetar:** `IMC_Default` sin las teclas de `IA_DebugWindChange` (D121); `DefaultGame.ini` con `ProjectName`/`ProjectDisplayedTitle` ULY, `CompanyName` Gente del Mar y `MapsToCook` solo `L_City` (no entran `L_LookTest` ni `L_TestWind`). Ya estaban apagados `bDebugKeys` y `bShowDebug`; `StartMode` 0. `IA_Restart` (R) sigue activo.
  - **Build Development** con `RunUAT BuildCookRun` (Win64, `-prereqs`, sin compilar: proyecto solo Blueprints) archivada en `D:\Builds\ULY_Dev` (registro en `D:\Builds\ULY_Dev_build.log`). El ejecutable se sigue llamando `ShiftingWinds.exe`. El usuario la prueba.
  - **Icono y build de entrega:** icono a partir del dibujo del usuario (`ArtSource/Paintings/Reference/UI/Logos/ULY_IconSource.png`, recorte cuadrado de 500 px centrado en la cara) en `Build/Windows/Application.ico` (256–16 px, PNG); UAT lo pone en el lanzador al empaquetar. `.gitignore` deja pasar ese archivo. **Build Shipping** (`-distribution`) en `D:\Builds\ULY` (registro `D:\Builds\ULY_build.log`), sin errores. Después, el lanzador se renombra a mano a **`ULY.exe`** y la carpeta `Windows` a `ULY` (el lanzador lleva dentro la ruta al juego, así que funciona; el proyecto sigue llamándose ShiftingWinds). Probado: arranca y la ventana se titula «ULY». **Repetir el renombrado en cada build nueva.** Entregable: la carpeta `D:\Builds\ULY\ULY` (697 MB).
- **2026-12-03** — **Jam entregada; GDD al día** (pedido por el usuario): el juego está publicado. §0 queda sin hito activo y con la lista de lo pendiente post-jam (playtests, sonidos del compañero, arte y animación opcionales); §11 da por cerrada la fecha de la jam. Sin cambios en el proyecto.
- **2026-12-03** — **Plan post-jam** (con el usuario, tras el playtest de otra gente): decisiones D122–D129 (teclas del power-up, respuesta sin power-up, indicador de meta nuevo, tutorial, HUD con movimiento, choque de manos, coches y torbellino) e hitos H27 (activo), H28 (mundo infinito, propuesto), H29 y H30. HTML para itch.io descartado: Unreal 5 no exporta a web. Sin cambios en el proyecto.
- **2026-12-03** — Respuestas del usuario: Shift sigue (D122), tutorial la primera vez de cada partida (D125), ciudad y meta al azar en cada intento y primero arreglar lo que hay (D130). Pregunta sobre pasar parte del proyecto a C++: propuesta en el chat; el usuario la acepta: mixto desde H28 (D131). `CLAUDE.md` actualizado.
- **2026-12-03** — **H27 con placeholders** (D122–D126), en el editor con el MCP:
  - **Teclas (D122):** en `IMC_Default`, `IA_ShiftWind` suma `LeftMouseButton`, `RightMouseButton`, `SpaceBar` y `Gamepad_FaceButton_Bottom/Right/Top` (A, B, Y) a Shift y X. B solo es «atrás» en los menús (`IsBackPressed`), así que no choca.
  - **`BP_PlayerCharacter`:** variables nuevas en *PowerUps*: `bTutorialActive`, `bTutorialDone`, `TutorialStart`, `PickTime`, `EmptyTime` (−100 por defecto), `PickWorldPos` y `EmptySounds` (placeholder `SFX_UmbrellaClose_1`). `TryPickup` apunta `PickTime` y `PickWorldPos` al coger. `NoPower` (lo que lanza `UsePower` con la cajita vacía, `PowerFuncs[0]`) pone `EmptyTime` y suena `EmptySounds`, si la cajita está vacía, no hay Shift Wind activo ni fin de partida y han pasado 0,35 s desde el anterior. Nuevas: `TutorialTick` (en fase 2 y sin pausa, si hay power-up, no hay Shift Wind activo y el tutorial no se ha hecho en esta partida: `bTutorialActive`, `TutorialStart` y `SetGlobalTimeDilation` 0,1; con fin de partida lo cierra), `EndTutorial` (cierra y vuelve a dilatación 1, salvo en fin de partida, para no pisar el tiempo bala de la meta) y `HudState` (devuelve esas variables al HUD: el HUD no veía las variables nuevas del personaje).
  - **`BP_PC_Paraguas.HandleShift`:** al pulsar llama a `EndTutorial` antes de `UsePower`, y cada tick a `TutorialTick` tras `ShiftUpdate`. «Cada partida» sale solo: `R` y los reinicios recargan el nivel (`ReloadWith`).
  - **`BP_HUD_Paraguas.DrawPowerUps` reescrita:** con tutorial, oscurece la pantalla (0,45), la cajita crece un 30 % y late, la tecla de debajo sale a 1,6× latiendo y debajo un texto provisional «CLIC ESPACIO SHIFT» (o «A B X Y»). Al coger, el icono vuela 0,35 s desde Uly hasta la cajita y la cajita rebota; mientras hay power-up lleva un contorno con los colores de los portadores (rosa, celeste y amarillo a 12 fps) y cada 2,5 s se sacude 0,5 s. Al pulsar vacía: temblor de 0,35 s, tinte rojo y cruz roja que se desvanecen en 0,6 s, y la tecla se enciende. Iconos de Quietos y Ligero como antes.
  - **`BP_HUD_Paraguas.DrawGoalMarker` reescrita:** el reloj pasa fijo a la esquina de arriba a la izquierda (solo tiempo, sin flecha ni metros). La meta tiene una **tarjeta** (`MI_UI_Box_Fill` + `T_UI_Door` del menú como placeholder + `MI_UI_Box_Line`) con brillo amarillo, la flecha triangular de antes alrededor y los metros debajo con los dígitos pintados. Late cada 2 s lejos y cada 0,8 s a menos de 40 m, y crece hasta 1,35× al acercarse. Sigue apartándose de la cajita.
  - **Título:** en `BP_PC_Paraguas.MenuInput`, el OR de Shift del panel 0 suma dos pines con `WasInputKeyJustPressed` de `LeftMouseButton` y `SpaceBar` (editado por nodos: el lector DSL solo muestra dos entradas del OR). Compila; sin probar con pulsaciones reales.
  - **Probado en PIE** (`StartMode` 2 y `HeldPower` 3 por defecto, devueltos a 0): tutorial visible; con una prueba temporal que pulsaba a los 2 s, el tutorial se cierra, se usa Quietos y la cajita queda vacía; con otra que llamaba a `NoPower`, sale la cruz. Tarjeta de la meta y reloj vistos. Primer fallo arreglado: el tutorial saltaba durante la secuencia de inicio (ahora solo en fase 2). **Sin probar:** pulsar de verdad (el MCP no llega al foco del juego), mando, sonido.
- **2026-12-03** — **H27: dibujos del usuario en el HUD:**
  - **Hojas** (PNG con alfa, 6517 × 3508) guardadas en `ArtSource/Paintings/Reference/UI/`: `UI_Keys_Line_F1–F3` (F1 sin chispas, con la cruz roja; F2 y F3 con chispas), `UI_Keys_Fill`, `UI_DigitsHand` (1–9 y «m», sin 0) y `UI_GoalFlag_F1–F3`. Recorte con `ArtSource/Paintings/Tools/ui_h27_slice.py` (Blender en segundo plano; `ui_h27_probe.py` mide las cajas) a `ArtSource/Export/UI/`.
  - **Texturas nuevas** en `/Game/Paraguas/UI/Textures` (como las demás de UI: `TC_EditorIcon`, sin mips, `TEXTUREGROUP_UI`): `T_UI_Key_Space`, `T_UI_Key_Pad` y `T_UI_Key_Mouse` (tiras de 3: sin chispas, chispas 1 y 2), `T_UI_EmptyX`, `T_UI_GoalFlag` (tira de 3 que hierve a 6 fps) y `T_UI_HandDigit_0–9` y `_M` (casillas de 123 × 192; la «m» de 177). **El 0 es un óvalo provisional** hecho por el script.
  - **`BP_HUD_Paraguas`:** variable `HandDigitTex` (0–9 y «m») y función nueva `DrawHandDigits(Text, CX, Y, H, Alpha)`, con sombra negra desplazada 3 px y la «m» al final. En `DrawPowerUps`, bajo la cajita, el ratón y la barra espaciadora (o el botón con el mando) en lugar del Shift; sin power-up, el dibujo sin chispas al 35 %; con power-up, en el tutorial o al pulsar vacía, alternan los dos fotogramas con chispas a 5 fps. El texto «CLIC ESPACIO SHIFT» del tutorial se quita (lo dicen los dibujos). La cruz roja pintada sustituye a las dos líneas, con un golpe de tamaño (1,25× → 0,85× en 0,15 s) y se desvanece igual. En `DrawGoalMarker`, la bandera sustituye a la puerta y los metros van con las cifras a mano. Fuentes DSL en `Saved/Agent/`.
  - **Probado en PIE:** con power-up (tutorial activo, comprobado con `bTutorialActive`), las teclas con chispas, y la tarjeta con la bandera y «735m»; con la cajita vacía y una prueba temporal que repetía la cruz cada segundo (quitada), la cruz roja y las teclas encendidas. `StartMode` y `HeldPower` devueltos a 0. **Sin probar:** pulsar de verdad, el mando y cómo se ven las cifras con números que llevan 0.
- **2026-12-03** — **H27, correcciones del usuario al HUD** (lo vio en PIE y funciona; pide quitar los recuadros, que no pegan con su estilo):
  - **Meta:** fuera el recuadro blanco (`MI_UI_Box_Fill` + `MI_UI_Box_Line`) y el brillo amarillo de detrás. Queda solo la bandera, algo más grande (1,1 × el tamaño de antes de la tarjeta), con la flecha alrededor y los metros a mano; en cada latido crece y se tiñe de amarillo (el blanco de la bandera pasa a amarillo cálido).
  - **Cajita:** fuera el rectángulo de colores de detrás. El relleno de la cajita se dibuja ahora con `DrawTexture` de `T_UI_Box_Fill` (admite tinte; antes `MI_UI_Box_Fill`) y es él el que cambia de color con power-up: rosa, celeste y amarillo suaves, a 4 cambios por segundo. La barra de Shift Wind sigue recortando por `UWidth`.
  - **Pulsar vacía:** fuera el rectángulo rojo. La cajita vacía se rellena con su propia forma teñida de rojo (`T_UI_Box_Fill`) y se desvanece en 0,6 s, con el temblor y la cruz como antes.
  - Compila y se guardó. **Sin captura:** la ventana del editor no se dejaba capturar (minimizada o sin foco), así que lo tiene que ver el usuario. `StartMode` y `HeldPower` devueltos a 0.
- **2026-12-04** — **H27, inicio de partida** (pedido del usuario: el reloj volaba a la meta en la intro y no cambiaba a la bandera hasta aparecer Ito):
  - **`BP_HUD_Paraguas.DrawIntro` reescrita** (la anterior en `Saved/Agent/DrawIntro_v1.txt`): el reloj grande sale en el centro mientras está el texto (temblando como antes) y, mientras el círculo negro se abre (0,9 s), encoge y se va a su sitio de la partida, sin flecha ni metros. **Corrección del usuario el mismo día:** la esquina quedaba rara, así que el reloj se queda **al lado del contador, arriba en el centro** (84 px, 150 px a la izquierda del centro, y 64 de alto), en la intro y en la partida. Al acabar de abrirse, **la bandera aparece parpadeando** en la meta (con su flecha y los metros) hasta que empieza la partida, y ahí se queda fija. El contador sigue subiendo igual. Ya no usa `IntroFlyTime`.
  - **`DrawGoalMarker`:** variable nueva del HUD `GoalBlink`; `DrawIntro` la pone a 1 alrededor de su llamada. Con ella no dibuja el reloj (ya lo pone la intro) y la bandera, la flecha y los metros parpadean (0,4 s: 0,22 encendida, el resto al 12 %). Un parámetro de función obligaba a tocar la llamada del EventGraph, por eso es variable.
  - **Probado en PIE** (`StartMode` 2, devuelto a 0): reloj en el centro sobre negro y luego en la esquina, bandera en la meta al abrirse el círculo.
- **2026-12-04** — **Build Shipping con H27** (pedido por el usuario, para corregir pronto el problema de comprensión): commits `c5be715` y `ec7a5c1`. Mismo comando que la de entrega (`RunUAT BuildCookRun`, Win64, Shipping, `-cook -stage -pak -archive -prereqs -distribution`, solo `L_City`), 4 min 44 s, sin errores. **D: no estaba conectado**, así que va a **`C:\Builds\ULY\ULY`** (697 MB; registro `C:\Builds\ULY_build.log`). Lanzador renombrado a `ULY.exe` y carpeta `Windows` a `ULY`, como siempre (el juego corre como `UnrealGame-Win64-Shipping`). Probado: arranca y la ventana se titula «ULY»; sin jugarla.

## 10. Convenciones técnicas
- **Carpetas:** `Content/Paraguas/{Blueprints, Input, Data, Maps, Materials, Meshes, VFX, Audio, UI}`
- **Prefijos:** `BP_` Blueprint, `BPI_` interfaz, `IA_`/`IMC_` input, `DA_` data asset, `S_` struct, `C_` curva, `L_` mapa, `M_`/`MI_` material, `MPC_` colección de parámetros de material, `NS_` Niagara, `SFX_` audio, `WBP_` widget, `SM_` static mesh, `SK_` skeletal mesh, `SKEL_` esqueleto, `PA_` physics asset, `ABP_` Animation Blueprint, `A_` animación, `T_` textura.
- **Arte (D43):** carpetas `Content/Paraguas/{Meshes, Animations, Textures}` con subcarpetas `Characters`, `City` y `Props`. Los `.blend` fuente van en `ShiftingWinds/ArtSource/`, fuera de `Content`, y en Git LFS (§12.3).
- **Blueprints y agentes:** el editor de Unreal tiene instalado un plugin que conecta al agente con el editor mediante un servidor. **El agente crea y edita Blueprints directamente** a través de esa conexión. Antes de trabajar, comprueba que el editor está abierto y el servidor conectado. Si no hay conexión, pídele al usuario que lo arranque; no pases a dar instrucciones manuales sin avisar. Al terminar, el agente actualiza este GDD con lo que quedó hecho.
- **Tuning:** ningún número mágico en los Blueprints; todo sale de `DA_GameTuning`.

## 11. Preguntas abiertas y backlog (sin decidir)
- [x] Duración de la jam y fecha de entrega → entrega el 1 de diciembre de 2026 (13:37 PST); juego entregado y publicado
- [x] ¿Equipo o en solitario? ¿Quién hace el arte y el sonido? → el arte lo hace el usuario (D43); el sonido, su compañero (H24)
- [x] Objetivo de partida → D11
- [x] Acción de **cerrar el paraguas** → D65 (es la habilidad Shift Wind, no una acción aparte)
- [x] Obstáculos y peligros → D12. Sin decidir: ¿zonas de refugio contra el viento (detrás de edificios)?
- [x] Estructura → D14 (un mapa grande). Bordes → D17 (envolvente, provisional)
- [x] Valor de `TimeLimit` y tamaño del mapa → D20 (provisional, se reajusta en el segundo playtest)
- [x] Tamaño de los edificios → D15
- [x] ¿Escudo de viento? → D16 (no, por ahora)
- [x] Orden de los hitos H6–H11 → aceptado por el usuario
- [ ] Estilo visual y nombre final del juego (preguntas de arte en §12.9)
- [ ] ¿Se mantiene alguna flecha de viento en el HUD final?
- [x] ¿Shift sigue sirviendo para el power-up? → sí (D122)
- [x] Tutorial del power-up → la primera vez de cada partida (D125)
- [x] ¿Ciudad y meta iguales en cada intento? → no, al azar; quizá manzanas diseñadas a mano más adelante (D130)
- [ ] Torbellino y coche: detalle de diseño cuando toque (D128, D129, D130)
- [x] ¿La pantalla de título también arranca con clic o espacio? → sí (D122, 2026-12-03)
- [x] ¿Pasar a C++ las partes que más cuestan? → sí, mixto desde H28 (D131)
- [ ] Compañero con proyecto C++: ¿compila él (Visual Studio) o se suben los binarios al repositorio? Decidir al empezar H28 (D131)
- [ ] ¿HTML para itch.io? → no es viable con Unreal 5 (sin exportación web); se sube la build de Windows para descargar
- [x] Preguntas de H13 (umbral, probabilidades, colocación, pesos, hueco, contenedor, rebote, tapa) → D36–D41

## 12. Arte (D43–D46; propuesta pendiente de confirmar salvo lo marcado como decisión)

> **Para agentes:** el usuario hace el arte en Blender (D43) y **decide todo lo estético** (D52): propón, no impongas. Tú montas en Unreal todo lo que no es modelar, texturizar ni animar a mano. Los cambios de arte **no pueden cambiar cómo se juega**: la colisión, los tamaños de juego y los parámetros de `DA_GameTuning` se quedan como están, salvo que el usuario diga lo contrario.

### 12.1 Qué se ve desde la cámara
- La cámara está a 11,2 m (D74; antes 14 m) y −60°, y se ve algo menos que los ~30 m de antes (§4.4). Se ven **el suelo, la parte de arriba del paraguas y los personajes**.
- Con edificios altos (D47), **las fachadas que miran a la cámara ocupan mucha pantalla**: ahí va el detalle del kit y de los decals (D48). Los techos casi no se ven, porque los edificios cercanos se desvanecen.
- En personajes, el detalle va en la silueta vista desde arriba y en el color, no en las caras.
- El viento tiene que leerse en el arte (pilar 2): árboles, paraguas, peatones y ropa reaccionan al mismo viento global.

### 12.2 Unidades y medidas
- 1 uu = 1 cm.
- Calle de 8 m y manzana de 24 m (paso de 32 m). Edificios de planta rectangular (D24); miden de 600 a 3000 uu de alto, por plantas de 300 (D51, D80).
- Cápsula del jugador: radio 34. Cápsula del peatón: 30 × 80 (1,6 m de alto). El protagonista y los peatones pueden medir unos 1,6–1,7 m; si el modelo final no encaja, se ajusta la cápsula, no el modelo.
- Las medidas exactas de cada objeto salen de los placeholders actuales (tabla de §12.8, la rellena el agente en H14).

### 12.3 Pipeline Blender → Unreal
- **Blender:** Scene Units en Metric, *Unit Scale* 0,01 y longitud en centímetros, para trabajar en las mismas unidades que Unreal.
- **Orientación:** los personajes miran a −Y en Blender (vista frontal). En Unreal la malla se gira −90° de yaw dentro del Blueprint, como el maniquí de las plantillas.
- **Pivotes:** objetos de suelo con el pivote en la base, en el centro de la planta. Excepciones en §12.8 (copa del árbol, placa de la señal, tapa).
- **Exportar FBX:**
  - *Apply Scalings*: «FBX Units Scale». *Apply Transform* activado en mallas estáticas.
  - *Add Leaf Bones* desactivado.
  - La armature **no** se llama «Armature» (Unreal añadiría un hueso raíz de más); se llama `root`.
  - Una animación por FBX, siempre contra el mismo esqueleto.
- **Importar:** el usuario arrastra el FBX al Content Browser, o el agente si sus herramientas lo permiten. Al importar animaciones y piezas de peatón, se elige el esqueleto existente `SKEL_Human`.
- **Colisión:** las mallas nuevas no traen colisión propia; los ISM y Blueprints mantienen la que tienen ahora.
- **Blender MCP (instalado el 2026-11-19):** addon de la comunidad (`ahujasid/blender-mcp`, no oficial de Blender) que deja al agente ejecutar Python dentro de Blender. Solo una instancia del servidor a la vez.
  - **Instalación en este equipo:** `uv` y Python 3.12 oficial (python.org) con winget. El addon está en `ArtSource/Tools/blender_mcp_addon.py`. El servidor `blender` está en `.mcp.json` y se lanza con `uvx --python 3.12 --python-preference only-system --from blender-mcp python -c "from blender_mcp.server import main; main()"`, porque el Control inteligente de aplicaciones de Windows bloquea el Python sin firmar que descarga `uv` y el lanzador `blender-mcp.exe`. Telemetría desactivada (`DISABLE_TELEMETRY`), y generadores y librerías apagados.
  - **Para conectar:** abrir Blender, pestaña *MCP for Blender* de la barra lateral (N) > *Connect to MCP server* (puerto 9876). Si se reinicia Blender, hay que volver a conectar.
  - **Para qué usarlo (tareas técnicas, D52):**
    - Exportar en lote con los ajustes y nombres de esta sección.
    - Revisar antes de exportar: transformaciones aplicadas, pivotes, normales, UVs, polígonos y nombres de huesos de `SKEL_Human`.
    - Crear el esqueleto y copiar pesos a las piezas de peatón (Data Transfer).
    - Cajas guía con las medidas del juego para el kit y el mobiliario.
    - Con Unreal MCP a la vez: exportar, importar y montar materiales seguido.
  - **Para qué no:** modelar, esculpir, pintar texturas ni generar modelos con IA (D43, D52). Como mucho, placeholders.
  - **Precaución:** ejecuta Python en la escena, así que hay que guardar el `.blend` antes de cambios grandes.
- **Fuente:** los `.blend` en `ShiftingWinds/ArtSource/`. Comprobar que `.gitattributes` mete en LFS `*.blend`, `*.fbx`, `*.png` y `*.psd` (D9).

### 12.4 Materiales y texturas
- Pocos materiales maestros, muchas instancias:
  - `M_Character`: textura pintada en grises + máscara RGB (R ropa, G piel, B pelo o detalle) que tiñe con colores por instancia (Custom Primitive Data). Además, `EmissiveColor` e intensidad por instancia para el brillo de los portadores (D29).
  - `M_Building`: texturas en coordenadas de mundo, para que estirar un edificio no deforme ventanas ni ladrillos; color por instancia. Incluye el **desvanecido** de §12.8.
  - `M_Props`: un atlas pintado para todo el mobiliario y los voladores (`T_Props_Atlas`).
  - `M_Foliage`: copa de árbol con balanceo por World Position Offset.
  - `M_Ground`: ver §12.6.
- **Paletas:** tiras de color pintadas por el usuario (`T_Palette_Clothes`, `T_Palette_Skin`, `T_Palette_Hair`, `T_Palette_Buildings`). El juego elige una posición al azar en la tira, así el usuario controla qué colores existen.
- **Viento en materiales:** `MPC_Wind` con `WindDir` (XY) y `WindStrength`. `BP_WindManager` lo actualiza cada fotograma. Lo usan las copas, la tela del paraguas y, si da tiempo, la ropa.
- Texturas de 1024 o 2048 como mucho.

### 12.5 Personajes: malla, esqueleto y animaciones (D44, D54–D57)
- **Una sola malla por tipo de personaje (D54):** el prota y el peatón (y quizá un peatón «ancho»). Un rig y pesos automáticos de Blender; normalmente solo hay que retocar axilas, entrepierna y cuello.
  - **Modelar para el rig:** pose A o T, simétrico, **tres loops por articulación** (hombros, codos, muñecas, caderas, rodillas, cuello).
  - **Plan B sin pintar pesos:** partes separadas emparentadas al 100 % a su hueso y unidas al exportar (aire de muñeco articulado).
  - **Manos de bola:** esferas emparentadas al hueso de la mano.
  - **Evitar ropa larga y suelta** que necesite huesos. Lo que deba ondear (bufanda, faldón del abrigo, melena) va con material: color de vértice que marca la zona que se mueve y World Position Offset por `MPC_Wind`. Esas zonas, con algún loop extra.
- **Accesorios como mallas estáticas sin pesos**, enganchadas a sockets: sombreros, moño, coleta, melena, cascos y bolsos (cabeza o espalda).
- **Un esqueleto, `SKEL_Human`,** para todos. **Otras proporciones con los mismos huesos (D55):** el prota es más alto y delgado. En Blender se duplica la armature y se ajusta en Edit Mode sin renombrar nada. En Unreal las dos mallas comparten `SKEL_Human` con **retargeting de traslación** (opción Skeleton en casi todos los huesos), para que cada una conserve sus medidas. Plan B: dos esqueletos con los mismos nombres y el AnimBP duplicado.
- **Huesos** (nombres del maniquí de Unreal): `root`, `pelvis`, `spine_01`, `spine_02`, `neck_01`, `head`, y por lado `clavicle`, `upperarm`, `lowerarm`, `hand`, `thigh`, `calf`, `foot` (`_l` / `_r`). Sin dedos.
- **Paraguas:** `SK_Umbrella`, **skeletal mesh de un hueso** (las mallas estáticas no importan shape keys), enganchado a `UmbrellaSocket` en `hand_r`. Shape keys `Open`, `Closed` (Shift Wind y victoria) e `Inverted` (opcional).
- **Diseño del prota (D55):** alto y delgado, chaqueta corta, manos de bola, paraguas en alto con el brazo extendido y **bufanda al viento** (candidata a acento de color con el paraguas). La parte de arriba del paraguas es lo que más se ve desde la cámara: diseñarla con cuidado. Abrigo ondeando: más adelante.
- **Peatones (boceto del usuario):** con sombrero, ancha con moño, bajita con coleta, melena con plumífero. Sin paraguas (D49).
- **Animaciones a mano (D56, D67;** ciclos de 8–12 fotogramas y poses de un fotograma). **Los ciclos de piernas se comparten** y se animan sobre el cuerpo del peatón; cada personaje pone encima su pose de torso.

| Prioridad | Compartidas (piernas, D67) | Prota | Peatones |
|---|---|---|---|
| Imprescindible | `A_Walk` (viento de lado o flojo), `A_Run` (a favor) | `A_HoldUmbrella` (torso) | Poses de torso `A_CoverHead` y `A_HoldHat` |
| Recomendado | `A_Brace` (de cara, solo si la inclinación procedural no basta) | Shift Wind: `A_ShiftAim` (paraguas cerrado apuntando, torso) y `A_ShiftRelease` (lanza la ráfaga y abre el paraguas) | — |
| Si sobra tiempo | — | `A_FallManhole` (caída por la alcantarilla); `A_Victory` (cierra el paraguas y anda hacia la puerta, D57) | `A_Fall` → `A_Slide` (bucle tumbado resbalando) → `A_GetUp` (D60) |

### 12.6 Animación procedural (AnimBP)
`ABP_Human` lee de su dueño: viento (`WindDir`, `WindStrength`), velocidad, `Catch` (§4.3) y si lleva paraguas. Capas, de abajo arriba:
1. **Andar:** `A_Walk` con el *play rate* ajustado a la velocidad real, para que los pies no patinen. Desde D73, `A_Walk` es un andar con esfuerzo (torso inclinado ~25°, brazos encogidos) para viento de cara y de lado; con viento a favor se mezcla con `A_Run`, según lo a favor que sople. Sin `A_Brace`.
2. **Torso con paraguas:** `A_HoldUmbrella` solo en el brazo derecho (desde `clavicle_r`) y, con poco peso, en `spine_01`/`spine_02` (Layered Blend per Bone). El brazo izquierdo y las piernas siguen el ciclo, para que el brazo libre siga balanceándose.
3. **Inclinación contra el viento:** rotación de `spine_01`/`spine_02` hacia el viento, proporcional a la fuerza. Es lo que más vende la sensación. Con D73: de lado se mantiene (`LeanMax` 12°); de cara, como `A_Walk` ya va inclinado, el extra baja a unos 5°.
4. **Brazo que sigue al paraguas** *(hecho el 2026-11-23: `UpdateArmIK` + Two Bone IK, ver §9)*: el paraguas gira hacia `Facing` con su retardo y su inclinación actuales (`UmbrellaTiltMax`, H4), y el brazo derecho lo sigue con Two Bone IK. **El viento tira del paraguas** (propuesto por el usuario, 2026-11-21): su posición se desplaza en la dirección del viento, proporcional a `Catch` (§4.3). Con viento de espalda el brazo se estira hacia delante; de cara se encoge con el codo doblado; de lado se abre. Con un límite para que el brazo no llegue a estirarse del todo (el IK queda rígido). `A_HoldUmbrella` es la pose neutra, con el brazo medio extendido.
5. **Temblor:** el de H4 (`UmbrellaShakeAmp/Freq`), aplicado al paraguas y a la mano.
6. **Empujones:** al recibir `PushVel` (peatones, voladores), un tropiezo procedural: el torso se inclina en la dirección del golpe y vuelve con un muelle.
7. **Tela del paraguas:** aleteo con World Position Offset por `MPC_Wind`. Con ráfagas fuertes de cara (D21), se puede mezclar la shape key `Inverted`.
8. **Caída en alcantarilla:** se mantiene la animación actual (hundirse y encogerse), opcionalmente con los brazos arriba.
9. **Andar de lado (D70):** la pelvis gira hacia la dirección real del movimiento (`WarpAngle`, hasta `WarpMax` 70°, suavizado) y `spine_01` se contragira lo mismo, para que el torso siga mirando al frente. Con más de 110° de desvío (el viento le lleva hacia atrás), el giro se calcula respecto a la dirección contraria y `A_Walk` va al revés (`WalkSign` −1).

Los peatones (D49) usan el mismo AnimBP sin paraguas: la capa 1 con `A_Run` en lugar de `A_Walk`, la 2 con `A_CoverHead` o `A_HoldHat` (según lleven sombrero) en lugar de `A_HoldUmbrella`, y las capas 3 y 6. Con ráfagas fuertes se pueden cambiar de pose: tapándose la cabeza → sujetándose el sombrero.

### 12.7 Peatones (D45, D54, D60)
- **Variedad sin modelar más:** una malla de peatón (y una segunda «ancha» si la escala sola queda rara) con:
  - **Color:** máscara RGB y paletas por Custom Primitive Data.
  - **Proporciones:** escala de huesos al azar (altura, anchura de columna y cadera, tamaño de cabeza).
  - **Accesorios:** sombrero, moño, coleta, melena, bolso… El sombrero decide si el peatón usa `A_HoldHat` o `A_CoverHead`.
- **En Unreal:** sorteo de todo al crearse y en cada `RecyclePedestrian`, fuera de la vista. `SetPickup` (D29) deja de cambiar el material de `HeadMesh`: activa el emisivo de la cabeza por Custom Primitive Data, dorado o cian.
- **Animación:** mezcla `A_Run` / `A_Struggle` según lo de cara que les dé el viento; pose de torso de cabeza o sombrero; capas 3 y 6 de §12.6.
- **Caída y resbalón (D60, opcional):** por encima de una velocidad (empujón o ráfaga fuerte) pasan a `A_Fall` → `A_Slide`, y por debajo de otra más baja, a `A_GetUp`. Dos umbrales distintos para que no parpadee. No cambia el movimiento ni la colisión (sigue la cápsula de pie). Solo en peatones activos.
- **Rendimiento (120 peatones):** una malla más uno o dos accesorios estáticos por peatón. `VisibilityBasedAnimTickOption` en «Only Tick Pose When Rendered», Update Rate Optimizations y animación pausada en los inactivos (fuera de `PedActiveRadius`). Medir con `BP_DebugConsole`.

### 12.8 Ciudad y lista de assets
**Suelo:** hoy es un plano con `MI_ProcGrid`. Como la ciudad es una cuadrícula regular, `M_Ground` puede dibujar calzada, acera, bordillo, pasos de cebra e interior de manzana a partir de la posición de mundo, sobre el mismo plano y sin geometría nueva. El usuario pinta las texturas repetibles. Las plazas (D24) llevan una baldosa propia que coloca el generador.
- **Regla de juego:** la alcantarilla tiene que seguir viéndose como un disco oscuro de radio 104 (D69), porque su borde visible **es** el radio de caída (D25).

**Edificios (D47, D48):** el generador crea cajas de cualquier tamaño en planta (`AddRectBuilding`, D24), así que el kit tiene que funcionar a cualquier escala.
- **Piezas:**
  - Esquinas `SM_Bld_Corner` (en altura se repiten por plantas o se estiran; no se estiran en planta).
  - Muros `SM_Bld_Wall` (de 1 m, se estiran a lo largo).
  - Planta baja `SM_Bld_Ground` (con escaparates o portales) y cornisa `SM_Bld_Cornice`.
  - Techo `SM_Bld_Roof`.
  - Con `M_Building` en coordenadas de mundo, nada se deforma al estirar.
- **Ventanas, puertas y detalles con decals de normales:** el usuario pinta las texturas (color, normal y máscara) y el agente los coloca:
  - Ventanas repetidas por planta en toda la fachada: mejor dentro de `M_Building` (misma técnica, en coordenadas de mundo), porque miles de decals cuestan rendimiento.
  - Decals sueltos para lo que no se repite y está cerca del jugador: puertas, carteles de tiendas, grafitis, manchas. Con *DBuffer decals* activado en el proyecto.
- **Desvanecido (`M_Building`, D80, hecho el 2026-11-24 con las cajas):**
  - Material *Masked* con dithering (`DitherTemporalAA`); `PerInstanceCustomData[0]` = cuánto se desvanece (0 opaco, 1 = `MPC_Buildings.FadedOpacity`, 0,15). `ShadowReplace` deja las sombras enteras. Por debajo de `MPC_Buildings.FadeBaseHeight` (100, posición de mundo Z) no se desvanece. **Zócalo:** `AddRectBuilding` añade en el mismo ISM una caja sólida de `PlinthHeight` (98) de alto, 1 uu metida hacia dentro, que queda oculta dentro del edificio y se ve, con su techo, cuando este se desvanece. `UpdateBuildingFade` ignora las instancias de menos de 1,5 m de alto. `PlinthHeight` tiene que quedar algo por debajo de `FadeBaseHeight`.
  - `BP_CityGenerator.UpdateBuildingFade` (temporizador de 0,02 s): toma la cámara real y el punto del suelo al que mira (vale también en los menús, con el `CameraBoom` en posición absoluta). Desvanece entero cada edificio que tapa algún punto del suelo en un cuadrado de lado 2 × `FadeRadius` (500) alrededor de ese punto y anima el valor en `FadeDuration` (0,3 s). Supone la cámara sin giro (mirando hacia +X).
  - Objetivo: **el jugador, los peatones, los voladores y las alcantarillas cercanas se ven siempre**.
- **Generador:** alturas por plantas enteras (D51, D80; `FloorHeight` 300, hecho), para que el kit encaje por planta. La colisión sigue siendo la caja actual; el viento sigue sin escudo (D16).
- **Plan B si falta tiempo:** cajas estiradas con `M_Building` (ventanas en el material, desvanecido incluido), sin piezas.

**Árboles:** el juego usa tronco y copa por separado (ISM `TreeTrunks` + `TreeCanopies`, y `DebrisMesh` + `DebrisMesh2` cuando vuela), así que el árbol **se modela en dos mallas**:
- `SM_Tree_Trunk` (pivote en la base).
- `SM_Tree_Canopy` (pivote en el centro; unos 3 m de diámetro, D38).
- `SM_Tree_Stump` (tocón, D37).
- La variedad sale de giro, escala y tinte por instancia; un segundo modelo de árbol, solo si da tiempo.

**Mallas del usuario en el juego (2026-11-28):** `/Game/Paraguas/Meshes/City/Props/`, **normalizadas** a la primitiva que sustituyen (caja de 100 con pivote en el centro, colisión `UCX_` = la primitiva de antes; script `export_props_game` en `ArtSource/City_Props.blend`). Si un Blueprint cambia la escala de un objeto, cambia su tamaño en pantalla igual que antes; si se quiere usar una malla a tamaño real, sale de `export_props` (ver §9).

**Lista de assets** (medidas en cm, tomadas de los placeholders el 2026-11-21 y **confirmadas por el usuario** tras ver los personajes en el juego (D69); escalas de `BP_CityGenerator`: papeleras ×1,2, buzones ×1,5, árboles ×1,2, señales ×1. «Ø» = diámetro; las cajas, ancho × fondo × alto):

| Asset | Malla(s) | Sustituye a | Medidas |
|---|---|---|---|
| Protagonista | `SK_Hero` + bufanda (en la misma malla) | `BodyMesh` (cilindro) | 176 de alto (cápsula r 34, media altura 88); el muñeco de prueba mide 174 |
| Paraguas | `SK_Umbrella` | `UmbrellaMesh` (cono) | cúpula Ø 129; mango 94; origen en la empuñadura (el de prueba, D55) |
| Peatón | `SK_Ped` (+ `SK_Ped_Wide` opcional) y accesorios `SM_Acc_*` | cuerpo cilíndrico + `HeadMesh` | 160 de alto (cápsula r 30, media altura 80); sombrero de prueba 24 × 24 × 10 |
| Edificio | `SM_Bld_Corner/Wall/Ground/Cornice/Roof` + decals `M_Decal_*` | cubos de `BP_CityGenerator` | calle 800, manzana 2400 (paso 3200, 3 × 3 celdas). Normales: planta de 340 a 680 por lado; alto de 5 a 10 plantas (1500–3000), o de 2 a 4 (600–1200) en el 25 %. Grandes: 60–95 % de la manzana, de 6 a 10 plantas (1800–3000). Plantas de 300 (D80) |
| Árbol | `SM_Tree_Trunk`, `SM_Tree_Canopy`, `SM_Tree_Stump` | ISM y tipo 3 de `BP_FlyingDebris` | tronco Ø 42 × 264; copa Ø 360 × 288, centro a 396 del suelo; tocón Ø 45 × 50 |
| Papelera | `SM_Bin` | `Bins` (cilindro) | Ø 60 × 108 (D69; antes Ø 75 × 135) |
| Buzón | `SM_Mailbox` | `Mailboxes` (caja) | 68 × 53 × 165 |
| Señal | `SM_Sign_Pole`, `SM_Sign_Plate` | `SignPoles`, `SignPlates` | poste Ø 12 × 260; placa 70 × 6 × 50, centro a 235 del suelo, girada 45° |
| Base (lo arrancado) | `SM_Base` | `Bases` | 30 × 30 × 50 |
| Alcantarilla | `SM_Manhole` | disco de `Manholes` | Ø 208 (radio 104 = radio de caída, D25, D69), disco plano; pozo falso de ladrillo en `M_LT_ManholeShaft` (D106) |
| Tapa de alcantarilla | `SM_ManholeCover` | tipo 2 de `BP_FlyingDebris` | Ø 208 × 8, igual que el agujero (colisión r 85, D69). Pivote en el centro: vuela a 90 del suelo, y la de pie sube 15 para rodar sin atravesarlo |
| Caja de cartón | `SM_Debris_Box` | tipo 0 | 60 × 50 × 40 (colisión r 35) |
| Cubo de basura | `SM_Debris_Bucket` | tipo 1 | Ø 60 × 80 (colisión r 40) |
| Meta | puerta del edificio (D58) | `BP_Goal` (puerta, H21) | se mide cuando se diseñe la puerta |

### 12.9 Preguntas abiertas de arte
- [x] **A1 — Edificios:** altos, con desvanecido al tapar al jugador → D47
- [x] **A2 — Kit:** por piezas con decals de normales; si no da tiempo, materiales → D48
- [x] **A3 — Estilo visual:** tormenta, paleta reducida y fría, referencia *Inside* algo más caricaturizado, texturas táctiles → D50 y §12.11
- [x] **A4 — Peatones:** sin paraguas; corren tapándose la cabeza o sujetándose el sombrero → D49
- [x] **A5 — Altura:** 5–10 plantas en general y algunos de 2–4 → D51. Con plantas de ~3 m: 6–12 m los bajos y 15–30 m los altos. La cámara está a unos 12 m de altura, así que muchos edificios la superan: el desvanecido es imprescindible.

### 12.10 Calendario propuesto (≈ 2 semanas, D46)
1. **Días 1–3, H14:** pipeline con un humano feo; el agente mide placeholders y monta `ABP_Human`, `MPC_Wind` y `M_Ground` de prueba.
2. **Resto de la semana 1, H15 y parte de H16:** protagonista final, suelo y kit de edificios.
3. **Semana 2, resto de H16 y H17:** árboles, mobiliario, voladores y peatones.
4. **Si va justo, recortar en este orden:** caída y resbalón de peatones → bolsos → decals sueltos → segundo árbol → `A_Brace` → plan B de edificios. El desvanecido **no se recorta**: con edificios altos es necesario para jugar. **No se recorta** la inclinación contra el viento ni el balanceo de los árboles (pilar 2).

### 12.11 Dirección artística (D50; sugerencias técnicas, la decisión es del usuario)
- **Luz de tormenta:** sin sol marcado. Luz de cielo (`SkyLight`) dominante, una direccional débil y fría, niebla de altura con niebla volumétrica para dar profundidad entre edificios.
- **Paleta con un LUT pintado:** la gradación de color del postproceso usa un LUT. Se puede sacar de un cuadro tuyo o pintarlo a mano, así toda la escena cae en tu paleta sin rehacer texturas. Más algo de grano y viñeta.
- **Legibilidad con paleta fría:** lo que importa para jugar necesita un **acento cálido** que destaque sobre lo gris: el paraguas del protagonista (como la camiseta roja de *Inside*), los portadores (D29), la meta y quizá las alcantarillas o los voladores peligrosos.
- **Lluvia que enseña el viento:** ver H18 y D53. Podría sustituir a las rayas de viento.
- **Superficies mojadas:** parámetro global `Wetness` en un MPC. Los materiales bajan la rugosidad y oscurecen el color; los charcos salen de una máscara en coordenadas de mundo en `M_Ground`. Es lo que más hace que parezca que llueve.
- **Texturas táctiles a partir de tus cuadros:**
  - Como **capa de detalle**: un cuadro (o un trozo) en grises se mezcla con el color y la rugosidad en coordenadas de mundo. Da variación de pincelada sin cambiar la paleta.
  - **Relieve real:** fotografiar un cuadro con empaste con luz rasante y sacar un mapa de normales. Da un relieve pictórico en paredes, suelo o ropa.
  - **Dentro del mundo:** carteles, escaparates o vallas publicitarias con tus cuadros, como decals (D48).
  - Si un cuadro no encaja de color, el LUT lo integra; si no encaja de forma, se queda como detalle sutil o se descarta.
- **Formas:** proporciones algo exageradas (cabezas un poco grandes, mobiliario robusto), con bordes biselados para que la luz los marque. Ni low poly facetado ni detalle realista.

## 13. Herramienta de diseño de nivel (D64, H21)

> **Para quien diseña el nivel sin agente.** Todo se ajusta en un panel; la ciudad se genera sola a partir de los números (no se colocan piezas a mano).

**Abrir el panel**
1. Abre el mapa `Content/Paraguas/Maps/L_City`.
2. En el Content Browser, clic derecho sobre `Content/Paraguas/Tools/EUW_LevelDesign` → **Run Editor Utility Widget**. Se abre como una pestaña que se puede acoplar.
3. Si dice «No hay BP_CityGenerator en el nivel abierto», abre `L_City` y pulsa **Regenerar ciudad**.

**Botones**
- **Regenerar ciudad:** vuelve a construir la ciudad con los valores actuales (normalmente no hace falta: al cambiar un valor se regenera sola).
- **Nueva semilla:** cambia `Seed` al azar y regenera; misma configuración, otro reparto.
- **Guardar todo:** guarda el nivel y `DA_GameTuning`. **Hay que guardar antes de cerrar o de pasar el proyecto.**
- **Jugar:** lanza una partida en el editor.

**Qué se puede tocar** (100 uu = 1 m; el jugador mide 68 uu de ancho)

| Grupo | Parámetro | Valor actual | Qué hace |
|---|---|---|---|
| Ciudad | `Seed` | 19566 | Semilla: cambia el reparto sin cambiar las proporciones |
| | `Blocks` | 38 | Manzanas por lado; el mapa mide `Blocks × Pitch` |
| | `Pitch` / `StreetWidth` | 3100 / 600 | Manzana + calle, y ancho de la calle |
| | `MinSide` / `MaxSide` | 340 / 680 | Lado de los edificios normales |
| | `MinHeight` / `MaxHeight` | 80 / 300 | Altura de los edificios normales |
| | `BigMinFrac` / `BigMaxFrac`, `BigMinHeight` / `BigMaxHeight` | 0,6 / 0,95, 240 / 400 | Edificio grande: parte de la manzana que ocupa y altura |
| | `HalvesMinFrac` / `HalvesMaxFrac` | 0,55 / 0,9 | Bloques alargados: parte de su media manzana |
| | `PlazaChance` / `BigChance` / `HalvesChance` | 0,05 / 0,3 / 0,15 | Probabilidad de plaza, edificio grande y dos bloques por manzana; el resto, celdas normales |
| | `EmptyChance` | 0,3 | Probabilidad de que una celda normal quede vacía |
| | `ManholeChance` / `ManholeRadius` | 0,6 / 104 (D69) | Alcantarillas: probabilidad y radio |
| Mobiliario | `FurnitureChance` / `BinShare` | 0,6 / 0,5 | Probabilidad de papelera o buzón en cada hueco de acera, y parte que son papeleras |
| | `TreeChance` / `SignChance` | 0,2 / 0,7 | Árboles en la acera y señales en las esquinas |
| | `BinScale` / `MailboxScale` / `TreeScale` / `SignScale` | 1 | Tamaño (1 = actual). Papeleras, buzones y señales arrancados vuelan con ese tamaño; los árboles voladores, no |
| Meta | `GoalMaxSetback` | 800 | Cuánto puede estar la fachada de la puerta separada de la acera |
| Partida (`DA_GameTuning`) | `TimeLimit` | 220 s | Cuenta atrás |
| | `GoalDistanceMin` / `GoalDistanceMax` | 50 000 / 56 000 | Distancia de la salida a la meta (500–560 m); la meta es una puerta al azar en ese anillo cada partida |
| | `GoalWalkInTime` | 1,2 s | Lo que tarda el prota en entrar por la puerta al ganar |

**Avisos**
- Con mapas muy grandes (`Blocks` alto) regenerar tarda unos segundos y puede bajar el rendimiento; medirlo jugando.
- Cuidado con poner la distancia de la meta mayor que medio mapa (`Blocks × Pitch / 2`): por el borde envolvente (D17) quedaría más cerca de lo que parece.
- Los power-ups y el resto de ajustes de juego están en `Content/Paraguas/Data/DA_GameTuning` (§4.4).
