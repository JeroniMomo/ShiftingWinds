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
- *Distancia*: baja de volumen si pasa lejos del prota (a partir de 25 m; a 60 m ya no se oye).

## Ambiente

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [ ] | `SFX_WindLoop` | Siempre; el volumen sigue la fuerza del viento | Sí | 4–8 s | SFX | No | Ya existía |
| [ ] | `SFX_WindGust` | Cambio de viento, ráfaga de Shift Wind y ráfagas de los menús | No | 1–1,5 s | SFX | Tono | Ya existía. Al lanzar Empuje ya no se usa (ahora es `SFX_PushBlast`) |
| [ ] | `SFX_RainLoop` | Siempre (menús y partida) | Sí | 4–8 s | SFX | No | Volumen en `DA_GameTuning` › `RainVolume` |

## Prota

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [ ] | `SFX_UmbrellaFlap` | Siempre; el volumen sigue la fuerza del viento (aleteo del paraguas) | Sí | 1–3 s | SFX | No | `FlapVolume` |
| [ ] | `SFX_PlayerHit` | Al chocar con un peatón o un volador (cualquier empujón al prota) | No | 0,2–0,4 s | SFX | Sí | Máx. 2 |
| [ ] | `SFX_ManholeFall` | Al caer por una alcantarilla | No | ~1 s | SFX | No | |

## Peatones

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [ ] | `SFX_PedScream` | Peatón empujado (volador, Empuje…) con un 50 % de probabilidad; siempre al caer por una alcantarilla | No | 0,3–0,7 s | SFX | Sí | Máx. 3, distancia. Probabilidad: `PedScreamChance` |

## Choques de voladores

Suena el del objeto que choca (contra lo que sea: edificio, otro objeto, prota). Si choca contra un peatón, suena el de «peatón».

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [ ] | `SFX_DebrisHit_Box` | Choca una caja | No | 0,2–0,3 s | SFX | Sí | Máx. 3, distancia |
| [ ] | `SFX_DebrisHit_BinMailbox` | Choca una papelera, un buzón o un cubo | No | 0,3–0,5 s | SFX | Sí | Máx. 3, distancia |
| [ ] | `SFX_DebrisHit_Cover` | Choca una tapa de alcantarilla | No | 0,4–0,8 s | SFX | Sí | Máx. 3, distancia |
| [ ] | `SFX_DebrisHit_Sign` | Choca una señal | No | 0,3–0,5 s | SFX | Sí | Máx. 3, distancia |
| [ ] | `SFX_DebrisHit_Tree` | Choca un árbol volador | No | 0,4–0,6 s | SFX | Sí | Máx. 3, distancia |
| [ ] | `SFX_DebrisHit_Pedestrian` | Un volador golpea a un peatón | No | 0,2–0,3 s | SFX | Sí | Máx. 3, distancia |

El volumen sube con la velocidad del golpe; por debajo de `DebrisSfxMinSpeed` no suena y el mismo objeto no repite antes de `DebrisSfxCooldown`.

## Arrancar mobiliario (ráfaga fuerte o Shift Wind)

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [ ] | `SFX_Uproot_Tree` | Se arranca un árbol | No | ~1 s | SFX | Sí | Máx. 2, distancia |
| [ ] | `SFX_Uproot_BinMailbox` | Se arranca una papelera o un buzón | No | ~0,6 s | SFX | Sí | Máx. 3, distancia |
| [ ] | `SFX_Uproot_Sign` | Se arranca una señal | No | ~0,6 s | SFX | Sí | Máx. 2, distancia |

## Power-ups

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [ ] | `SFX_Pickup_Time` | Coger Tiempo (+15 s) | No | ~0,5 s | SFX | No | |
| [ ] | `SFX_Pickup_Shift` | Coger Shift Wind | No | ~0,5 s | SFX | No | |
| [ ] | `SFX_Pickup_Light` | Coger Ligero (peso) | No | ~0,5 s | SFX | No | |
| [ ] | `SFX_Pickup_Freeze` | Coger Quietos (stop) | No | ~0,5 s | SFX | No | |
| [ ] | `SFX_Pickup_Push` | Coger Empuje (onda expansiva) | No | ~0,5 s | SFX | No | |
| [ ] | `SFX_PushBlast` | Lanzar Empuje | No | ~0,8 s | SFX | No | |

## UI

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [ ] | `SFX_UI_Click` | Pulsar un botón de menú | No | < 0,1 s | SFX | No | Máx. 2 |
| [ ] | `SFX_UI_Back` | Volver atrás desde Opciones | No | < 0,1 s | SFX | No | |
| [ ] | `SFX_UI_StartGame` | Empieza la partida (Play, Play again, Restart) | No | ~0,8 s | SFX | No | |
| [ ] | `SFX_UI_Victory` | Pantalla de victoria | No | 1–2 s | SFX | No | Jingle |
| [ ] | `SFX_UI_LoseTime` | Pantalla de derrota por tiempo | No | 1–2 s | SFX | No | Jingle |
| [ ] | `SFX_UI_LoseManhole` | Derrota por alcantarilla (cuando se cierra el iris) | No | ~1 s | SFX | No | Jingle |

## Propuestos por el agente (no estaban en la lista; ya conectados, se pueden quitar)

