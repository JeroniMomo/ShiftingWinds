# Lista de sonidos — Shifting Winds (H24)

Todos los sonidos ya existen en el juego como **placeholder** (pitidos y ruidos generados por script) y ya están conectados a su momento. Para poner el sonido bueno **no hay que tocar ningún Blueprint**: basta con sustituir el archivo.

## Cómo sustituir un sonido

1. Exporta el sonido como **WAV** (48 kHz, 16 o 24 bit; mono para efectos, estéreo si quieres para la música y los ambientes).
2. Ponle **exactamente el mismo nombre** que el de la tabla (p. ej. `SFX_PlayerHit.wav`).
3. Cópialo encima del que hay en `Content/Paraguas/Audio/` (ahí están los `.wav` de los placeholders).
4. En el editor sale un aviso «Se han detectado cambios… ¿importarlos?» → **Importar**. Si no sale: clic derecho en el asset en el Content Browser → **Reimportar**.
5. El asset conserva su Sound Class, su loop y su límite de voces. No hace falta nada más.

Las fuentes de los placeholders y el script que los genera están en `ArtSource/Audio/Placeholder/` y `ArtSource/Audio/Tools/gen_placeholders.ps1`.

**Leyenda:**
- *Varía*: el juego cambia un poco el tono y el volumen cada vez que suena (para que no canse).
- *Máx.*: cuántas copias pueden sonar a la vez; las demás se cortan.
- *Distancia*: baja de volumen si pasa lejos del prota: a todo volumen hasta 5 m, y luego cae deprisa (a 15 m, ~45 %; a 25 m, ~10 %; a 35 m ya no se oye). Se ajusta en `DA_GameTuning` › *Audio*: `SfxHearNear` (500), `SfxHearFar` (3500) y `SfxFalloffPower` (2: más alto = cae más deprisa; 1 = en línea recta).

## Mezcla: subir y bajar niveles

Hay **dos mandos que se multiplican**: el del **grupo** y el de **cada sonido**. Todo se oye cambiar al momento, también jugando en PIE.

**Grupos** (*Sound Classes*, en `Content/Paraguas/Audio/`). Ábrelo con doble clic y cambia **Properties › Volume** (1 = como está; 0,5 = la mitad; puede pasar de 1):

| Grupo | Qué lleva | Sonidos |
|---|---|---|
| `SC_Music` | Los 8 bloques de música | 8 |
| `SC_Ambient` | Viento de fondo (5 pistas), lluvia y aleteo del paraguas | 7 |
| `SC_Wind` | Ráfagas (12) y aviso de ráfaga | 13 |
| `SC_Hits` | Choques de voladores, choque del prota, arrancar mobiliario y caída por alcantarilla | 41 |
| `SC_Powerups` | Coger y usar power-ups, fin de power-up, «+15», paraguas abrir/cerrar (también el clic y el atrás de los menús) y tiempo bala | 28 |
| `SC_UI` | Menús (empezar partida, slider), finales, iris, reloj vibrando y tic de los últimos segundos | 9 |
| `SC_Footsteps` | Pasos de Ito (2026-11-30) | 7 |

Todos los grupos menos `SC_Music` cuelgan de `SC_SFX` (slider *Effects* de opciones); `SC_Music` cuelga del slider *Music*. Los sliders siguen mandando por encima.

**Cada sonido** (el asset del sonido, campo **Sound › Volume**). Para verlos todos en una sola tabla:
1. En el Content Browser, abre `Content/Paraguas/Audio` y activa la vista de subcarpetas (o busca `SFX_`).
2. Filtra por **Sound Wave**, selecciónalos todos (Ctrl+A).
3. Clic derecho › **Acciones de recursos › Edición en bloque mediante matriz de propiedades** (*Bulk Edit via Property Matrix*).
4. En el panel de la derecha, fija (icono de chincheta) **Volume** y **Sound Class Object**: queda una tabla con una fila por sonido. Cambia el número de la columna *Volume* (1 = como está).

Lo mismo sirve para los grupos: selecciona los `SC_` y abre la matriz.

