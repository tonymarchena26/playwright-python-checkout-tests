# Tarifalia — Prueba técnica QA · Tarea 3

Automatización de dos escenarios de compra críticos en [saucedemo.com](https://www.saucedemo.com)
con **Playwright + pytest (Python)**.

## Escenarios automatizados

| Test | Tipo | Qué valida |
|---|---|---|
| `test_compra_completa_con_total_correcto` | Positivo | Compra de 2 productos: precios del catálogo, subtotal, impuesto (8 %) y total calculados de forma independiente, confirmación del pedido y carrito vacío. |
| `test_checkout_no_avanza_con_datos_incompletos` | Negativo (3 casos) | Con nombre, apellido o código postal vacío aparece el error correcto y no se avanza al resumen. |

**Por qué estos dos:** el positivo protege el camino del dinero (que se venda y se cobre lo correcto);
el negativo protege la calidad del pedido (no se crean pedidos con datos incompletos).

## Requisitos

- macOS (los comandos de este README son para macOS)
- Python 3 (probado con **Python 3.13.5**)

## Instalación

```bash
cd tarifalia-qa-playwright
python3 --version              # comprobar la versión de Python
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install             # descarga Chromium, Firefox y WebKit
```

## Ejecución

```bash
python -m pytest -v                                               # todos los tests (Chromium, headless)
python -m pytest -v --headed --slowmo 500                         # ver el navegador en cámara lenta
python -m pytest --browser chromium --browser firefox --browser webkit   # los 3 navegadores
python -m pytest -v -k compra_completa                            # solo el test positivo
```

Se usa `python -m pytest` (en lugar de `pytest`) para garantizar que se ejecuta con el Python del entorno virtual.

## Resultados y diagnóstico

- **Reporte HTML:** `open reports/report.html`
- **Si un test falla**, en `test-results/` se guardan su **traza**, una **captura** y un **vídeo**. Para abrir la traza:

```bash
playwright show-trace test-results/<carpeta-del-test>/trace.zip
```

## Estructura

```
├── pages/            Page Objects: cómo se usa cada página (login, inventario, carrito, checkout)
├── data/             Datos de prueba: usuario, productos, precios esperados, impuesto, datos de envío
├── tests/            Los escenarios
├── conftest.py       Configuración común (atributo data-test, timeout de las aserciones)
├── pytest.ini        Opciones de pytest (URL base, trazas, capturas, vídeo, reporte)
└── requirements.txt  Dependencias con versión fija
```

## Configuración opcional

Las credenciales son públicas en saucedemo, pero se pueden sobrescribir por variable de entorno:

```bash
export SAUCE_USERNAME=standard_user
export SAUCE_PASSWORD=secret_sauce
```

## Uso de IA

Ver [`NOTA_IA.md`](NOTA_IA.md): qué generó la IA, qué se corrigió y cómo se evitan los falsos fallos.