| Hecho | Asset | Cuándo suena | Loop | Duración aprox. | Sound Class | Varía | Notas |
|---|---|---|---|---|---|---|---|
| [ ] | `SFX_WindWarning` | Aviso de ~1 s de las rayas antes de un cambio de viento (D107) | No | ~1 s | SFX | No | Que «se acerque» y acabe en la ráfaga |
| [ ] | `SFX_UmbrellaClose` | Al empezar Shift Wind (cierra el paraguas) | No | ~0,25 s | SFX | No | |
| [ ] | `SFX_UmbrellaOpen` | Al soltar Shift Wind (abre el paraguas) | No | ~0,3 s | SFX | No | |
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

La música es **por capas**: 12 stems del mismo tema que suenan todos a la vez desde el principio; el juego sube y baja el volumen de cada uno. **`AMB` suena siempre** (también en los menús); el resto entra y sale al azar cada 4 compases. El máximo de pistas a la vez crece con la partida y **al 50 % ya pueden sonar todas**; desde ahí el número sube y baja al azar. **`KICK_BASS_01` y `KICK_BASS_02` nunca suenan a la vez**, así que como mucho suenan 11. En menús y finales: `AMB` y una pista al azar.

Fuentes en `ArtSource/Audio/Music/` (los WAV tal como llegaron); assets en `Content/Paraguas/Audio/Music/`.

| Hecho | Asset | Papel | Loop | Sound Class |
|---|---|---|---|---|
| [x] | `SFX_Music_AMB` | **Base**: suena siempre. Primera de la lista | Sí | Music |
| [x] | `SFX_Music_KICK_BASS_01` | Excluyente con la 02 | Sí | Music |
| [x] | `SFX_Music_KICK_BASS_02` | Excluyente con la 01 | Sí | Music |
| [x] | `SFX_Music_BONGOS` | Capa | Sí | Music |
| [x] | `SFX_Music_HHCDO` | Capa | Sí | Music |
| [x] | `SFX_Music_HHODO` | Capa | Sí | Music |
| [x] | `SFX_Music_JAMBLOCK` | Capa | Sí | Music |
| [x] | `SFX_Music_SHAKER` | Capa | Sí | Music |
| [x] | `SFX_Music_SNARE` | Capa | Sí | Music |
| [x] | `SFX_Music_TAMBOURINE` | Capa | Sí | Music |
| [x] | `SFX_Music_TOM` | Capa | Sí | Music |
| [x] | `SFX_Music_Wurlit` | Capa | Sí | Music |

Los placeholders `SFX_Music_Layer1–6` ya no se usan (siguen en `Content/Paraguas/Audio/`).

**Formato de las capas:**
- Mismo tempo y compás en todas: **115 BPM, 4/4, 16 compases** (33,3913 s; 1 472 556–1 472 557 muestras a 44,1 kHz, 24 bit, estéreo).
- **Todas exactamente igual de largas, contadas en muestras** (no «más o menos»): si una dura una muestra más, con los minutos se desincronizan. *(Ahora hay una muestra de diferencia entre algunas; si se nota con el tiempo, igualarlas.)*
- El loop tiene que cerrar sin clic: que el final enlace con el principio (colas de reverb incluidas: se pueden «doblar» al principio del archivo).
- Cualquier combinación de capas debe sonar bien (salen y entran al azar), y `AMB` con una sola más también.
- Mezcla pensando en que suenen todas juntas sin saturar.

**Cómo sustituirlas:** igual que los efectos (mismo nombre, copiar encima en `Content/Paraguas/Audio/Music/`, Importar). Si cambias el BPM, el compás o la duración, díselo al agente o cambia los números en `DA_GameTuning`, categoría *Musica*.

**Más o menos capas:** se pueden añadir o quitar sin tocar el Blueprint: en el actor `MusicManager` del nivel `L_City`, lista `MusicLayers`. La primera de la lista es la base (suena siempre). `ExclusiveA` / `ExclusiveB` (en el mismo actor) son las posiciones en la lista de las dos capas que no pueden sonar juntas (1 y 2; −1 para desactivarlo).

**Ajustes en `DA_GameTuning`, categoría *Musica*** (para lo que pida el músico):

| Parámetro | Valor | Qué hace |
|---|---|---|
| `MusicBPM` | 115 | Tempo, para saber dónde caen los compases |
| `MusicBeatsPerBar` | 4 | Pulsos por compás |
| `MusicChangeEveryBars` | 4 | Cada cuántos compases se decide qué capas suenan |
| `MusicFadeTime` | 1 s | Fundido al entrar o salir una capa (empieza justo en el cambio de compás) |
| `MusicLayersMin` | 2 | Pistas a la vez como mínimo (`AMB` + 1); también en los menús |
| `MusicFullChaos` | 0,5 | Parte de la partida a la que ya pueden sonar todas (0,5 = a mitad de tiempo) |
| `MusicCurvePower` | 1 | Forma de la subida: 1 = recta; > 1 tarda más en subir; < 1 sube antes |
| `MusicSwapChance` | 0,5 | Lo fácil que una capa que suena deje su sitio a otra (0 = nunca se cambian; 1 = todo al azar) |
| `MusicStepMax` | 2 | En cada cambio el número de pistas sube o baja al azar como mucho esto |
| `MusicEarlyPush` | 1 | Empujón hacia arriba antes del 50 % (para que vaya creciendo); después, 0 |
| `MusicDropChance` | 0,2 | Ya no se usa (lo sustituye `MusicStepMax`) |
| `MusicVolume` | 0,8 | Volumen general de la música (además del slider *Music*) |
| `MusicEndLayers` | 2 | Pistas en las pantallas de victoria y derrota (`AMB` + 1) |
