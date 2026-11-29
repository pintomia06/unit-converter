
import tkinter as tk
from tkinter import ttk

import units
from converter import convert, convert_temp
from history import load_history, add_history

from themes import PINK
#from themes import GRAY

THEME = PINK
#THEME = GRAY

class UnitConverterApp(tk.Tk):
    
    def __init__(self):
        super().__init__()
        
        self.option_add("*TCombobox*Listbox.background", THEME["panel"])
        self.option_add("*TCombobox*Listbox.foreground", THEME["sectext"])

        self.title("Unit Converter")
        self.geometry("420x400")
        self.configure(bg=THEME["bg"])
        self.resizable(False, False)
        
        container = tk.Frame(self, bg=THEME["bg"])
        container.pack(fill="both", expand=True)
        
        self.canvas = tk.Canvas(container, bg=THEME["bg"],
                                highlightthickness=0)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.main_frame = tk.Frame(self.canvas, bg=THEME["bg"])
        self.canvas_window = self.canvas.create_window((0, 0), 
                                                       window=self.main_frame, 
                                                       anchor="nw")
        self.canvas.bind("<Configure>", self.resize_canvas)
        
        self.main_frame.bind("<Configure>", lambda e: self.canvas.configure(
                             scrollregion=self.canvas.bbox("all")))

        #STATE
        self.history = load_history()

        self.category = tk.StringVar()
        self.from_unit = tk.StringVar()
        self.to_unit = tk.StringVar()
        self.value = tk.StringVar()
        self.result = tk.StringVar()
        self.formula = tk.StringVar()

        self.categories = {"Length": units.LENGTH,
                           "Mass": units.MASS,
                           "Volume": units.VOLUME,
                           "Energy": units.ENERGY,
                           "Pressure": units.PRESSURE,
                           "Speed": units.SPEED,
                           "Frequency": units.FREQUENCY,
                           "Data Storage": units.DATA,
                           "Area": units.AREA,
                           "Time": units.TIME,
                           "Temperature": units.TEMPERATURE}

        self._setup_style()
        self._build_ui()

        self.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        
        arrow_frame = tk.Frame(self, bg=THEME["bg"])
        arrow_frame.place(relx=0.98, rely=0.5, anchor="e")
        
        up = tk.Label(arrow_frame, text="▲", bg=THEME["bg"],
                      fg=THEME["text"], cursor="hand2",
                      font=("Arial", 11, "bold"))
        up.pack()
        
        down = tk.Label(arrow_frame, text="▼", bg=THEME["bg"],
                        fg=THEME["text"], cursor="hand2",
                        font=("Arial", 11, "bold"))
        down.pack(pady=(320,0))
        
        up.bind("<Button-1>", lambda e: self.canvas.yview_scroll(-1, "units"))
        down.bind("<Button-1>", lambda e: self.canvas.yview_scroll(1, "units"))
        
        self.canvas.bind_all("<MouseWheel>", self.mouse_scroll)
        self.bind("<Return>", lambda e: self.convert_units())
 
    #STYLE
    def _setup_style(self):
        style = ttk.Style()
        style.theme_use("default")

        style.configure("TCombobox", fieldbackground=THEME["panel"],
                        background=THEME["button_hover"], foreground="white", arrowcolor=THEME["sectext"])

        style.map("TCombobox", fieldbackground=[("readonly", THEME["panel"])],
                  foreground=[("readonly", THEME["sectext"])])

        style.configure("TButton", background="#333",
                        foreground="white", padding=6)

    #UI
    def _build_ui(self):
        
        main = tk.Frame(self.main_frame, bg=THEME["bg"])
        main.pack(fill="both", expand=True)  

        title = tk.Label(main, text="✨UNIT CONVERTER✨",
                         font=("Arial", 20, "bold"),
                         bg=THEME["bg"], fg=THEME["text"])
        title.pack(pady=9)

    #CATEGORY 
        cat_card = tk.Frame(main, bg=THEME["bg"], padx=10, pady=5)
        cat_card.pack(pady=5, fill= "x")

        tk.Label(cat_card, text="Category",
                 bg=THEME["bg"], fg=THEME["text"], 
                 font=("Arial", 12, "bold")).pack()

        self.category_box = ttk.Combobox(cat_card, textvariable=self.category,
                                         values=list(self.categories.keys()),
                                         state="readonly", width=30)
        self.category_box.pack()
        
        self.category_box.bind("<<ComboboxSelected>>", self._load_category)

        # FROM
        from_card = tk.Frame(main, bg=THEME["bg"], padx=10, pady=5)
        from_card.pack(pady=5)

        tk.Label(from_card, text="From",
                 bg=THEME["bg"], fg=THEME["text"],
                 font=("Arial", 12, "bold")).grid(row=0, column=0)

        self.from_box = ttk.Combobox(from_card, textvariable=self.from_unit,
                                     state="readonly", width=25)
        self.from_box.grid(row=1, column=0, padx=10)

        self.value_entry = tk.Entry(from_card, textvariable=self.value,
                                    width=20, bg=THEME["panel"], fg=THEME["sectext"],
                                    insertbackground="white")
        self.value_entry.grid(row=1, column=1, padx=10)

        self.value_entry.bind("<FocusIn>", lambda e: self.value_entry.select_range(0, tk.END))

        # TO
        to_card = tk.Frame(main, bg=THEME["bg"], padx= 10, pady= 11)
        to_card.pack(pady=11)

        tk.Label(to_card, text="To", bg=THEME["bg"],
                 fg=THEME["text"], font=("Arial", 12, "bold")).grid(row=0, column=0)

        self.to_box = ttk.Combobox(to_card, textvariable=self.to_unit,
                                   state="readonly", width=25)
        self.to_box.grid(row=1, column=0, padx=10)

        self.result_entry = tk.Entry(to_card, textvariable=self.result,
                                     width=20, bg=THEME["panel"], fg=THEME["sectext"],
                                     readonlybackground=THEME["panel"], state="readonly")
        self.result_entry.grid(row=1, column=1, padx=10)

        #BUTTONS
        btn_card = tk.Frame(main, bg=THEME["bg"], padx=10, pady=5)
        btn_card.pack(pady=5)

        self.convert_btn = tk.Button(btn_card, text="CONVERT", bg=THEME["button"],
                                     fg=THEME["othertext"], 
                                     activebackground=THEME.get("button_hover", THEME["button"]),
                                     activeforeground=THEME["sectext"], width=15, bd=0,
                                     relief="flat", font=("Arial", 10, "bold"),
                                     command=self.convert_units)
        self.convert_btn.grid(row=0, column=0, columnspan=2, pady=(0,8))

        self.swap_btn = tk.Button(btn_card, text="SWAP", bg=THEME["button"],
                                  fg=THEME["othertext"], 
                                  activebackground=THEME.get("button_hover", THEME["button"]),
                                  activeforeground=THEME["sectext"], width=15, bd=0,
                                  relief="flat", font=("Arial", 10, "bold"),
                                  command=self.swap_units)
        self.swap_btn.grid(row=1, column=0, padx=5, pady=5)

        self.clear_btn = tk.Button(btn_card, text="CLEAR", bg=THEME["button"],
                                   fg=THEME["othertext"], 
                                   activebackground=THEME.get("button_hover", THEME["button"]),
                                   activeforeground=THEME["sectext"], width=15, bd=0,
                                   relief="flat", font=("Arial", 10, "bold"), 
                                   command=self.clear_all)
        self.clear_btn.grid(row=2, column=0, columnspan=2, pady=(8,0))
        
        self.copy_btn = tk.Button(btn_card, text="COPY", bg=THEME["button"],
                                  fg=THEME["othertext"], 
                                  activebackground=THEME.get("button_hover", THEME["button"]),
                                  activeforeground=THEME["sectext"], width=15, bd=0,
                                  relief="flat", font=("Arial", 10, "bold"),
                                  command=self.copy_result)
        self.copy_btn.grid(row=1, column=1, padx=5, pady=5)

        #FORMULA
        formula_frame = tk.Frame(main, bg=THEME["bg"])
        formula_frame.pack(pady=5)

        tk.Label(formula_frame, text="Formula",
                 bg=THEME["bg"], fg="white", font=("Arial", 12, "bold")).pack()

        tk.Label(formula_frame, textvariable=self.formula,
                 bg=THEME["bg"], fg=THEME["sectext"], font=("Arial", 10, "bold")).pack()


       #HISTORY
        history_frame = tk.Frame(main, bg=THEME["bg"])
        history_frame.pack(pady=5, fill="both", expand=True)
        
        tk.Label(history_frame, text="History",
                 bg=THEME["bg"], fg=THEME["text"], font=("Arial", 12, "bold")).pack()
        
        list_frame = tk.Frame(history_frame, bg=THEME["bg"])
        list_frame.pack()
        
        arrow_frame = tk.Frame(list_frame, bg=THEME["bg"])
        arrow_frame.pack(side="right", padx=(5,0))

        self.history_list = tk.Listbox(list_frame,
                                       bg=THEME["panel"], fg=THEME["sectext"],
                                       width=55, height=8)
        
        self.history_list.pack(side="left")
        up_btn = tk.Button(arrow_frame, text="▲", width=2,
                           bg=THEME["button"], fg=THEME["text"],
                           bd=0, relief="flat",
                           command=lambda: self.history_list.yview_scroll(-1, "units"))

        up_btn.pack(pady=(0,90))
        
        down_btn = tk.Button(arrow_frame, text="▼", width=2,
                             bg=THEME["button"], fg=THEME["text"],
                             bd=0, relief="flat",
                             command=lambda: self.history_list.yview_scroll(1, "units"))
        
        down_btn.pack()
        
        self._refresh_history()
        tk.Button(history_frame, text="Clear History", 
                  bg=THEME["button"], fg=THEME["othertext"],
                  command=self.clear_history).pack(pady=5)


    def _refresh_history(self):
        self.history_list.delete(0, tk.END)
    
        for item in self.history:
            self.history_list.insert(tk.END, item)
            
    def _load_category(self, event=None):

        category = self.category.get()
    
        if category == "Temperature":
            units = ["Celsius", "Fahrenheit", "Kelvin"]
        else:
            units = list(self.categories[category].keys())
    
        self.from_box["values"] = units
        self.to_box["values"] = units
    
        # default selection
        if units:
            self.from_unit.set(units[0])
            self.to_unit.set(units[1] if len(units) > 1 else units[0])
    
        self.formula.set("")
        self.value.set("")
        self.result.set("")
        
        self.value_entry.focus()
        
    def convert_units(self):

        value_text = self.value.get().strip()

        if not value_text:
            self.result.set("Enter a value")
            return
        
        try:
            value = float(value_text)
        except:
            self.result.set("Invalid input")
            return
    
        category = self.category.get()
        from_u = self.from_unit.get()
        to_u = self.to_unit.get()
    
        if not category or not from_u or not to_u:
            return
    
        #TEMPERATURE
        if category == "Temperature":
            result = convert_temp(value, from_u, to_u)
    
            formula = self._temp_formula(from_u, to_u)
    
        #NORMAL UNITS
        else:
            table = self.categories[category]
            result = convert(value, from_u, to_u, table)
            
            factor = table[from_u] / table[to_u]
            formula = f"{to_u} = {from_u} *{factor : 6g}"
    
        #DISPLAY
        self.result.set(round(result, 6))
        self.formula.set(formula)
    
        #HISTORY
        text = f"{value} {from_u} → {round(result, 6)} {to_u}"

        self.history = add_history(self.history, text)
        self._refresh_history()
        
    def swap_units(self):

        a = self.from_unit.get()
        b = self.to_unit.get()
    
        self.from_unit.set(b)
        self.to_unit.set(a)

    def clear_all(self):

        self.value.set("")
        self.result.set("")
        self.formula.set("")
        
    def _temp_formula(self, from_u, to_u):

        if from_u == to_u:
            return f"1 {from_u} = 1 {to_u}"
    
        if from_u == "Celsius" and to_u == "Fahrenheit":
            return "°F = (°C × 9/5) + 32"
    
        if from_u == "Celsius" and to_u == "Kelvin":
            return "K = °C + 273.15"
    
        if from_u == "Fahrenheit" and to_u == "Celsius":
            return "°C = (°F − 32) × 5/9"
    
        if from_u == "Fahrenheit" and to_u == "Kelvin":
            return "K = (°F − 32) × 5/9 + 273.15"
    
        if from_u == "Kelvin" and to_u == "Celsius":
            return "°C = K − 273.15"
    
        if from_u == "Kelvin" and to_u == "Fahrenheit":
            return "°F = (K − 273.15) × 9/5 + 32"
    
        return ""
    
    def clear_history(self):
        self.history = []
        self._refresh_history()
        
        from history import save_history
        save_history([])
        
    def copy_result(self):

        result = self.result.get()
    
        if result:
            self.clipboard_clear()
            self.clipboard_append(result)
            self.update()
            
    def resize_canvas(self, event):
        self.canvas.itemconfig(self.canvas_window, width=event.width)
            
    def mouse_scroll(self, event):
        self.canvas.yview_scroll(int(-event.delta/120), "units")
     
if __name__ == "__main__":
    app = UnitConverterApp()
    app.mainloop()