**Reverb al salir:** al pulsar *Play again*, *Restart* o *Main menu* (y al caer por una alcantarilla), la música, el viento y la lluvia se apagan en 0,8 s dentro de una reverb grande y la pantalla se queda en negro 1 s más para oír la cola. Se ajusta en `DA_GameTuning` › *Audio*: `ExitHold` (espera extra, 1 s), `ExitReverbDecay` (largo de la cola, 3,5 s) y `ExitReverbWet` (cantidad de reverb, 0,7). El tiempo del apagado está en `Audio/SCM_Exit` (`FadeInTime`, 0,8 s).

## Ambiente

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [x] | `SFX/Wind/SFX_WindLoop_1–5` | Viento de fondo, siempre; el volumen sigue la fuerza del viento. **En cada cambio de viento pasa a otra de las 5 pistas, nunca la misma seguida**, con un fundido cruzado de `WindTrackFade` (0,75 s) | Sí | 17–21 s | SFX | Tono leve | Fuente: `ArtSource/Audio/SFX/Viento/Viento 1–5` |
| [x] | `SFX/Wind/SFX_WindGust_1–12` | Ráfaga: cambio de viento, Shift Wind y ráfagas de los menús. **Una de las 12 al azar** cada vez | No | 2,5–3,5 s | SFX | Tono | Máx. 2 por variante. Fuente: `Cambio VIento/Cambio 1–12` |
| [x] | `SFX_RainLoop` | Lluvia de fondo, siempre (menús y partida) | Sí | 306 s | SFX | No | Volumen en `DA_GameTuning` › `RainVolume`. Fuente: `ArtSource/Audio/SFX/Lluvia.wav` |

## Prota

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [ ] | `SFX_UmbrellaFlap` | Siempre; el volumen sigue la fuerza del viento (aleteo del paraguas) | Sí | 1–3 s | SFX | No | `FlapVolume` |
| [x] | `SFX/Footsteps/SFX_Footstep_1–7` | Un paso al azar en cada notify `AN_Footstep` de las animaciones de Ito (**hay que colocar los notifies a mano**: ver abajo) | No | 0,8–1,9 s | SFX (`SC_Footsteps`) | Variante + tono | Fuente: `Pasos`. Lista `FootstepSounds` de `BP_PlayerCharacter` |
| [x] | `SFX/Umbrella/SFX_UmbrellaClose_1–2` | Cerrar el paraguas: al empezar Shift Wind y el **atrás** de los menús | No | ~1,7 s | SFX (`SC_Powerups`) | Variante + tono | Fuente: `Paraguas/Cerrar paraguas` |
| [x] | `SFX/Umbrella/SFX_UmbrellaOpen_1–2` | Abrir el paraguas: al soltar la ráfaga de Shift Wind y el **clic** de los menús | No | ~1,7 s | SFX (`SC_Powerups`) | Variante + tono | Fuente: `Paraguas/Abrir paraguas`. En los menús, lista `MenuSounds` de `BP_PC_Paraguas` |

**Pasos por animación:** el MCP no puede editar los notifies de las animaciones, así que se colocan a mano: abre `A_Walk`, `A_Run` y `A_WalkSide` (`Meshes/Characters/Human`), y en la pista *Notifies* clic derecho en el fotograma en que apoya cada pie › **Add Notify › AN_Footstep**. Las animaciones las comparten los peatones, pero el notify solo suena con Ito.
| [ ] | `SFX_PlayerHit` | Al chocar con un peatón o un volador (cualquier empujón al prota) | No | 0,2–0,4 s | SFX | Sí | Máx. 2 |
| [ ] | `SFX_ManholeFall` | Al caer por una alcantarilla | No | ~1 s | SFX | No | |

## Peatones

Los peatones usan el **golpe de peatón** (`SFX_DebrisHit_Pedestrian_1–23`, ver *Choques de voladores*): suena cuando les golpea un volador, cuando chocan con el prota y cuando caen por una alcantarilla. El gritillo de prueba (`SFX_PedScream`) se quitó el 2026-11-30. **Si el peatón lleva power-up y el prota se lo quita, suena el de coger power-up en vez del golpe** (y tampoco suena el golpe durante 1 s después de cogerlo).

