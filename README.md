# Sala simple

Servidor de mensajería sin dependencias externas.

Ejecuta `python server.py`. La app escucha en todas las interfaces de red, así que puede usarse desde otros dispositivos conectados a la misma Wi-Fi o LAN.

1. En Windows, ejecuta `ipconfig` y busca la **dirección IPv4** de tu adaptador Wi-Fi/Ethernet.
2. Desde otro dispositivo de la misma red, abre `http://TU-IP:8000`, por ejemplo `http://192.168.1.25:8000`.
3. Si Windows pregunta, permite el acceso de Python en **redes privadas**.

## Publicarla en Internet

El proyecto incluye `api/messages.py` y `vercel.json` para desplegarlo en Vercel. La versión serverless mantiene los mensajes en la memoria temporal de cada función, por lo que es útil como demostración, pero no asegura historial compartido ni duradero.

Este chat es un ejemplo sencillo: no tiene usuarios, contraseña ni base de datos. Antes de hacerlo público de forma estable conviene añadir autenticación y almacenamiento persistente.
