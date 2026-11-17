# GDD — Shifting Winds (título provisional)

> **Para agentes:** este documento es la fuente de verdad del proyecto. Al empezar una sesión, lee primero **§0 Estado actual** y **§9 Registro de sesiones**. Al terminar, actualízalos. No tomes decisiones de diseño nuevas sin preguntar al usuario: propónlas y regístralas en **§8 Decisiones** solo cuando estén confirmadas.

---

## 0. Estado actual

| Campo | Valor |
|---|---|
| Hito activo | Ninguno: H13 cerrado; el siguiente hito está por decidir con el usuario |
| Proyecto | `ShiftingWinds.uproject` en `C:\Jerónimo\02_Videojuegos\Unreal\ShiftingWinds` |
| Siguiente tarea | Decidir el siguiente hito con el usuario |
| Bloqueos | Ninguno |
| Última actualización | 2026-11-17 |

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
| Shift Wind (si llevas la habilidad, H12) | Mantener Shift (izquierdo o derecho) | Mantener cualquier gatillo |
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
Todos los parámetros viven en un struct o Data Asset (`DA_GameTuning`) para poder ajustarlos en playtest sin buscar por los Blueprints. La columna *Valor actual* refleja el asset (sincronizada al empezar H11, 2026-11-17); los marcados con * los cambió el usuario en playtest.