**Espaciales:** los golpes de voladores y de peatones suenan a izquierda o derecha según dónde estén respecto a Ito (el oyente va en Ito, girado como la cámara; a menos de 1,5 m suenan centrados, y de 1,5 a 4,5 m pasan poco a poco a estéreo). El volumen por distancia sigue igual. El resto de sonidos (arrancar mobiliario, alcantarilla, power-ups, UI) no se espacializa.

## Choques de voladores

Suena el del objeto que choca (contra lo que sea: edificio, otro objeto, prota). Si choca contra un peatón, suena el de «peatón». Cada golpe elige **una variante al azar** de las de su objeto y cambia un poco el tono.

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [x] | `SFX/DebrisHit/SFX_DebrisHit_Box_1–4` | Choca una caja | No | ~2 s | SFX | Variante + tono | Fuente: `Golpe Caja` |
| [x] | `SFX/DebrisHit/SFX_DebrisHit_Bucket_1–6` | Choca el cubo que aparece ya volando | No | ~0,8 s | SFX | Variante + tono | Fuente: `Papelera volando` |
| [x] | `SFX/DebrisHit/SFX_DebrisHit_Bin_1–6` | Choca la papelera de la calle (arrancada) | No | ~0,8 s | SFX | Variante + tono | Fuente: `Papelera estatica` |
| [x] | `SFX/DebrisHit/SFX_DebrisHit_Mailbox_1–6` | Choca un buzón | No | ~0,9 s | SFX | Variante + tono | Fuente: `Buzon` |
| [x] | `SFX/DebrisHit/SFX_DebrisHit_Cover_1–6` | Choca una tapa de alcantarilla | No | ~1,1 s | SFX | Variante + tono | Fuente: `Tapa Alcantarilla` |
| [x] | `SFX/DebrisHit/SFX_DebrisHit_Sign_1–6` | Choca una señal | No | 1,5–2,3 s | SFX | Variante + tono | Fuente: `Señal` |
| [x] | `SFX/DebrisHit/SFX_DebrisHit_Tree_1–6` | Choca un árbol volador | No | ~2 s | SFX (`SC_Hits`) | Variante + tono | Fuente: `Arboles` |
| [x] | `SFX/DebrisHit/SFX_DebrisHit_Pedestrian_1–23` (sin el 4: 22) | Golpe a un peatón: cuando lo golpea un volador, **cuando choca con el prota** y **cuando cae por una alcantarilla** | No | ~1,3 s | SFX (`SC_Hits`) | Variante + tono | Fuente: `Pedestrians`. El choque con el prota y la caída usan la lista `PedHitSounds` de `BP_Pedestrian` |

El volumen sube con la velocidad del golpe; por debajo de `DebrisSfxMinSpeed` no suena y el mismo objeto no repite antes de `DebrisSfxCooldown`. Máx. 2 copias por variante.

**Añadir o quitar variantes:** en `BP_FlyingDebris` (valores por defecto), `HitSounds` es la lista de todas las variantes seguidas, por objeto, en este orden: caja, cubo, tapa, árbol, papelera, buzón, señal y peatón. `HitStart` dice en qué posición empieza cada objeto y `HitCount` cuántas tiene. Ahora: inicio 0, 4, 10, 16, 22, 28, 34, 40 y cantidad 4, 6, 6, 6, 6, 6, 6, 22 (62 sonidos en total). **Para quitar un sonido de peatón:** borrarlo de `HitSounds` (están al final) y de `PedHitSounds` en `BP_Pedestrian`, y bajar el último número de `HitCount`; para otros objetos, además hay que bajar en 1 los `HitStart` de los objetos que van detrás.

## Arrancar mobiliario (ráfaga fuerte o Shift Wind)

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [ ] | `SFX_Uproot_Tree` | Se arranca un árbol | No | ~1 s | SFX | Sí | Máx. 2, distancia |
| [ ] | `SFX_Uproot_BinMailbox` | Se arranca una papelera o un buzón | No | ~0,6 s | SFX | Sí | Máx. 3, distancia |
| [ ] | `SFX_Uproot_Sign` | Se arranca una señal | No | ~0,6 s | SFX | Sí | Máx. 2, distancia |

