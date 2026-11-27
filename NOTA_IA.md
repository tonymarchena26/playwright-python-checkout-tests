# Nota: uso de IA, correcciones y prevención de falsos fallos

## Qué generó la IA

- **Claude (Anthropic):** plan de trabajo, estructura del proyecto, configuración (`pytest.ini`, `conftest.py`),
  Page Objects, tests y README. Todo el código fue revisado, ejecutado y comprendido antes de darlo por bueno.
- **Playwright Codegen** (grabador de Playwright): grabación inicial del flujo de compra, usada como punto de partida
  para identificar los selectores.

## Qué corregí

| Qué generó la herramienta | Qué corregí y por qué |
|---|---|
| Codegen: un script de clics **sin ninguna aserción** | Añadí comprobaciones reales (precios, subtotal, impuesto, total, confirmación, carrito vacío). Sin aserciones, el script "pasa" aunque la compra falle. |
| Codegen: grabó también mis errores (usuario mal escrito, flechas, CapsLock) y el login enviado dos veces (Enter + clic) | Limpié el flujo y dejé una sola acción por paso. Un envío doble puede causar fallos intermitentes. |
| Codegen: selectores frágiles: `item-4-title-link` (depende del ID interno), `get_by_text("$29.99Remove")` (depende del precio y del texto del botón) | Los sustituí por atributos `data-test` estables (`inventory-item-name`, `inventory-item-price`). |
| Claude: plan inicial con TypeScript/Node.js | Decidí usar **Python + pytest**, más alineado con mi perfil; se adaptó el plan. |
| Claude: indicó salir de Conda antes de crear el entorno virtual, y el entorno se creó con el Python 3.9 del sistema | Lo detecté en la salida de pytest y recreé el entorno indicando la ruta exacta de Python 3.13. |
| Claude: algunos selectores se propusieron sin confirmarlos en la web | Los verifiqué con el Inspector de Playwright y ejecutando los tests. |
| — | Comprobé que el test **puede fallar**: cambié el impuesto esperado al 7 % y el test falló con `3.20 != 2.80`. |

## Cómo evito que las pruebas fallen por motivos que no son errores reales

1. **Selectores estables:** atributos `data-test`, nunca clases CSS, XPath ni textos que cambian.
2. **Sin esperas fijas (`sleep`):** aserciones de Playwright (`expect`) que reintentan hasta que se cumple la condición.
3. **Esperar antes de leer:** antes de leer los precios se espera a que estén todos en pantalla (`to_have_count`).
4. **Comparar lo que importa:** precios ordenados (el orden no es un requisito) y `Decimal` en vez de `float`
   para el dinero (evita errores de redondeo).
5. **Tests independientes:** cada test usa un navegador limpio; no dependen del orden ni de otros tests.
6. **Versiones fijas** en `requirements.txt`: una actualización no rompe los tests sin cambios en el código.
7. **Diagnóstico rápido:** traza, captura y vídeo solo cuando un test falla, para distinguir en segundos
   un error real de un problema del entorno.
8. **Estabilidad comprobada:** 3 navegadores (12/12) y 5 ejecuciones seguidas sin fallos.

**En un proyecto real añadiría:** ejecución automática en CI en cada cambio; reintentos solo en CI y siempre
informados (un test que necesita reintentos se investiga, no se oculta); una comprobación previa de que el
entorno está disponible; y un entorno de pruebas propio en lugar de una web pública que no controlamos.