| Parámetro | Valor actual | Notas |
|---|---|---|
| BaseSpeed | 400 uu/s | Velocidad propia del personaje |
| TurnRate | 270 °/s | Velocidad de giro hacia la dirección apuntada |
| Responsiveness | 4 | Interpolación de la velocidad (inercia) |
| WindStrength | 300 | Fuerza inicial al empezar la partida |
| StrengthMin / Max (ráfaga normal) | 220 / 380 | Rango de las ráfagas normales (H11; antes 200 / 400) |
| GustWeakChance / GustStrongChance | 0,15 / 0,15 | Probabilidad de ráfaga floja y fuerte en cada cambio; el resto (70 %) son normales (H11, D21) |
| GustWeakMin / Max | 100 / 180 | Rango de las ráfagas flojas (H11) |
| GustStrongMin / Max | 480 / 600 | Rango de las ráfagas fuertes: superan `BaseSpeed`, así que de cara te hacen retroceder (H11) |
| SideCatch | 0,6* | Viento recogido de canto (inicial: 0,4) |
| ChangeIntervalMin / Max | 3 s / 8 s | |
| MinAngleChange | 60° | |
| TransitionTime | 0,3 s | |
| bVaryStrength | true* | Si está activo, cada cambio elige fuerza en `[StrengthMin, StrengthMax]` (H2) |
| UmbrellaTiltMax | 25° | Inclinación máxima del paraguas hacia el lado del viento (H4) |
| UmbrellaShakeAmp / Freq | 6° / 12 Hz | Temblor del paraguas, escalado por `Catch` × fuerza relativa (H4) |
| TimeLimit | 220 s | Tiempo para llegar a la meta (H11; antes 90 s) |
| GoalDistanceMin / Max | 50 000 / 56 000 uu | Distancia en línea recta de la salida a la meta aleatoria (H11, D22) |
| *(ManholeFallRadius, eliminado)* | — | Desde H11 la caída usa el radio visible del disco (`ManholeRadius` = 130 en `BP_CityGenerator`), para jugador y peatones (D25) |
| FallDuration / FallRestartDelay | 0,7 s / 1,5 s | Animación de caída y espera hasta el reinicio automático (H8) |
| PushDecay | 3 | Amortiguación del empuje externo `PushVel` del jugador (H9) |
| PedestrianCount | 120 | Peatones que existen a la vez, siempre alrededor del jugador (H11, D23; antes 1000 repartidos por todo el mapa) |
| PedRecycleRadius | 6000 uu | Un peatón a más de esta distancia del jugador se recoloca en una calle entre `PedActiveRadius` y este radio (H11) |
| PedWalkSpeed / PedWindFactor | 400* uu/s / 1* | Paseo propio y fracción de la velocidad del viento que arrastra a los peatones (H9; inicial: 120 / 0,6) |
| PedTurnMin / Max | 2 s / 5 s | Cada cuánto cambia de dirección un peatón (H9) |
| PedPushSpeed / PedPushCooldown | 600* uu/s / 0,6 s | Empujón al jugador al chocar y espera entre empujones del mismo peatón (H9; inicial: 450) |
| PedManholeInterval | 0,1 s | Cada cuánto mira un peatón activo si ha pisado una alcantarilla (antes en cada fotograma; rendimiento, H13) |
| PedActiveRadius / PedLODInterval | 3500 uu / 0,25 s | LOD de peatones: solo se simulan del todo los que están en este radio; se revisa cada intervalo (H9) |
| DebrisMaxCount | 80* | Número máximo de objetos voladores activos a la vez (H10; inicial: 20). Los arrancados (H13) se crean aunque se supere, pero cuentan como activos: mientras haya muchos, no aparecen voladores nuevos |
| DebrisInterval | 0,5 s* | Cada cuánto se intenta crear un objeto (H10; inicial: 1,2) |
| DebrisSpawnDistance / DebrisSpread | 2000 / 1500 uu | Aparecen a esta distancia del jugador, en el lado del que sopla el viento, con este desvío lateral (H10) |
| DebrisHeight | 90 uu | Altura de vuelo (la del jugador, fija por el bloqueo al plano XY) (H10) |
| DebrisDespawnDistance / DebrisLifetime | 4500 uu / 40 s | Desaparecen al alejarse esta distancia del jugador o al pasar este tiempo (H10) |
| DebrisWeightLight / Medium / Heavy | 2 / 4 / 6* | Peso de cada tipo; escala el empuje y la masa (H10; inicial: 1 / 2 / 3) |
| DebrisSpeedLight / Medium / Heavy | 1,7 / 1,3 / 1,0* | Velocidad objetivo respecto a la del viento según el tipo (H10; inicial: 1,4 / 1,0 / 0,7). Desde H13, «Heavy» es la tapa de alcantarilla |
| DebrisWindResponse | 1,5 | Lo rápido que el viento lleva a los objetos a su velocidad objetivo (H10) |
| DebrisMaxSpeed | 1200 uu/s* | Velocidad máxima de un objeto (H10; inicial: 900) |
| DebrisMassPerWeight | 10 kg | Masa física por unidad de peso, para los choques entre objetos (H10) |
| DebrisBounce | 0,7 | Restitución del rebote (0 = sin rebote, 1 = rebote perfecto) (H10) |
| DebrisPushPerWeight | 350 uu/s* | Empujón al jugador o a un peatón por unidad de peso (H10; inicial: 250) |
| DebrisHitMinSpeed / DebrisHitCooldown | 100 uu/s / 0,3 s | Velocidad mínima de choque para empujar y espera entre empujones del mismo objeto (H10) |
| DebrisHugeChance | 0,1* | Probabilidad de que un objeto nuevo sea un árbol volador (H11, D26; desde H13 es el árbol, D39; inicial: 0,1) |
| DebrisHugeRadius | 150 uu | Radio de la esfera física y de la copa del árbol volador (3 m de diámetro, D38); vuela con el centro a radio + 10 (H13; antes 200, el contenedor) |
| DebrisWeightHuge / DebrisSpeedHuge | 10 / 1,0* | Peso (empuje 350 × 10) y velocidad relativa al viento del árbol (H11; inicial: 0,6) |
| DebrisPushHugeMult | 0,6 | Multiplica el empujón del árbol volador: 350 × 10 × 0,6 = 2100 en vez de 3500 (H13, a petición del usuario) |
| DebrisBounceHuge | 1,0 | Restitución del árbol contra los edificios; contra lo demás usa `DebrisBounce` (H13, D40) |
| CoverRollChance | 0,5 | Probabilidad de que una tapa de alcantarilla ruede de canto; si no, gira plana como un disco (H13, D41) |
| UprootRadius | 3500 uu | Solo se arranca el mobiliario a menos de esta distancia del jugador (H13, D36) |
| UprootChanceBin / Mailbox / Sign / Tree | 0,4 / 0,25 / 0,2 / 0,1 | Probabilidad de arranque de cada objeto fijo cercano en una ráfaga fuerte (≥ `GustStrongMin`) o de Shift Wind (H13, D36) |
| DebrisWeightBin / Mailbox / Sign | 4 / 5 / 6 | Peso al volar de lo arrancado; el árbol usa `DebrisWeightHuge` (H13, D39) |
| DebrisSpeedBin / Mailbox / Sign | 1,3 / 1,15 / 1,0 | Velocidad relativa al viento de lo arrancado (H13; elegidas por peso, entre las de 4 y 6) |
| CullDistanceProps / Trees / Buildings | 5000 / 6000 / 7000 uu | Distancia a la cámara a partir de la cual no se dibujan las instancias de mobiliario (papeleras, buzones, alcantarillas, señales, tocones y bases), árboles y edificios. Se aplica en BeginPlay (H13, rendimiento). Con la cámara a 14 m y −60° solo se ve hasta unos 30 m |
| PickupChance / PickupTimeShare | 0,083 / 0,5 | Probabilidad de que un peatón (al aparecer o recolocarse) lleve power-up, y fracción de esos que son de tiempo; el resto son Shift Wind (H12) |
| PickupTouchRadius | 100 uu | Distancia en planta para coger el power-up de un peatón (H12) |
| TimeBonus / PopupDuration | 15 s / 1,5 s | Tiempo que suma el power-up y duración del número flotante (H12) |
| ShiftSlowMo / ShiftMaxHold / ShiftGustStrength | 0,2 / 3 s / 600 | Velocidad del mundo en tiempo bala, tiempo máximo de pulsación (real) y fuerza de la ráfaga final (H12) |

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
| D11 | 2026-11-16 | Tras el playtest de H5, la mecánica divierte. **Objetivo de partida:** llegar a la meta antes de que se acabe un tiempo límite |
| D12 | 2026-11-16 | **Ambientación:** gran ciudad moderna. Obstáculos: **edificios** (cubos de 5 a 10 veces el tamaño del jugador), **alcantarillas** en las que se puede caer, **peatones** arrastrados por el viento (empujan, no matan), **objetos voladores** que empujan con más o menos fuerza según su peso, y **mobiliario urbano fijo** (papeleras, buzones…) |
| D13 | 2026-11-16 | **Fallo:** caer en un peligro (alcantarilla) o agotar el tiempo **reinicia el nivel** |
| D14 | 2026-11-16 | **Estructura:** un único mapa grande |
| D15 | 2026-11-16 | **Edificios:** planta de 5 a 10 veces el ancho del jugador (≈ 340–680 uu de lado; la cápsula mide 68 uu) y **bajos, como un corte en sección**, para no tapar al jugador con la cámara |
| D16 | 2026-11-16 | Los edificios **no hacen de escudo** contra el viento; el viento sigue siendo global (D3). Se replantea si queda mal |
| D17 | 2026-11-16 | *(Provisional, hay que probarlo)* **Bordes del mapa:** al llegar a un borde, el jugador aparece en el borde contrario (mapa envolvente) |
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
| D29 | 2026-11-17 | **Portadores:** 1 de cada 12 peatones lleva un power-up (mitad tiempo, mitad Shift Wind); se ve porque le brilla la cabeza (dorada o cian). Se coge al tocarlo. Si ya llevas Shift Wind, el peatón conserva la suya |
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
| D18 | 2026-11-16 | **Indicador de meta en pantalla:** flecha en el borde que apunta a la meta cuando está fuera de pantalla, y marcador sobre ella cuando se ve; los dos con la distancia en metros. Apunta **en línea recta**, sin tener en cuenta el atajo por los bordes envolventes (cambio pedido por el usuario; interruptor `bMarkerUsesWrap` en `BP_HUD_Paraguas`, apagado) |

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