## Power-ups

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [x] | `SFX/PowerUps/SFX_PickPowerUp_1–6` | Coger cualquier power-up (al quitárselo al peatón) | No | ~3,5 s | SFX (`SC_Powerups`) | Variante + tono | Fuente: `Pick Power Up`. Lista `PickSounds` |
| [x] | `SFX/PowerUps/SFX_UseTime_1–3` | Usar Tiempo (+15 s) | No | ~3,5 s | SFX (`SC_Powerups`) | Variante + tono | Fuente: `Tiempo`. `UseTimeSounds` |
| [x] | `SFX/PowerUps/SFX_UseFreeze_1–3` | Usar Quietos (stop) | No | ~2,4 s | SFX (`SC_Powerups`) | Variante + tono | Fuente: `Stop`. `UseFreezeSounds` |
| [x] | `SFX/PowerUps/SFX_UseLight_1–3` | Usar Ligero | No | ~2,3 s | SFX (`SC_Powerups`) | Variante + tono | Fuente: `Ligero`. `UseLightSounds` |
| [x] | `SFX/PowerUps/SFX_UsePush_1–4` | Usar Empuje (estornudo). **El empujón sale hacia el primer cuarto del sonido** | No | 1,4–1,6 s | SFX (`SC_Powerups`) | Variante + tono | Fuente: `Empujon`. `UsePushSounds`; el momento del empujón de cada variante, en `UsePushDelays` (0,40 / 0,37 / 0,43 / 0,43 s): súbelo o bájalo para cuadrarlo con el «¡chús!» |

Las listas están en los valores por defecto de `BP_PlayerCharacter` (categoría *PowerUps*). Los placeholders `SFX_Pickup_*` y `SFX_PushBlast` se borraron el 2026-11-30.

## UI

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [x] | *(abrir paraguas)* | Pulsar un botón de menú: `SFX_UmbrellaOpen_1–2` (ver *Prota*) | No | ~1,7 s | SFX (`SC_Powerups`) | Tono | Sustituye a `SFX_UI_Click` (borrado) |
| [x] | *(cerrar paraguas)* | Volver atrás desde Opciones: `SFX_UmbrellaClose_1` | No | ~1,7 s | SFX (`SC_Powerups`) | Tono | Sustituye a `SFX_UI_Back` (borrado) |
| [ ] | `SFX_UI_StartGame` | Empieza la partida (Play, Play again, Restart) | No | ~0,8 s | SFX | No | |
| [ ] | `SFX_UI_Victory` | Pantalla de victoria | No | 1–2 s | SFX | No | Jingle |
| [ ] | `SFX_UI_LoseTime` | Pantalla de derrota por tiempo | No | 1–2 s | SFX | No | Jingle |
| [ ] | `SFX_UI_LoseManhole` | Derrota por alcantarilla (cuando se cierra el iris) | No | ~1 s | SFX | No | Jingle |

## Propuestos por el agente (no estaban en la lista; ya conectados, se pueden quitar)

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [ ] | `SFX_WindWarning` | Aviso de ~1 s de las rayas antes de un cambio de viento (D107) | No | ~1 s | SFX | No | Que «se acerque» y acabe en la ráfaga |
| [ ] | `SFX_SlowMoIn` | Entra el tiempo bala | No | ~0,7 s | SFX | No | |
| [ ] | `SFX_SlowMoOut` | Sale el tiempo bala | No | ~0,5 s | SFX | No | |
| [ ] | `SFX_TimeBonusArrive` | El «+15» llega al timer | No | ~0,3 s | SFX | No | |
| [ ] | `SFX_TimerTick` | Tic cada segundo en los últimos 10 s | No | < 0,1 s | SFX | No | `TimerTickSeconds` |
| [ ] | `SFX_IrisClose` | Se cierra el iris (victoria, derrota, alcantarilla) | No | ~0,6 s | SFX | No | |
| [ ] | `SFX_IrisOpen` | Se abre el iris en la secuencia de inicio | No | ~0,6 s | SFX | No | |
| [ ] | `SFX_ClockShake` | Reloj vibrando: secuencia de inicio y derrota por tiempo | Sí | ~1 s | SFX | No | |
| [ ] | `SFX_PowerupEnd` | Se acaba Quietos o Ligero | No | ~0,3 s | SFX | No | |
| [ ] | `SFX_UI_Slider` | Mover un slider de volumen (para oír el nivel) | No | < 0,1 s | SFX | No | Máx. 1 |

