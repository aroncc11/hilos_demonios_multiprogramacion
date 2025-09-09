# Proyecto: Descarga Concurrente de Imágenes en Python

Este proyecto muestra cómo descargar imágenes de internet usando **hilos**, **procesos** y **programación asíncrona** (`asyncio`) en Python. Además, incluye un ejemplo de **hilo demonio** para tareas en segundo plano.

---

## Técnicas utilizadas

| Técnica         | Uso de CPU | Uso de memoria | Número de hilos/procesos | Escalabilidad | Ideal para           |
|-----------------|:----------:|:--------------:|:-----------------------:|:-------------:|----------------------|
| **Threading**   | Bajo       | Bajo           | 1 proceso, varios hilos | Limitada por GIL | Tareas I/O (descargas, red) |
| **Multiprocessing** | Alto   | Alto           | Varios procesos         | Muy buena     | Tareas CPU-bound     |
| **Asyncio**     | Muy bajo   | Muy bajo       | 1 proceso, 1 hilo       | Excelente     | Muchas tareas I/O simultáneas |
| **Daemon Thread** | Bajo     | Bajo           | 1 proceso, varios hilos | Igual que threading | Tareas secundarias   |

---

## Diferencias entre hilo normal y hilo demonio

- **Hilo normal:**  
  El programa espera a que termine antes de cerrar.

- **Hilo demonio:**  
  Se detiene automáticamente cuando el programa principal termina, aunque no haya finalizado su tarea.  
  Útil para tareas secundarias como monitoreo o mensajes periódicos.

---

## Ejemplo visual de procesos e hilos corriendo

Supón que descargas 4 imágenes con cada técnica. Así se vería el sistema:

| Técnica         | Procesos activos | Hilos activos | Ejemplo visual (simplificado) |
|-----------------|------------------|---------------|-------------------------------|
| **Threading**   | 1                | 4             | `Proceso principal`<br>├─ Hilo 1<br>├─ Hilo 2<br>├─ Hilo 3<br>└─ Hilo 4 |
| **Multiprocessing** | 5 (1 principal + 4 workers) | 1 por proceso | `Proceso principal`<br>├─ Proceso 1<br>├─ Proceso 2<br>├─ Proceso 3<br>└─ Proceso 4 |
| **Asyncio**     | 1                | 1             | `Proceso principal`<br>└─ Event Loop (maneja 4 tareas) |
| **Daemon Thread** | 1               | 1 extra       | `Proceso principal`<br>├─ Hilo demonio (mensajes)<br>└─ Otros hilos según técnica |

---

## ¿Qué es asyncio?

`asyncio` es una librería estándar de Python para escribir código concurrente usando programación asíncrona.  
Permite ejecutar múltiples tareas al mismo tiempo sin usar hilos ni procesos, sino mediante un "event loop" (bucle de eventos).

**Ejemplo simple:**

```python
import asyncio

async def tarea():
    print("Inicio")
    await asyncio.sleep(1)
    print("Fin")

asyncio.run(tarea())
```

**Ventajas:**
- Menor consumo de recursos que hilos/procesos para tareas I/O.
- Fácil de escalar para muchas operaciones simultáneas.

**No es ideal para:**  
Tareas que requieren mucho cálculo (CPU-bound).

---

## ¿Qué técnica es mejor?

- **Para muchas descargas o tareas de red:**  
  `asyncio` es más eficiente y consume menos recursos.

- **Para tareas de cálculo intensivo:**  
  `multiprocessing` es mejor porque usa varios núcleos.

- **Para tareas simples de I/O o cuando la compatibilidad es importante:**  
  `threading` es suficiente.

- **Hilo demonio:**  
  Útil para tareas secundarias que no deben bloquear el cierre del programa.

**En resumen:**  
No hay una técnica "mejor" universal; depende del tipo de tarea.  
Para descargas de archivos, `asyncio` suele ser la opción más rápida y eficiente.

---

## Recomendaciones de uso de hilos

- Para descargas de archivos o tareas de red, **usar entre 5 y 20 hilos** suele ser suficiente y eficiente.
- Si tienes muchas imágenes, prueba primero con 5 hilos y aumenta gradualmente para ver cómo responde tu sistema y tu red.
- Si notas que el rendimiento no mejora al agregar más hilos, considera usar **asyncio**.
- Evita usar cientos de hilos, ya que puede saturar tu sistema y ralentizar el programa.

---

## Cómo ejecutar el proyecto

1. Instala las dependencias:
   ```sh
   pip install requests aiohttp
   ```
   (image.png)

2. Ejecuta el programa principal:
   
![](image-1.png)

   python descarga_imagenes.py
   
   (image-2.png)

3. Ejecuta los tests:
   
![hilos](image-3.png)
![multiproceso](image-4.png)
![programacion asicrona](image-5.png)
---



## Créditos y referencias

- [Scaling in Python - Educative](https://www.educative.io/blog/scaling-in-python)
- [Concurrency in Python: Threading, Processes and Asyncio - StatusNeo](https://statusneo.com/concurrency-in-python-threading-processes-and-asyncio/)

---

¡Explora el código y experimenta con las diferentes técnicas de concurrencia en Python!
