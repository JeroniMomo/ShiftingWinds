# GDD — Shifting Winds (título provisional)

> **Para agentes:** este documento es la fuente de verdad del proyecto. Al empezar una sesión, lee primero **§0 Estado actual** y **§9 Registro de sesiones**. Al terminar, actualízalos. No tomes decisiones de diseño nuevas sin preguntar al usuario: propónlas y regístralas en **§8 Decisiones** solo cuando estén confirmadas.

---

## 0. Estado actual

| Campo | Valor |
|---|---|
| Hito activo | **H5 — Playtest y ajuste (punto de decisión)** |
| Proyecto | `ShiftingWinds.uproject` en `C:\Jerónimo\02_Videojuegos\Unreal\ShiftingWinds` |
| Siguiente tarea | H5: el usuario juega, ajusta `DA_GameTuning` y cuenta qué se siente bien o mal; se anota en §9 |
| Bloqueos | Ninguno |
| Última actualización | 2026-11-16 |

---

## 1. Resumen

- **Jam / tema:** game jam con tema *shift*, interpretado como *wind shift* (cambio de viento).
- **Motor:** Unreal Engine 5.8, solo **Blueprints**.
- **Género:** acción/habilidad top-down en 3D.
- **Premisa:** un personaje con un paraguas abierto avanza sin parar hacia donde apunta. Un viento global cambia de dirección sin avisar y empuja el paraguas como si fuera una vela. El jugador tiene que leer el viento y corregir el rumbo para avanzar.
- **Alcance actual:** solo la mecánica básica en un mapa abierto de prueba. El objetivo de partida (probablemente llegar a un punto en un tiempo límite) se decidirá cuando el movimiento resulte divertido.

## 2. Pilares

1. **Una sola decisión, bien sentida:** el jugador solo elige hacia dónde apuntar. Toda la profundidad sale de cómo interactúa eso con el viento.
2. **El viento se lee:** aunque los cambios no se avisan, el estado actual del viento tiene que entenderse de un vistazo (VFX, SFX y animación).
3. **Adaptarse, no memorizar:** los cambios son aleatorios, así que la habilidad está en reaccionar.

## 3. Controles

| Acción | Teclado + ratón | Mando |
|---|---|---|
| Apuntar / dirección | Posición del cursor proyectada sobre el suelo | Stick izquierdo |
| (Futuro) Cerrar paraguas | Por definir | Por definir |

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
Todos los parámetros viven en un struct o Data Asset (`DA_GameTuning`) para poder ajustarlos en playtest sin buscar por los Blueprints.

| Parámetro | Valor inicial | Notas |
|---|---|---|
| BaseSpeed | 400 uu/s | Velocidad propia del personaje |
| TurnRate | 270 °/s | Velocidad de giro hacia la dirección apuntada |
| Responsiveness | 4 | Interpolación de la velocidad (inercia) |
| WindStrength / Min / Max | 300 / 200 / 550 | Con más de BaseSpeed, el viento de cara te hace retroceder |
| SideCatch | 0.4 | Viento recogido de canto |
| UmbrellaTiltMax | 25° | Inclinación máxima del paraguas hacia el lado del viento (H4) |
| UmbrellaShakeAmp / Freq | 6° / 12 Hz | Temblor del paraguas, escalado por `Catch` × fuerza relativa (H4) |
| bVaryStrength | false | Si está activo, cada cambio elige fuerza en `[StrengthMin, StrengthMax]` (H2) |
| ChangeIntervalMin / Max | 3 s / 8 s | |
| MinAngleChange | 60° | |
| TransitionTime | 0.3 s | |

## 5. Cámara y mundo
- Cámara top-down con ángulo fijo (~-60° de pitch) en SpringArm, **sin rotación**, para que el jugador tenga referencias de dirección estables. Seguimiento suave (`CameraLag`).
- **Mapa de prueba:** plano grande y abierto en todas direcciones, con una cuadrícula o props repetidos para percibir la velocidad y la deriva. Los límites se resuelven más adelante; de momento, paredes invisibles lejanas.

## 6. Legibilidad del viento (crítico, porque no hay aviso)
Al no haber aviso, el jugador tiene que poder ver el viento **en todo momento** y notar el cambio **en el instante**:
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
- [ ] Sesiones de juego con el usuario; ajustar `DA_GameTuning`
- [ ] Anotar en §9 qué se siente bien o mal
- [ ] **Decisión con el usuario:** ¿la mecánica divierte? Si es así, se define el objetivo y se planifican H6+ (ver §11)

## 8. Decisiones confirmadas

| # | Fecha | Decisión |
|---|---|---|
| D1 | 2026-11-16 | UE 5.8, solo Blueprints, top-down |
| D2 | 2026-11-16 | Movimiento constante hacia la dirección apuntada; el paraguas apunta en la misma dirección |
| D3 | 2026-11-16 | Viento global único para todo el mapa |
| D4 | 2026-11-16 | Interacción de tipo **vela**: a favor acelera, de cara frena o empuja atrás, lateral desvía |
| D5 | 2026-11-16 | Control: **ratón (cursor) + stick de mando**, con velocidad de giro limitada |
| D6 | 2026-11-16 | Cambios de viento **aleatorios y sin aviso previo** (con transición corta) |
| D7 | 2026-11-16 | **Cerrar el paraguas queda para más adelante**, fuera de la mecánica básica |
| D8 | 2026-11-16 | Mapa abierto de prueba; el objetivo de partida se decidirá tras el playtest |
| D9 | 2026-11-16 | Control de versiones: git + Git LFS local (`.uasset`, `.umap` y binarios fuente en LFS), sin remoto por ahora |
| D10 | 2026-11-16 | El modelo de vela (§4.3) se aplica **asignando `Velocity`** al CharacterMovementComponent en cada Tick, con fricción y frenado a 0. Se revisará si da problemas con colisiones cuando haya obstáculos |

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

## 10. Convenciones técnicas
- **Carpetas:** `Content/Paraguas/{Blueprints, Input, Data, Maps, Materials, Meshes, VFX, Audio, UI}`
- **Prefijos:** `BP_` Blueprint, `BPI_` interfaz, `IA_`/`IMC_` input, `DA_` data asset, `S_` struct, `C_` curva, `L_` mapa, `M_`/`MI_` material, `NS_` Niagara, `SFX_` audio, `WBP_` widget.
- **Blueprints y agentes:** el editor de Unreal tiene instalado un plugin que conecta al agente con el editor mediante un servidor. **El agente crea y edita Blueprints directamente** a través de esa conexión. Antes de trabajar, comprueba que el editor está abierto y el servidor conectado. Si no hay conexión, pídele al usuario que lo arranque; no pases a dar instrucciones manuales sin avisar. Al terminar, el agente actualiza este GDD con lo que quedó hecho.
- **Tuning:** ningún número mágico en los Blueprints; todo sale de `DA_GameTuning`.

## 11. Preguntas abiertas y backlog (sin decidir)
- [ ] Duración de la jam y fecha de entrega
- [ ] ¿Equipo o en solitario? ¿Quién hace el arte y el sonido?
- [ ] Objetivo de partida (candidato: llegar a un lugar concreto en un tiempo límite)
- [ ] Acción de **cerrar el paraguas** (propuesta: cerrado, el viento casi no afecta pero vas más lento)
- [ ] Obstáculos, zonas de refugio contra el viento y peligros (agua, vacío…)
- [ ] Límites del mapa y estructura (un mapa grande o varios niveles)
- [ ] Estilo visual y nombre final del juego
- [ ] ¿Se mantiene alguna flecha de viento en el HUD final?
