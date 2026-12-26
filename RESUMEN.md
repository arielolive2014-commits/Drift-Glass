# Drift Glass: resumen para otro chat

Idioma: español. Juego de drift en 3D para móvil en horizontal, sin anuncios. Un solo archivo HTML con three.js r128 (desde cdnjs).

## Archivos de este zip
- `juego-claude/index.html`: versión para publicar como artefacto de Claude (capacidades `db`, `room`, `user`).
- `app/`: versión instalable (PWA) con Firebase. `index.html`, `manifest.webmanifest`, `sw.js`, `icon-*.png`, `auth.js` (puente con Firebase), `firebase-config.js` (ahora en `null`), `reglas-firestore.txt`.
- `app/build.py`: genera la versión app a partir del juego de Claude (hay que ajustar sus rutas).

Reglas de `db` del artefacto: `players` lectura "view", escritura "owner"; `players/{self}` escritura "interact".

## Lo que tiene el juego
- Portada con coche y "DRIFT", pantalla de carga con barra, menú principal con el coche y el copiloto.
- Drift que sigue un momento al soltar el botón. Giro suave y velocidad moderada (se pidió bajarla).
- 20 coches por clases, 14 circuitos con miniaturas capturadas del propio circuito.
- Personalizar: pintura, llantas, carrocería, luces, matrícula, copiloto, copiar y pegar ediciones.
- Tienda con 10.000 créditos diarios, misiones, desafíos, pase de batalla, XP, nivel e icono de perfil.
- Amigos (buscar con botón; si no existe, la casilla vibra en rojo), notificaciones, invitaciones y carreras en línea de 2 vueltas.
- Botones estilo cristal, letras grandes inclinadas, con el texto siempre dentro.

## Qué pidió el usuario sobre el estilo
Gráficos lo más realistas posible, menús tipo Liquid Glass, mejoras continuas.

## Pendiente
1. Crear un proyecto Firebase (con un adulto si es menor): activar Google en Authentication, crear Firestore y pegar las reglas.
2. Pegar la configuración web en `app/firebase-config.js` como `window.FB = {...};`
3. Subir la carpeta `app` a app.netlify.com/drop y autorizar ese dominio en Firebase.
4. Icono propio: el usuario quiere elegir la imagen.
5. Publicar en Play Store y App Store más adelante (Capacitor, cuentas de desarrollador, política de privacidad).
6. Clubes: pedidos, sin hacer. Muñeco con cuerpo redondito: iba a enviar una foto.

## Limitaciones
- No se ha probado en un móvil real ni con Firebase real; solo comprobaciones de código y simulaciones.
- El acceso con Google no funciona dentro de Claude, solo en la versión app.
- El plan gratis de Firebase limita las carreras en línea diarias.
- El enlace, los amigos y el progreso de la cuenta antigua no pasan a la nueva.