## 10. Convenciones técnicas
- **Carpetas:** `Content/Paraguas/{Blueprints, Input, Data, Maps, Materials, Meshes, VFX, Audio, UI}`
- **Prefijos:** `BP_` Blueprint, `BPI_` interfaz, `IA_`/`IMC_` input, `DA_` data asset, `S_` struct, `C_` curva, `L_` mapa, `M_`/`MI_` material, `NS_` Niagara, `SFX_` audio, `WBP_` widget.
- **Blueprints y agentes:** el editor de Unreal tiene instalado un plugin que conecta al agente con el editor mediante un servidor. **El agente crea y edita Blueprints directamente** a través de esa conexión. Antes de trabajar, comprueba que el editor está abierto y el servidor conectado. Si no hay conexión, pídele al usuario que lo arranque; no pases a dar instrucciones manuales sin avisar. Al terminar, el agente actualiza este GDD con lo que quedó hecho.
- **Tuning:** ningún número mágico en los Blueprints; todo sale de `DA_GameTuning`.

## 11. Preguntas abiertas y backlog (sin decidir)
- [ ] Duración de la jam y fecha de entrega
- [ ] ¿Equipo o en solitario? ¿Quién hace el arte y el sonido?
- [x] Objetivo de partida → D11
- [ ] Acción de **cerrar el paraguas** (propuesta: cerrado, el viento casi no afecta pero vas más lento)
- [x] Obstáculos y peligros → D12. Sin decidir: ¿zonas de refugio contra el viento (detrás de edificios)?
- [x] Estructura → D14 (un mapa grande). Bordes → D17 (envolvente, provisional)
- [x] Valor de `TimeLimit` y tamaño del mapa → D20 (provisional, se reajusta en el segundo playtest)
- [x] Tamaño de los edificios → D15
- [x] ¿Escudo de viento? → D16 (no, por ahora)
- [x] Orden de los hitos H6–H11 → aceptado por el usuario
- [ ] Estilo visual y nombre final del juego
- [ ] ¿Se mantiene alguna flecha de viento en el HUD final?
- [x] Preguntas de H13 (umbral, probabilidades, colocación, pesos, hueco, contenedor, rebote, tapa) → D36–D41
