# 🧭 Manual de Operación — Plataforma de Research & Oportunidades Mercado Libre
**Guía Práctica para Búsqueda de Productos, Detección de Vacíos de Mercado y Cálculo de Ganancias**

---

## 📌 1. Acceso a la Plataforma

Puedes ingresar a la herramienta desde cualquier computadora o teléfono móvil con conexión a internet:

| Dato de Acceso | Detalle |
| :--- | :--- |
| **Enlace Web** | `https://<tu-dominio-autorizado>` *(configurado vía despliegue / Cloudflare Tunnel)* |
| **Usuario** | `admin` *(o el definido en `ADMIN_USERNAME`)* |
| **Contraseña** | `<configurada mediante variable de entorno ADMIN_PASSWORD>` |
| **Duración de la Sesión** | 8 horas *(después de este tiempo, vuelve a ingresar tus datos)* |

> ⚠️ **Importante sobre la seguridad:**  
> Por protección de la cuenta, si se ingresa la contraseña incorrecta **5 veces seguidas**, el sistema bloqueará temporalmente el acceso durante **60 segundos**. Verás un temporizador en pantalla; simplemente espera a que termine para volver a intentar con la contraseña correcta.

---

## 🔍 2. Cómo Realizar una Búsqueda de Mercado

1. En la barra superior, escribe el nombre del producto, artículo o categoría que quieras investigar (por ejemplo: `hamacas`, `miel melipona`, `copal`, `trajes de baño`, `café orgánico`).
2. También puedes dar clic directamente en las **etiquetas rápidas** que aparecen debajo de la barra de búsqueda para explorar nichos clave ya listos.
3. Presiona la tecla **Enter** o haz clic en el botón de búsqueda. La herramienta analizará las publicaciones activas en Mercado Libre México en tiempo real.

---

## 🌊 3. Cómo Interpretar los "Océanos Azules" (Vacíos de Oferta)

En la parte superior de los resultados verás tarjetas destacadas llamadas **Océanos Azules**.

* **¿Qué significan?**  
  Son rangos de precio donde los clientes están buscando y comprando, pero **casi ningún vendedor ofrece un producto adecuado**.
* **Ejemplo práctico:**  
  Si la tarjeta muestra:
  > *Rango: $650 MXN – $950 MXN | Score: 9.5 / 10*  
  > *Oportunidad: Vacío en gama media-alta con baja competencia.*
  
  Significa que la mayoría de los vendedores están vendiendo muy barato (productos de baja calidad) o carísimo (marcas importadas), dejando ese rango intermedio libre para que nosotros entremos con un buen producto sin tener que regalar el precio.
* **Puntuación:** Entre más cercano a **10 / 10**, mayor es la oportunidad de negocio.

---

## ⭐ 4. Filtrar los "Productos Clave" (Arquetipos de Mercado)

Al lado del contador de productos encontrados verás el botón **"Filtrar arquetipos"**:

1. Haz clic en este botón para limpiar la lista y ocultar publicaciones repetidas o de bajo impacto.
2. La lista mostrará únicamente los **productos de referencia**: aquellos que marcan el precio promedio, tienen volumen de venta constante o definen el estándar de lo que busca la gente.
3. Puedes hacer clic nuevamente en el botón para volver a ver la lista completa.

---

## 🔗 5. Ver el Producto Directamente en Mercado Libre

Para inspeccionar las publicaciones reales y vendedores activos en la tienda oficial de Mercado Libre México:

* **Desde la lista de resultados:** Cada fila incluye un enlace rápido que dice **`Ver en ML ↗`**. Al dar clic, se abre una pestaña con las ofertas y vendedores que tienen inventario activo y entrega inmediata hoy mismo.
* **Desde la ficha detallada:** Al hacer clic en cualquier producto, verás en el encabezado el botón principal **"Ver ofertas activas en Mercado Libre ↗"**. Esto te llevará a todos los vendedores compitiendo con stock en tiempo real. Si el artículo cuenta con código de catálogo oficial (`MLM...`), también verás el botón complementario **"Ficha Catálogo"** para consultar las especificaciones técnicas del producto.
* **Garantía de disponibilidad:** Dado que en Mercado Libre los vendedores independientes pausan o agotan publicaciones individuales frecuentemente, el sistema te redirige a los vendedores activos con stock en tiempo real para que nunca encuentres enlaces rotos o páginas inexistentes.

