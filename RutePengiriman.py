import tkinter as tk
from tkinter import ttk, messagebox
import heapq
import random

# -----------------------------
# GRAPH KOTA
# -----------------------------
graph = {
    "Tangerang": {"Jakarta": 20, "Serang": 30},
    "Jakarta": {"Tangerang": 20, "Bekasi": 15, "Depok": 18},
    "Bekasi": {"Jakarta": 15, "Cikarang": 20},
    "Depok": {"Jakarta": 18, "Bandung": 40},
    "Serang": {"Tangerang": 30, "Bandung": 35},
    "Bandung": {"Serang": 35, "Depok": 40, "Cikarang": 10},
    "Cikarang": {"Bekasi": 20, "Bandung": 10}
}

data_pengiriman = []

# -----------------------------
# DIJKSTRA
# -----------------------------
def dijkstra(graph, start, end):

    queue = [(0, start, [])]
    visited = set()

    while queue:

        cost, node, path = heapq.heappop(queue)

        if node in visited:
            continue

        visited.add(node)

        path = path + [node]

        if node == end:
            return cost, path

        for next_node, weight in graph[node].items():

            if next_node not in visited:

                heapq.heappush(
                    queue,
                    (cost + weight, next_node, path)
                )

    return None


# -----------------------------
# TAMBAH DATA
# -----------------------------
def tambah():

    pengirim = entry_pengirim.get()
    penerima = entry_penerima.get()
    asal = combo_asal.get()
    tujuan = combo_tujuan.get()

    berat = float(entry_berat.get())

    hasil = dijkstra(graph, asal, tujuan)

    if hasil is None:
        messagebox.showinfo("Info", "Rute tidak ditemukan")
        return

    jarak = hasil[0]
    rute = hasil[1]

    biaya = (jarak * 2500) + (berat * 5000)

    resi = "RESI" + str(random.randint(1000,9999))

    status = "Diproses"

    tree.insert(
        "",
        "end",
        values=(
            resi,
            pengirim,
            penerima,
            asal,
            tujuan,
            berat,
            jarak,
            biaya,
            status
        )
    )

    data_pengiriman.append({
        "resi":resi,
        "rute":rute
    })

    hasil_label.config(
        text=
        "Rute : "
        + " -> ".join(rute)
        + "\nJarak : "
        + str(jarak)
        + " KM\nBiaya : Rp{:,.0f}".format(biaya)
    )


# -----------------------------
# UPDATE STATUS
# -----------------------------
def update_status():

    item = tree.selection()

    if item == ():
        return

    data = list(tree.item(item)["values"])

    if data[8] == "Diproses":
        data[8] = "Dikirim"

    elif data[8] == "Dikirim":
        data[8] = "Sampai"

    tree.item(item, values=data)


# -----------------------------
# GUI
# -----------------------------

root = tk.Tk()

root.title("Sistem Rute Pengiriman")

root.geometry("950x650")

judul = tk.Label(
    root,
    text="SISTEM RUTE PENGIRIMAN BARANG",
    font=("Arial",18,"bold")
)

judul.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Label(frame,text="Pengirim").grid(row=0,column=0)

entry_pengirim = tk.Entry(frame)
entry_pengirim.grid(row=0,column=1)

tk.Label(frame,text="Penerima").grid(row=1,column=0)

entry_penerima = tk.Entry(frame)
entry_penerima.grid(row=1,column=1)

tk.Label(frame,text="Asal").grid(row=2,column=0)

combo_asal = ttk.Combobox(
    frame,
    values=list(graph.keys())
)

combo_asal.grid(row=2,column=1)

tk.Label(frame,text="Tujuan").grid(row=3,column=0)

combo_tujuan = ttk.Combobox(
    frame,
    values=list(graph.keys())
)

combo_tujuan.grid(row=3,column=1)

tk.Label(frame,text="Berat (Kg)").grid(row=4,column=0)

entry_berat = tk.Entry(frame)
entry_berat.grid(row=4,column=1)

tk.Button(
    frame,
    text="Tambah Pengiriman",
    command=tambah
).grid(row=5,column=0,columnspan=2,pady=10)

hasil_label = tk.Label(
    root,
    font=("Arial",11)
)

hasil_label.pack()

kolom = (
    "Resi",
    "Pengirim",
    "Penerima",
    "Asal",
    "Tujuan",
    "Berat",
    "Jarak",
    "Biaya",
    "Status"
)

tree = ttk.Treeview(
    root,
    columns=kolom,
    show="headings",
    height=10
)

for i in kolom:
    tree.heading(i,text=i)
    tree.column(i,width=90)

tree.pack()

tk.Button(
    root,
    text="Update Status",
    command=update_status
).pack(pady=10)

root.mainloop()