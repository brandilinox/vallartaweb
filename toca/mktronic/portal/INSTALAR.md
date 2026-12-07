# MKTronic — WiFi que conecta solo + reseña (instalación)

## Cómo funciona

1. El cliente escanea el QR del letrero o acerca su celular.
2. El celular se conecta solo a **"MKTronic WiFi Gratis"**. No pide contraseña.
3. El celular abre solo la ventana de bienvenida (el "portal cautivo"), igual que en los hoteles.
4. El portal lo deja entrar a internet automáticamente. Después muestra **"✅ ¡Ya estás conectado!"**, el botón de reseña en Google, el de recomendar en Facebook y las redes.

Nadie está obligado a dejar reseña para tener internet. Así se cumple la regla de Google y las reseñas no se borran.

**Ventaja para vender:** los clientes quedan en una red aparte. Ya no entran a la red del módem, donde están la caja y las computadoras del taller.

## Lo que hay que comprar

- **Router MikroTik**, cualquiera con WiFi (hAP lite, hAP ax lite o similar), en Mercado Libre. Lo paga el cliente; va incluido en el precio del paquete.
- **Un cable de red corto**, para conectar el MikroTik al módem Infinitum.

## Instalación (unos 20 minutos)

1. Conecta el **puerto 1** del MikroTik a un puerto LAN del módem Infinitum.
2. En la computadora, conéctate al WiFi del MikroTik y abre **WinBox** (descarga gratis de mikrotik.com) o entra a `http://192.168.88.1`.
3. **Quick Set:** pon el modo *Home AP*, nombre de red **MKTronic WiFi Gratis**, **sin contraseña**. Ponle contraseña de administrador al router y guárdala bien.
4. Ve a **IP → Hotspot → Hotspot Setup**:
   - Interfaz: el **bridge** (o `wlan1`).
   - Acepta los valores que propone.
   - DNS name: `wifi.mktronic`.
   - Cuando pida un usuario, crea uno cualquiera. No se va a usar.
5. Abre la terminal (**New Terminal**) y pega esta línea. Activa la entrada sin usuario, con 3 horas de internet por cliente al día:

   ```
   /ip hotspot profile set [find name!=default] login-by=trial,http-chap trial-uptime-limit=3h trial-uptime-reset=1d
   ```

6. Ve a **Files → hotspot**. Arrastra a esa carpeta los 3 archivos de esta carpeta y reemplaza los que ya estén:
   - `login.html`
   - `alogin.html`
   - `mk-logo.png`

   Los demás archivos de la carpeta hotspot no se tocan.

7. **Prueba con 2 celulares** (un Android y un iPhone):
   - Escanea el QR. Tiene que conectarse y abrir la página de MKTronic sola.
   - Toca "Calificar en Google": tiene que abrir el formulario de reseña.

## Etiqueta NFC del letrero

Se graba con la red WiFi, no con un link. Así, al tocarla, un Android se conecta igual que con el QR.

Los iPhone no se conectan por NFC (Apple no lo permite); ellos usan el QR. Por eso el letrero dice "Escanea **o** acerca tu celular".

La tarjeta de entrega (la que va con las llaves) sí lleva el **link**:
`https://vallartaweb.vercel.app/toca/mktronic?d=entrega`

## Si no se compra el router

El letrero anterior sigue sirviendo con el WiFi actual. Ese no conecta solo: muestra la contraseña con un botón para copiarla.
- QR: `qr-wifi.svg`
- Abre: `https://vallartaweb.vercel.app/toca/mktronic`
