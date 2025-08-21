import threading
import random
import time
import tkinter as tk

tickets_restantes = 0
tickets_lock = threading.Lock()

def comprar_ticket(usuario_id):
    global tickets_restantes
    time.sleep(random.uniform(0.1, 0.3))  # simula retraso
    with tickets_lock:
        if tickets_restantes > 0:
            tickets_restantes -= 1
            logg.insert(tk.END, f"Usuario {usuario_id} compró un ticket. Quedan {tickets_restantes}.\n")
        else:
            logg.insert(tk.END, f"Usuario {usuario_id} intentó comprar tickets pero ya no hay disponibles.\n")

def iniciar_simulacion():
    global tickets_restantes
    logg.delete("1.0", tk.END)

    try:
        tickets_totales = int(entry_tickets.get())
        num_usuarios = int(entry_usuarios.get())
    except:
        logg.insert(tk.END, "Error, ingrese valores válidos...\n")
        return

    tickets_restantes = tickets_totales

    for i in range(1, num_usuarios + 1):
        hilo = threading.Thread(target=comprar_ticket, args=(i,))
        hilo.daemon = True   # hilos en segundo plano
        hilo.start()

    # esperar un poco y luego muestra el resultado final
    ventana.after(1000, finalizar_simulacion)

def finalizar_simulacion():
    logg.insert(tk.END, "\nSimulacion finalizada...\n")
    logg.insert(tk.END, f"Tickets restantes: {tickets_restantes}\n")
    logg.insert(tk.END, f"Éste registro se guardó automáticamente en un archivo .txt en la misma carpeta de este proyecto.\n")

    # guardado de log
    texto = logg.get("1.0", tk.END)
    with open("registro_tickets.txt", "w", encoding="utf-8") as f:
        f.write(texto)

ventana = tk.Tk()
ventana.title("Venta de Tickets")
ventana.geometry("950x700")
ventana.configure(bg="navy")

# Logo Cinepolis
try:
    photo = tk.PhotoImage(file="cinepolis.png")
    label = tk.Label(ventana, bg="navy", image=photo)
    label.image = photo
    label.pack(pady=30)
except Exception as e:
    print(f"Error al cargar la imagen: {e}")

tk.Label(ventana, text="Tickets disponibles: ", bg="RoyalBlue4", fg="white", font=("Helvetica", 16, "bold")).pack(padx=20, pady=10)
entry_tickets = tk.Entry(ventana)
entry_tickets.pack(padx=20, pady=10)

tk.Label(ventana, text="Usuarios: ", bg="RoyalBlue4", fg="white", font=("Helvetica", 16, "bold")).pack(padx=20, pady=10)
entry_usuarios = tk.Entry(ventana)
entry_usuarios.pack(padx=20, pady=10)

tk.Button(ventana, text="Iniciar simulación", command=iniciar_simulacion, font=("Helvetica", 12, "bold")).pack(pady=10)

logg = tk.Text(ventana, height=30, width=90)
logg.pack()

ventana.mainloop()
