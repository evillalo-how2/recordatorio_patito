import time
import schedule

def ask_task():
    memo = {}
    print("Agrega 3 tareas o recordatorios que desees programar, seguido del intervalo.")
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
    print(f"\nRecordatorio de la tarea: {task}")

if __name__ == "__main__":
    memo = ask_task()

    for task, interval in memo.items():
        schedule.every(interval).seconds.do(show_memo, task=task)
        print(f"Se recordará '{task}' cada {interval} segundos.")

    print("\n¡Recordatorios activados! (Presiona Ctrl+C para salir)\n")

    while True:
        schedule.run_pending()
        time.sleep(1)