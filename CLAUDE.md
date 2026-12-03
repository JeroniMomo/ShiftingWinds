# Paraguas — instrucciones para agentes

- Antes de nada, lee `GDD.md`, empezando por §0 (Estado actual) y §9 (Registro de sesiones).
- Trabaja solo en el hito activo. No añadas decisiones de diseño sin preguntar al usuario; propónlas y, cuando se confirmen, regístralas en §8.
- Proyecto en Unreal Engine 5.8, en Blueprints. Desde H28 es mixto (D131): solo lo pesado (generador de la ciudad, movimiento de peatones) va en C++; todo lo demás sigue en Blueprints. Trabajas en el editor mediante **Unreal MCP**, el plugin oficial de Epic, con **All Toolsets** activado. Crea y edita los Blueprints directamente con sus herramientas.
  - Servidor: `unreal-mcp` en `http://127.0.0.1:8000/mcp`, configurado en `.mcp.json`, en la raíz del proyecto.
  - Arranca solo al abrir el editor (Editor Preferences > Model Context Protocol > Auto Start Server). Si no responde: el editor tiene que estar abierto. Se puede arrancar a mano con `ModelContextProtocol.StartServer` en la consola del editor y luego reconectar desde el agente (`/mcp`).
- Al terminar la sesión, actualiza en `GDD.md` las casillas del hito, §0 y §9.
- Idioma de trabajo: español.