## Música (para el músico)

La música va **por bloques** (D114): trozos del tema que se encadenan uno detrás de otro, sin corte, justo en el cambio de compás.

- **Bloque 0:** suena en el menú principal, repitiéndose. Al pulsar Play sigue sonando hasta que termina.
- **Bloque 1:** entra justo al acabar el bloque 0. Al reiniciar (Play again, Restart o caída por alcantarilla) la música empieza directamente aquí.
- **Bloques 2–7:** después del 1, los **dos primeros** salen al azar solo de entre el **3, el 5 y el 7**, sin repetir. A partir de ahí, al azar entre el 2 y el 7, sin repetir el mismo dos veces seguidas. Se ajusta en `DA_GameTuning` › *Musica*: `MusicIntroPool` (3, 5, 7) y `MusicIntroCount` (2).

Fuentes en `ArtSource/Audio/Music/` (los WAV tal como llegaron, `BLOQUE0–7.wav`); assets en `Content/Paraguas/Audio/Music/`.

| Hecho | Asset | Papel | Compases | Duración | Sound Class |
|---|---|---|---|---|---|
| [x] | `SFX_Music_Block0` | Menú (se repite) y entrada a la partida | 8 | 16,70 s | Music |
| [x] | `SFX_Music_Block1` | Siempre el primero de la partida | 16 | 33,39 s | Music |
| [x] | `SFX_Music_Block2` | Al azar | 16 | 33,39 s | Music |
| [x] | `SFX_Music_Block3` | Al azar | 16 | 33,39 s | Music |
| [x] | `SFX_Music_Block4` | Al azar | 16 | 33,39 s | Music |
| [x] | `SFX_Music_Block5` | Al azar | 16 | 33,39 s | Music |
| [x] | `SFX_Music_Block6` | Al azar | 16 | 33,39 s | Music |
| [x] | `SFX_Music_Block7` | Al azar | 16 | 33,39 s | Music |

**Formato de los bloques:**
- Todos al mismo tempo y compás: **115 BPM, 4/4**. Cada bloque dura un **número entero de compases** (pueden ser distintos entre bloques).
- Sin loop dentro del archivo: el juego pone el siguiente bloque en el compás exacto en que acaba el anterior.
- Las colas (reverb, platos) se cortan al final del archivo; si se quiere que «sigan» sobre el bloque siguiente, mejor dejarlas dentro del bloque.
- WAV 44,1 o 48 kHz, 16 o 24 bit, estéreo.

**Cómo sustituirlos:** igual que los efectos (mismo nombre, copiar encima en `Content/Paraguas/Audio/Music/`, Importar). **Si un bloque cambia de duración**, cambia su número de compases en `DA_GameTuning` › `MusicBlockBars` (la posición en la lista es el número de bloque).

**Más bloques:** se añaden en el actor `MusicManager` de `L_City`, lista `MusicBlocks`, y su número de compases en `MusicBlockBars`. El 0 y el 1 tienen su papel fijo; todos los demás entran en el sorteo.

**Ajustes en `DA_GameTuning`, categoría *Musica*:**

| Parámetro | Valor | Qué hace |
|---|---|---|
| `MusicBPM` | 115 | Tempo del reloj musical (Quartz) |
| `MusicBeatsPerBar` | 4 | Pulsos por compás |
| `MusicBlockBars` | 8, 16, 16, 16, 16, 16, 16, 16 | Compases de cada bloque, en orden (bloque 0, 1, 2…) |
| `MusicVolume` | 0,8 | Volumen general de la música (además del slider *Music*) |

Los 12 stems de la versión por capas se borraron del proyecto el 2026-11-29 (D114); los originales siguen en `ArtSource/Audio/Music/`.

