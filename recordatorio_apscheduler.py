from apscheduler.schedulers.background import BackgroundScheduler
import time
import datetime

def ask_task():
    memo = {}
    print("Agrega 3 tareas o recordatorios que desees programar, seguido del intervalo (en segundos).")
    for i in range(3):
        task = input(f"Ingresa la tarea #{i+1}: ")
        while True:
            try:
                interval = int(input("¿Cada cuántos segundos quieres activar el recordatorio? "))
                if interval > 0:
                    break
                else:
                    print("Ingrese un número positivo.")
            except ValueError:
                print("Por favor, ingrese un número válido.")
        memo[task] = interval
    return memo

def show_memo(task):
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"\n{current_time} - Recordatorio: {task}")

if __name__ == "__main__":
    memo = ask_task()
    scheduler = BackgroundScheduler()

    for task, interval in memo.items():
        scheduler.add_job(show_memo, 'interval', seconds=interval, args=[task]) 
        print(f" Se recordará '{task}' cada {interval} segundos.")

    scheduler.start()
    print("\n¡Recordatorios activados con APScheduler! (Presiona Ctrl+C para salir)\n")

    try:
        while True:
            time.sleep(1)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()
        print("Recordatorios detenidos.")