---

## 💰 6. Simulador de Ganancias y Costos (Unit Economics)

Cada vez que hagas clic en cualquier producto de la lista, se abrirá su **Ficha Detallada**. En la parte superior encontrarás la **Calculadora de Rentabilidad en Vivo**:

### ¿Cómo se usa?
1. **Precio de Venta ($ MXN):** Se llena automáticamente con el precio que tiene actualmente el producto en Mercado Libre. Puedes cambiarlo si piensas venderlo a un precio diferente.
2. **Costo de Compra / Proveedor ($ MXN):** Escribe cuánto nos cobra el proveedor, fabricante o artesano por adquirir o fabricar una unidad.
3. **Comisión de Mercado Libre:** La herramienta descuenta automáticamente la tarifa promedio de venta en la plataforma (~17.5%).
4. **Resultados inmediatos:**
   * **Margen Neto ($ MXN):** El dinero libre en pesos que te queda por cada unidad vendida.
   * **% Margen:** El porcentaje de retorno sobre la venta.
   * **Semáforo Visual:** Si el margen es alto y saludable, verás el recuadro en color verde. Si el margen es muy ajustado, cambiará a color amarillo o rojo.

---

## 📡 7. Radar de Oportunidades 24/7 (Costo Objetivo de Proveedor)

En el menú superior encontrarás la pestaña **"RADAR 24/7"** con una luz verde parpadeante. Esta sección es un motor autónomo que trabaja en segundo plano rastreando el mercado las 24 horas:

### ¿Para qué sirve?
* **Encuentra oportunidades solo:** No necesitas estar buscando producto por producto todo el día. El sistema monitorea nichos estratégicos (herramientas, hogar, motos, ciclismo, iluminación, etc.) y solo guarda artículos con **Score de Oportunidad alto (≥ 7.5)**.
* **Costo Máximo Proveedor (≤ $ MXN):** Cada tarjeta te muestra en un recuadro verde cuánto es lo máximo que debes pagarle al fabricante o distribuidor por pieza para garantizar un **30% de ganancia neta libre** (después de pagar la comisión de Mercado Libre, el envío gratis obligatorio y las retenciones fiscales).
* **Cómo usarlo en la práctica:** Cuando hables por teléfono o WhatsApp con un proveedor, compara su cotización contra el **Costo Máx. Proveedor**. Si el proveedor te cobra esa cantidad o menos, el negocio es rentable de inmediato. Si te cobra más, se descarta.
* **Botón "Escanear Ahora":** Puedes hacer clic en este botón en cualquier momento para forzar un rastreo inmediato en las categorías diana.

---

## ⚖️ 8. Cómo Comparar Productos Frente a Frente

Si tienes dudas entre qué modelo, variante o proveedor conviene más:

1. En la lista principal de productos, marca la casilla **"Comparar"** en 2 o más artículos.
2. En la parte superior aparecerá el botón morado **"Comparar X productos"**. Haz clic en él.
3. Se abrirá una tabla comparativa directa donde podrás ver:
   * Precio de venta de cada uno.
   * Ventas estimadas mensuales.
   * Nivel de demanda de los compradores.
   * Nivel de competencia existente.
   * Tendencia histórica de interés.

---

## 📁 9. Cómo Guardar tus Análisis y Descargar Reportes

Para presentarle la información al equipo o respaldar tus hallazgos:

1. **Guardar el estudio:** En la pantalla de resultados, haz clic en el botón verde **"Guardar análisis"** y escribe un nombre claro (ejemplo: *Hamacas Mayas — Octubre 2026*).
2. **Consultar reportes previos:** En el menú superior, haz clic en la pestaña **"REPORTES"**.
3. **Descargar archivos:** Cada reporte guardado tiene dos botones de exportación:
   * **CSV:** Para abrirlo en Excel o Google Sheets y trabajar con números.
   * **PDF:** Para imprimir o compartir un resumen ejecutivo formal.

---

## 🚪 10. Cerrar Sesión

Cuando termines tu jornada o dejes de usar la herramienta, haz clic en el botón **"Salir"** ubicado en la esquina superior derecha junto a tu nombre de usuario para cerrar tu sesión de forma segura.
