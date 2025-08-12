import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

DB = 'inventory.db'

def init_db():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute('CREATE TABLE IF NOT EXISTS product (id INTEGER PRIMARY KEY, name TEXT, qty INTEGER)')
    con.commit()
    con.close()

def add_item(name, qty):
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute('INSERT INTO product (name, qty) VALUES (?,?)', (name, qty))
    con.commit()
    con.close()

def list_items():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute('SELECT id, name, qty FROM product ORDER BY id DESC')
    rows = cur.fetchall()
    con.close()
    return rows

def delete_item(pid):
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute('DELETE FROM product WHERE id=?', (pid,))
    con.commit()
    con.close()

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Inventory Manager')
        self.geometry('480x400')
        self.build()

    def build(self):
        frame = ttk.Frame(self); frame.pack(padx=10, pady=10, fill='x')
        ttk.Label(frame, text='Nome').grid(row=0, column=0)
        self.name = ttk.Entry(frame); self.name.grid(row=0, column=1, sticky='ew')
        ttk.Label(frame, text='Quantidade').grid(row=1, column=0)
        self.qty = ttk.Entry(frame); self.qty.grid(row=1, column=1, sticky='ew')
        frame.columnconfigure(1, weight=1)

        ttk.Button(frame, text='Adicionar', command=self.on_add).grid(row=2, column=0, columnspan=2, pady=8)

        self.tree = ttk.Treeview(self, columns=('id','name','qty'), show='headings', height=10)
        self.tree.heading('id', text='ID')
        self.tree.heading('name', text='Nome')
        self.tree.heading('qty', text='Qtd')
        self.tree.pack(fill='both', expand=True, padx=10, pady=10)

        ttk.Button(self, text='Remover Selecionado', command=self.on_delete).pack(pady=5)
        self.refresh()

    def on_add(self):
        try:
            q = int(self.qty.get())
        except ValueError:
            messagebox.showerror('Erro', 'Quantidade inválida')
            return
        if not self.name.get().strip():
            messagebox.showerror('Erro', 'Nome obrigatório')
            return
        add_item(self.name.get().strip(), q)
        self.name.delete(0, 'end'); self.qty.delete(0, 'end')
        self.refresh()

    def on_delete(self):
        sel = self.tree.selection()
        if not sel: return
        pid = self.tree.item(sel[0])['values'][0]
        delete_item(pid)
        self.refresh()

    def refresh(self):
        for i in self.tree.get_children(): self.tree.delete(i)
        for id_, name, qty in list_items():
            self.tree.insert('', 'end', values=(id_, name, qty))

if __name__ == '__main__':
    init_db()
    App().mainloop()
