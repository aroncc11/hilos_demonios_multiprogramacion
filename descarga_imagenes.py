import threading
import multiprocessing
import asyncio
import time
import requests
import aiohttp
import os

IMAGES = [
    "https://picsum.photos/200/300",
    "https://picsum.photos/300/300",
    "https://picsum.photos/400/300",
    "https://picsum.photos/500/300",
    "https://picsum.photos/600/300",
    "https://picsum.photos/700/300",
    "https://picsum.photos/800/300",
]

def download_image(url, idx, method):
    print(f"[{method}] Descargando imagen {idx}...")
    resp = requests.get(url)
    with open(f"img_{method}_{idx}.jpg", "wb") as f:
        f.write(resp.content)
    print(f"[{method}] Imagen {idx} descargada.")

def thread_download():
    print("\n[Threading] Consumo de recursos: Bajo CPU, Bajo memoria, 1 proceso, varios hilos.")
    threads = []
    for idx, url in enumerate(IMAGES):
        t = threading.Thread(target=download_image, args=(url, idx, "thread"))
        threads.append(t)
        t.start()
        print(f"[Threading] Hilos activos en ejecución: {threading.active_count()}")
    for t in threads:
        t.join()
    print(f"[Threading] Hilos activos tras finalizar: {threading.active_count()}")

def process_download_image(args):
    url, idx = args
    download_image(url, idx, "proc")

def process_download():
    print("\n[Multiprocessing] Consumo de recursos: Alto CPU, Alto memoria, varios procesos.")
    with multiprocessing.Pool() as pool:
        pool.map(process_download_image, [(url, idx) for idx, url in enumerate(IMAGES)])
    print(f"[Multiprocessing] Procesos activos: {len(multiprocessing.active_children()) + 1} (incluye principal)")

async def async_download_image(session, url, idx):
    print(f"[asyncio] Descargando imagen {idx}...")
    async with session.get(url) as resp:
        content = await resp.read()
        with open(f"img_async_{idx}.jpg", "wb") as f:
            f.write(content)
    print(f"[asyncio] Imagen {idx} descargada.")

async def asyncio_download():
    print("\n[Asyncio] Consumo de recursos: Muy bajo CPU, Muy bajo memoria, 1 proceso, 1 hilo (event loop).")
    async with aiohttp.ClientSession() as session:
        tasks = [async_download_image(session, url, idx) for idx, url in enumerate(IMAGES)]
        await asyncio.gather(*tasks)
    print("[Asyncio] Todas las tareas asíncronas completadas.")

def daemon_message():
    while True:
        print("[daemon] El programa sigue descargando...")
        time.sleep(0.7)

def main():
    # Hilo demonio para mostrar mensajes periódicos
    demonio = threading.Thread(target=daemon_message)
    demonio.daemon = True
    demonio.start()
    print("\n[Daemon] Consumo de recursos: Bajo, no bloquea el cierre del programa.")
    print(f"[Daemon] Hilos activos (incluyendo demonio): {threading.active_count()}")

    print("Descargando imágenes con hilos...")
    start = time.time()
    thread_download()
    print(f"Tiempo con hilos: {time.time() - start:.2f} segundos\n")

    print("Descargando imágenes con procesos...")
    start = time.time()
    process_download()
    print(f"Tiempo con procesos: {time.time() - start:.2f} segundos\n")

    print("Descargando imágenes con asyncio...")
    start = time.time()
    asyncio.run(asyncio_download())
    print(f"Tiempo con asyncio: {time.time() - start:.2f} segundos\n")

    print("¡Descarga completa! Revisa los archivos img_thread_*, img_proc_*, img_async_* en la carpeta.")
    print(f"[Final] Procesos activos: {os.getpid()} (principal)")
    print(f"[Final] Hilos activos: {threading.active_count()}")

if __name__ == "__main__":
    main()