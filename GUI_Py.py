from tkinter import *
from tkinter import messagebox, filedialog, ttk
from PIL import Image, ImageTk
from io import BytesIO
import os, mysql.connector

w = Tk()
w.geometry('1920x1080')
w.configure(bg="#000000")
w.title("iHouse - Property Management System")
current_section = None
current_right_frame = None

nav_frame = Frame(w, bg="#000000", height=60)
nav_frame.pack(side="top", fill="x", padx=0, pady=0)
nav_frame.pack_propagate(False)

def create_nav_button(parent, column, text, bcolor, fcolor, cmd):
    def on_enter(e): btn['background'], btn['foreground'] = bcolor, fcolor
    def on_leave(e): btn['background'], btn['foreground'] = fcolor, bcolor
    btn = Button(parent, text=text, fg=bcolor, bg=fcolor, border=0, activeforeground=fcolor,
                 activebackground=bcolor, command=cmd, font=("Arial", 12, "bold"), padx=10, pady=15)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    btn.grid(row=0, column=column, sticky="nsew")
    parent.grid_columnconfigure(column, weight=1)

main_container = Frame(w, bg="#000000")
main_container.pack(fill="both", expand=True, padx=0, pady=0)
left_sidebar = Frame(main_container, bg="#000000", width=400)
left_sidebar.pack(side="left", fill="y", padx=0, pady=0)
left_sidebar.pack_propagate(False)
right_content = Frame(main_container, bg="#000000")
right_content.pack(side="right", fill="both", expand=True, padx=0, pady=0)

def clear_right_content():
    global current_right_frame
    if current_right_frame is not None:
        current_right_frame.destroy()
        current_right_frame = None

def clear_left_sidebar():
    for widget in left_sidebar.winfo_children(): widget.destroy()

def show_home():
    global current_section, current_right_frame
    if current_section == "home": return
    current_section = "home"
    clear_left_sidebar()
    clear_right_content()
    Frame(left_sidebar, bg="#000000").pack(expand=True, fill="both")
    Label(left_sidebar, text="iHouse", font=("Segoe UI", 48, "bold"), bg="#000000", fg="white").pack(pady=(0, 5))
    Label(left_sidebar, text="Property Management System", font=("Segoe UI", 15, "bold"), bg="#000000", fg="white").pack(pady=(0, 15))
    desc = ("")
    Label(left_sidebar, text=desc, font=("Segoe UI", 9), bg="#000000", fg="#cccccc",
          wraplength=360, justify="left").pack(padx=20, pady=(0, 10))
    Frame(left_sidebar, bg="#000000").pack(expand=True, fill="both")
    current_right_frame = Frame(right_content, bg="#000000")
    current_right_frame.pack(fill="both", expand=True, padx=20, pady=20)
    image_label = Label(current_right_frame, bg="#000000")
    image_label.place(x=0, y=0, relwidth=1, relheight=1)
    image_paths = [
        "images/wallpaperflare.com_wallpaper.jpg", "images/mike-swigunski-k9Zeq6EH_bk-unsplash.jpg",
        "images/christian-lambert-vmIWr0NnpCQ-unsplash.jpg", "images/pexels-nicida-14682511.jpg",
        "images/pexels-ahmetcotur-28054874.jpg", "images/pexels-anastasiya-vragova-22991246-6711592.jpg",
        "images/pexels-thanhhoa-tran-640546-1488327.jpg"
    ]
    def display_image_direct(image_path):
        if current_section != "home": return
        try:
            if os.path.exists(image_path):
                img = Image.open(image_path)
                w.update_idletasks()
                width = max(current_right_frame.winfo_width(), 1400)
                height = max(current_right_frame.winfo_height(), 700)
                img = img.resize((width, height), Image.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                image_label.config(image=photo)
                image_label.image = photo
        except Exception as e: print("Error displaying image: ", e)
    x = [0]
    def move():
        if current_section != "home": return
        if x[0] >= len(image_paths): x[0] = 0
        display_image_direct(image_paths[x[0]])
        x[0] += 1
        w.after(12000, move)
    move()

def format_indian_number(num):
    num = int(num)
    s = str(num)
    if len(s) <= 3: return s
    result = ""
    s_reversed = s[::-1]
    for i, digit in enumerate(s_reversed):
        if i == 3 or (i > 3 and (i - 3) % 2 == 0):
            result = ',' + result
        result = digit + result
    return result

def number_to_words_indian(num):
    num = int(num)
    if num == 0: return "Zero Rupees"
    ones = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
    tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]
    teens = ["Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"]
    scales = [(10000000, "Crore"), (100000, "Lakh"), (1000, "Thousand"), (100, "Hundred")]
    
    def convert_hundreds(n):
        result = ""
        if n >= 100:
            result += ones[n // 100] + " Hundred "
            n %= 100
        if n >= 20:
            result += tens[n // 10]
            if n % 10: result += " " + ones[n % 10]
        elif n >= 10:
            result += teens[n - 10]
        elif n > 0:
            result += ones[n]
        return result.strip()
    
    result = ""
    for scale, name in scales:
        if num >= scale:
            result += convert_hundreds(num // scale) + " " + name + " "
            num %= scale
    if num > 0: result += convert_hundreds(num) + " "
    return result.strip() + " Rupees"

def show_calculator():
    global current_section, current_right_frame
    if current_section == "calculator": return
    current_section = "calculator"
    clear_left_sidebar()
    clear_right_content()
    history = []
    Frame(left_sidebar, bg="#000000").pack(expand=True, fill="both")
    Label(left_sidebar, text="CALCULATOR", font=("Segoe UI", 24, "bold"), bg="#000000", fg="violet").pack(pady=10)
    current_right_frame = Frame(right_content, bg="#000000")
    current_right_frame.pack(fill="both", expand=True)
    Label(current_right_frame, text="PROPERTY CALCULATOR", font=("Arial", 24, "bold"), bg="#000000", fg="white").pack(pady=20)
    display_area = Frame(current_right_frame, bg="#000000")
    display_area.pack(fill="both", expand=True, padx=20, pady=20)
    Label(display_area, text="Select an option from the left →", font=("Arial", 16), bg="#000000", fg="#ffcc00").pack(expand=True)

    def calc_price_screen():
        display_area.winfo_children()[0].destroy()
        f = Frame(display_area, bg="#000000")
        f.pack(fill="both", expand=True)
        Label(f, text="Calculate Property Price", font=("Arial", 18, "bold"), bg="#000000", fg="white").pack(pady=20)
        Label(f, text="Area (sqft):", bg="#000000", fg="white", font=("Arial", 14)).pack(pady=10)
        area_e = Entry(f, font=("Arial", 14), width=30); area_e.pack(pady=5)
        Label(f, text="BHK:", bg="#000000", fg="white", font=("Arial", 14)).pack(pady=10)
        bhk_e = Entry(f, font=("Arial", 14), width=30); bhk_e.pack(pady=5)
        res = Label(f, text="", bg="#000000", fg="#ffcc00", font=("Arial", 16, "bold"), wraplength=600); res.pack(pady=20)
        res_words = Label(f, text="", bg="#000000", fg="#90ee90", font=("Arial", 12, "italic"), wraplength=600); res_words.pack(pady=10)
        def calc():
            try:
                area, bhk = float(area_e.get()), int(bhk_e.get())
                total = 2000 * area + 100000 * bhk
                formatted = format_indian_number(total)
                words = number_to_words_indian(total)
                res.config(text=f"Estimated Price:\n₹{formatted}")
                res_words.config(text=words)
                history.append(f"Price: ₹{formatted} (Area: {area}sqft, BHK: {bhk})")
            except ValueError: messagebox.showerror("Error", "Please enter valid numbers")
        Button(f, text="Calculate", command=calc, bg="#ffcc00", fg="black", font=("Arial", 12), width=20).pack(pady=15)

    def calc_rent_screen():
        display_area.winfo_children()[0].destroy()
        f = Frame(display_area, bg="#000000")
        f.pack(fill="both", expand=True)
        Label(f, text="Calculate Rent", font=("Arial", 18, "bold"), bg="#000000", fg="white").pack(pady=20)
        Label(f, text="Area (sqft):", bg="#000000", fg="white", font=("Arial", 14)).pack(pady=10)
        area_e = Entry(f, font=("Arial", 14), width=30); area_e.pack(pady=5)
        res = Label(f, text="", bg="#000000", fg="#ffcc00", font=("Arial", 16, "bold"), wraplength=600); res.pack(pady=20)
        res_words = Label(f, text="", bg="#000000", fg="#90ee90", font=("Arial", 12, "italic"), wraplength=600); res_words.pack(pady=10)
        def calc():
            try:
                area = float(area_e.get())
                rent = 25 * area
                formatted = format_indian_number(rent)
                words = number_to_words_indian(rent)
                res.config(text=f"Estimated Rent:\n₹{formatted}/month")
                res_words.config(text=words)
                history.append(f"Rent: ₹{formatted} (Area: {area}sqft)")
            except ValueError: messagebox.showerror("Error", "Please enter a valid number")
        Button(f, text="Calculate", command=calc, bg="#ffcc00", fg="black", font=("Arial", 12), width=20).pack(pady=15)

    def show_history_screen():
        display_area.winfo_children()[0].destroy()
        f = Frame(display_area, bg="#000000")
        f.pack(fill="both", expand=True)
        Label(f, text="Calculation History", font=("Arial", 18, "bold"), bg="#000000", fg="white").pack(pady=10)
        t = Text(f, bg="#000000", fg="white", font=("Arial", 12), wrap=WORD)
        t.pack(fill="both", expand=True, padx=10, pady=10)
        t.insert(END, "\n".join(history) if history else "No calculations yet.")
        t.config(state="disabled")

    for txt, cmd in [("Calculate Price", calc_price_screen), ("Calculate Rent", calc_rent_screen),
                     ("View History", show_history_screen)]:
        Button(left_sidebar, text=txt, bg="#25dae9", fg="black", font=("Arial", 10),
              width=20, command=cmd).pack(pady=8, padx=10)
    Frame(left_sidebar, bg="#000000").pack(expand=True, fill="both")

def show_buyer():
    global current_section, current_right_frame
    if current_section == "buyer": return
    current_section = "buyer"
    clear_left_sidebar()
    clear_right_content()
    try:
        db = mysql.connector.connect(host="localhost", user="root", password="mranjith4631", database="ihouse")
        cursor = db.cursor()
        db_connected = True
    except Exception:
        db_connected, cursor, db = False, None, None
    Frame(left_sidebar, bg="#000000").pack(expand=True, fill="both")
    Label(left_sidebar, text="BUY PROPERTY", font=("Segoe UI", 24, "bold"), bg="#000000", fg="#ffcc66").pack(pady=10)
    Label(left_sidebar, text="Buyer Details", font=("Arial", 12, "bold"), bg="#000000", fg="#ffcc66").pack(pady=10)
    Label(left_sidebar, text="Your Name:", bg="#000000", fg="white").pack(pady=3)
    name_entry = Entry(left_sidebar, font=("Arial", 10), width=25); name_entry.pack(pady=2)
    Label(left_sidebar, text="Phone Number:", bg="#000000", fg="white").pack(pady=3)
    phone_entry = Entry(left_sidebar, font=("Arial", 10), width=25); phone_entry.pack(pady=2)
    
    current_right_frame = Frame(right_content, bg="#000000")
    current_right_frame.pack(fill="both", expand=True)
    
    # Top frame with title and buttons
    top_frame = Frame(current_right_frame, bg="#000000")
    top_frame.pack(fill="x", padx=20, pady=10)
    Label(top_frame, text="AVAILABLE PROPERTIES", font=("Arial", 20, "bold"), bg="#000000", fg="white").pack(side="left")
    
    # Main content frame
    content_frame = Frame(current_right_frame, bg="#000000")
    content_frame.pack(fill="both", expand=True, padx=20, pady=10)
    
    # Left side: Property list
    list_frame = Frame(content_frame, bg="#000000")
    list_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))
    
    cols = [("ID", 40), ("Property", 120), ("Owner", 100), ("Phone", 100),
            ("BHK", 50), ("SqFt", 80), ("Price", 100), ("Location", 100)]
    tree = ttk.Treeview(list_frame, columns=[c[0] for c in cols], height=20)
    tree.column("#0", width=0, stretch=NO)
    for name, w_val in cols:
        tree.column(name, anchor=W, width=w_val)
        tree.heading(name, text=name)
    tree.pack(fill="both", expand=True)
    
    # Right side: Image preview
    image_frame = Frame(content_frame, bg="gray20", width=300)
    image_frame.pack(side="right", fill="both", padx=(10, 0))
    image_frame.pack_propagate(False)
    
    image_label = Label(image_frame, text="Select a property\nto view image", 
                       font=("Arial", 12), bg="gray20", fg="white")
    image_label.pack(fill="both", expand=True, padx=10, pady=10)
    
    selected_property_data = [None]
    
    def fetch_properties():
        if not db_connected or cursor is None: return
        try:
            cursor.execute("SELECT * FROM properties ORDER BY id ASC")
            for row in tree.get_children(): tree.delete(row)
            for prop in cursor.fetchall():
                tree.insert('', 'end', values=tuple(prop[:8]))
        except Exception: pass
    
    def on_property_select(event):
        """Update image preview when property is selected"""
        selected = tree.selection()
        if not selected:
            image_label.config(image='', text="Select a property\nto view image")
            selected_property_data[0] = None
            return
        
        try:
            prop_id = tree.item(selected, 'values')[0]
            cursor.execute("SELECT * FROM properties WHERE id = %s", (prop_id,))
            prop = cursor.fetchone()
            
            if prop:
                selected_property_data[0] = prop
                # Try to load image from file path (assuming column 9 is image path)
                try:
                    if len(prop) > 9 and prop[9]:  # image path in column 9
                        if os.path.exists(prop[9]):
                            img = Image.open(prop[9])
                            img = img.resize((280, 300), Image.LANCZOS)
                            photo = ImageTk.PhotoImage(img)
                            image_label.config(image=photo, text="")
                            image_label.image = photo
                        else:
                            image_label.config(image='', text="Image file\nnot found")
                    else:
                        image_label.config(image='', text="No image\navailable")
                except Exception:
                    image_label.config(image='', text="Error loading\nimage")
        except Exception as e:
            image_label.config(image='', text=f"Error: {str(e)}")
    
    tree.bind('<<TreeviewSelect>>', on_property_select)
    
    # Buttons frame below
    button_frame = Frame(current_right_frame, bg="#000000")
    button_frame.pack(fill="x", padx=20, pady=10)
    
    def view_full_image():
        if selected_property_data[0] is None:
            messagebox.showinfo("Info", "Select a property first")
            return
        prop = selected_property_data[0]
        image_path = None
        if len(prop) > 9 and prop[9]:
            image_path = prop[9]
        open_image_viewer(image_path=image_path, title=f"Property Image - {prop[1]}")
    
    def purchase():
        selected, name, phone = tree.selection(), name_entry.get(), phone_entry.get()
        if not selected:
            messagebox.showinfo("Info", "Select a property"); return
        if not name or not phone:
            messagebox.showinfo("Info", "Enter your name and phone"); return
        try:
            prop = tree.item(selected, 'values')
            # Fetch full property data including image path
            cursor.execute("SELECT * FROM properties WHERE id = %s", (prop[0],))
            full_prop = cursor.fetchone()
            
            # Create confirmation window
            confirm_window = Toplevel(w)
            confirm_window.geometry('900x700')
            confirm_window.title("Confirm Property Purchase")
            confirm_window.configure(bg="#000000")
            confirm_window.grab_set()
            
            # Main content frame
            main_frame = Frame(confirm_window, bg="#000000")
            main_frame.pack(fill="both", expand=True, padx=20, pady=20)
            
            # Title
            Label(main_frame, text="CONFIRM PROPERTY PURCHASE", font=("Arial", 18, "bold"), bg="#000000", fg="#ffcc66").pack(pady=10)
            
            # Content in two columns
            content = Frame(main_frame, bg="#000000")
            content.pack(fill="both", expand=True)
            
            # Left: Details
            details_frame = Frame(content, bg="#000000")
            details_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))
            
            Label(details_frame, text="PROPERTY DETAILS", font=("Arial", 14, "bold"), bg="#000000", fg="#ffcc00").pack(anchor="w", pady=10)
            
            details = [
                ("Property:", full_prop[1]),
                ("Owner:", full_prop[2]),
                ("Location:", full_prop[7]),
                ("", ""),
                ("BHK:", f"{full_prop[4]} BHK"),
                ("Square Feet:", f"{full_prop[5]} sqft"),
                ("", ""),
                ("BUYER DETAILS", ""),
                ("Name:", name),
                ("Phone:", phone),
                ("", ""),
                ("PRICE", ""),
                ("Total Price:", f"₹{format_indian_number(full_prop[6])}"),
            ]
            
            for label, value in details:
                if label == "BUYER DETAILS" or label == "PRICE":
                    Label(details_frame, text=label, font=("Arial", 12, "bold"), bg="#000000", fg="#ffcc00").pack(anchor="w", pady=(10, 5))
                elif label == "":
                    Label(details_frame, text="", bg="#000000").pack()
                else:
                    frame = Frame(details_frame, bg="#000000")
                    frame.pack(fill="x", pady=3)
                    Label(frame, text=label, font=("Arial", 10, "bold"), bg="#000000", fg="white", width=15, anchor="w").pack(side="left")
                    Label(frame, text=value, font=("Arial", 10), bg="#000000", fg="#90ee90", wraplength=250).pack(side="left", fill="x", expand=True)
            
            # Right: Image
            image_right_frame = Frame(content, bg="gray20", width=350)
            image_right_frame.pack(side="right", fill="both", padx=(10, 0))
            image_right_frame.pack_propagate(False)
            
            image_right_label = Label(image_right_frame, text="Property Image", font=("Arial", 12), bg="gray20", fg="white")
            image_right_label.pack(fill="both", expand=True, padx=10, pady=10)
            
            try:
                if len(full_prop) > 9 and full_prop[9] and os.path.exists(full_prop[9]):
                    img = Image.open(full_prop[9])
                    img = img.resize((330, 400), Image.LANCZOS)
                    photo = ImageTk.PhotoImage(img)
                    image_right_label.config(image=photo, text="")
                    image_right_label.image = photo
                else:
                    image_right_label.config(text="No image\navailable")
            except Exception:
                image_right_label.config(text="Error loading\nimage")
            
            # Buttons
            button_frame = Frame(confirm_window, bg="#000000")
            button_frame.pack(fill="x", padx=20, pady=20)
            
            def confirm_purchase():
                try:
                    if db_connected:
                        # Log transaction
                        cursor.execute('''CREATE TABLE IF NOT EXISTS transaction_history
                                       (id INT AUTO_INCREMENT PRIMARY KEY, transaction_type VARCHAR(50),
                                        property_name VARCHAR(255), owner_name VARCHAR(255),
                                        buyer_seller_name VARCHAR(255), phone VARCHAR(20),
                                        bhk INT, square_feet FLOAT, price FLOAT, location VARCHAR(255),
                                        transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
                        
                        cursor.execute('''INSERT INTO transaction_history 
                                       (transaction_type, property_name, owner_name, buyer_seller_name, phone, bhk, square_feet, price, location)
                                       VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)''',
                                     ('BUY', full_prop[1], full_prop[2], name, phone, full_prop[4], full_prop[5], full_prop[6], full_prop[7]))
                        
                        # Delete property
                        cursor.execute("DELETE FROM properties WHERE id = %s", (prop[0],))
                        db.commit()
                        
                        confirm_window.destroy()
                        fetch_properties()
                        messagebox.showinfo("Success", "Property purchased successfully!\nTransaction recorded in History.")
                    else:
                        messagebox.showerror("Error", "Database connection failed")
                except Exception as e:
                    messagebox.showerror("Error", str(e))
            
            Button(button_frame, text="Confirm Purchase", bg="#90ee90", fg="black", font=("Arial", 11), width=20, command=confirm_purchase).pack(side="left", padx=5)
            Button(button_frame, text="Cancel", bg="#ff6666", fg="black", font=("Arial", 11), width=20, command=confirm_window.destroy).pack(side="left", padx=5)
            
        except Exception as e: 
            messagebox.showerror("Error", str(e))

    Button(button_frame, text="View Image", bg="#ffcc66", fg="black", font=("Arial", 11), command=view_full_image).pack(side="left", padx=5)
    Button(button_frame, text="Purchase Selected", bg="#ffcc66", fg="black", font=("Arial", 11), command=purchase).pack(side="left", padx=5)
    
    Frame(left_sidebar, bg="#000000").pack(expand=True, fill="both")
    fetch_properties()

def show_seller():
    global current_section, current_right_frame
    if current_section == "seller": return
    current_section = "seller"
    clear_left_sidebar()
    clear_right_content()
    Frame(left_sidebar, bg="#000000").pack(expand=True, fill="both")
    Label(left_sidebar, text="SELL PROPERTY", font=("Segoe UI", 24, "bold"), bg="#000000", fg="#25dae9").pack(pady=10)
    Label(left_sidebar, text="Property Details", font=("Arial", 12, "bold"), bg="#000000", fg="#25dae9").pack(pady=10)
    entries = {}
    for field in ["Property Name", "Owner Name", "Phone Number", "BHK", "Square Feet", "Price", "Location"]:
        Label(left_sidebar, text=field + ":", bg="#000000", fg="white", font=("Arial", 9)).pack(pady=2)
        e = Entry(left_sidebar, font=("Arial", 9), width=25); e.pack(pady=2)
        entries[field] = e
    current_right_frame = Frame(right_content, bg="#000000")
    current_right_frame.pack(fill="both", expand=True)
    Label(current_right_frame, text="PROPERTY IMAGE PREVIEW", font=("Arial", 20, "bold"), bg="#000000", fg="white").pack(pady=10)
    image_placeholder = Label(current_right_frame, text="Property Image\n\nClick 'Select Image' to upload",
                             font=("Arial", 16), bg="gray20", fg="white", width=100, height=30)
    image_placeholder.pack(fill="both", expand=True, padx=20, pady=20)
    selected_image = [None]  # [image_path]

    def select_image():
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.png *.gif")])
        if file_path:
            try:
                selected_image[0] = file_path  # Store the file path
                img = ImageTk.PhotoImage(Image.open(file_path).resize((1200, 850), Image.LANCZOS))
                image_placeholder.config(image=img, text="")
                image_placeholder.image = img
            except Exception: messagebox.showerror("Error", "Failed to load image")

    def submit_property():
        try:
            bhk, sqft, price = int(entries["BHK"].get()), float(entries["Square Feet"].get()), float(entries["Price"].get())
        except ValueError:
            messagebox.showerror("Error", "Invalid numeric input"); return
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="mranjith4631", database="ihouse")
            cur = conn.cursor()
            
            # Create properties table with image_path column
            cur.execute('''CREATE TABLE IF NOT EXISTS properties
                         (id INT AUTO_INCREMENT PRIMARY KEY, property_name VARCHAR(255),
                          owner_name VARCHAR(255), phone_number VARCHAR(20), bhk INT,
                          square_feet FLOAT, price FLOAT, location VARCHAR(255), image LONGBLOB,
                          image_path VARCHAR(500))''')
            
            cur.execute('''INSERT INTO properties (property_name, owner_name, phone_number, bhk, square_feet, price, location, image_path)
                         VALUES (%s, %s, %s, %s, %s, %s, %s, %s)''',
                       (entries["Property Name"].get(), entries["Owner Name"].get(), entries["Phone Number"].get(),
                        bhk, sqft, price, entries["Location"].get(), selected_image[0]))
            
            # Log as SELL transaction in history
            cur.execute('''CREATE TABLE IF NOT EXISTS transaction_history
                           (id INT AUTO_INCREMENT PRIMARY KEY, transaction_type VARCHAR(50),
                            property_name VARCHAR(255), owner_name VARCHAR(255),
                            buyer_seller_name VARCHAR(255), phone VARCHAR(20),
                            bhk INT, square_feet FLOAT, price FLOAT, location VARCHAR(255),
                            transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
            
            cur.execute('''INSERT INTO transaction_history 
                           (transaction_type, property_name, owner_name, buyer_seller_name, phone, bhk, square_feet, price, location)
                           VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)''',
                         ('SELL', entries["Property Name"].get(), entries["Owner Name"].get(), entries["Owner Name"].get(), 
                          entries["Phone Number"].get(), bhk, sqft, price, entries["Location"].get()))
            
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Property listed successfully!")
            for e in entries.values(): e.delete(0, END)
            image_placeholder.config(image='', text="Property Image\n\nClick 'Select Image' to upload")
            selected_image[0] = None
        except Exception as e: messagebox.showerror("Error", str(e))
    
    Button(left_sidebar, text="Select Image", bg="#25dae9", fg="black",
          font=("Arial", 10), width=20, command=select_image).pack(pady=10)
    Button(left_sidebar, text="List Property", bg="#25dae9", fg="black",
          font=("Arial", 10), width=20, command=submit_property).pack(pady=5)
    Frame(left_sidebar, bg="#000000").pack(expand=True, fill="both")

def open_image_viewer(image_data=None, image_path=None, title="Property Image Viewer"):
    """Open a new window to view an image"""
    viewer = Toplevel(w)
    viewer.geometry('800x600')
    viewer.title(title)
    viewer.configure(bg="#000000")
    viewer.grab_set()
    
    img_label = Label(viewer, bg="#000000")
    img_label.pack(fill="both", expand=True, padx=10, pady=10)
    
    try:
        if image_path and os.path.exists(image_path):
            img = Image.open(image_path)
            img = img.resize((780, 580), Image.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            img_label.config(image=photo, text="")
            img_label.image = photo
        elif image_data:
            img = Image.open(BytesIO(image_data))
            img = img.resize((780, 580), Image.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            img_label.config(image=photo, text="")
            img_label.image = photo
        else:
            img_label.config(text="No image available", font=("Arial", 14), fg="white")
    except Exception as e:
        img_label.config(text=f"Error loading image: {str(e)}", font=("Arial", 12), fg="red")

def show_history():
    global current_section, current_right_frame
    if current_section == "history": return
    current_section = "history"
    clear_left_sidebar()
    clear_right_content()
    
    try:
        db = mysql.connector.connect(host="localhost", user="root", password="mranjith4631", database="ihouse")
        cursor = db.cursor()
        db_connected = True
    except Exception:
        db_connected, cursor, db = False, None, None
    
    Frame(left_sidebar, bg="#000000").pack(expand=True, fill="both")
    Label(left_sidebar, text="HISTORY", font=("Segoe UI", 24, "bold"), bg="#000000", fg="#90ee90").pack(pady=10)
    current_right_frame = Frame(right_content, bg="#000000")
    current_right_frame.pack(fill="both", expand=True)
    Label(current_right_frame, text="BUY/SELL TRANSACTION HISTORY", font=("Arial", 20, "bold"), bg="#000000", fg="white").pack(pady=10)
    
    tree_frame = Frame(current_right_frame, bg="#000000")
    tree_frame.pack(fill="both", expand=True, padx=20, pady=10)
    
    cols = [("ID", 40), ("Type", 60), ("Property", 120), ("Buyer/Seller", 120), ("Phone", 100), ("Price", 100), ("Date", 100)]
    tree = ttk.Treeview(tree_frame, columns=[c[0] for c in cols], height=20)
    tree.column("#0", width=0, stretch=NO)
    for col_name, col_width in cols:
        tree.column(col_name, anchor=W, width=col_width)
        tree.heading(col_name, text=col_name)
    tree.pack(fill="both", expand=True)
    
    button_frame = Frame(current_right_frame, bg="#000000")
    button_frame.pack(fill="x", padx=20, pady=10)
    
    def fetch_history():
        try:
            temp_db = mysql.connector.connect(host="localhost", user="root", password="mranjith4631", database="ihouse")
            temp_cursor = temp_db.cursor()
            
            # Create table if it doesn't exist
            temp_cursor.execute('''CREATE TABLE IF NOT EXISTS transaction_history
                           (id INT AUTO_INCREMENT PRIMARY KEY, transaction_type VARCHAR(50),
                            property_name VARCHAR(255), owner_name VARCHAR(255),
                            buyer_seller_name VARCHAR(255), phone VARCHAR(20),
                            bhk INT, square_feet FLOAT, price FLOAT, location VARCHAR(255),
                            transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
            temp_db.commit()
            
            temp_cursor.execute("SELECT id, transaction_type, property_name, buyer_seller_name, phone, price, transaction_date FROM transaction_history ORDER BY transaction_date ASC")
            records = temp_cursor.fetchall()
            for row in tree.get_children(): tree.delete(row)
            for record in records:
                tree.insert('', 'end', values=record)
            temp_db.close()
        except Exception as e:
            for row in tree.get_children(): tree.delete(row)
            tree.insert('', 'end', values=("Error", str(e), "", "", "", "", ""))
    
    def view_transaction_details():
        selected = tree.selection()
        if not selected:
            messagebox.showinfo("Info", "Select a transaction to view details")
            return
        try:
            trans_id = tree.item(selected, 'values')[0]
            temp_db = mysql.connector.connect(host="localhost", user="root", password="mranjith4631", database="ihouse")
            temp_cursor = temp_db.cursor()
            temp_cursor.execute('''SELECT id, transaction_type, property_name, owner_name, buyer_seller_name, 
                            phone, bhk, square_feet, price, location, transaction_date FROM transaction_history 
                            WHERE id = %s''', (trans_id,))
            record = temp_cursor.fetchone()
            temp_db.close()
            
            if record:
                details_window = Toplevel(w)
                details_window.geometry('600x700')
                details_window.title(f"Transaction #{record[0]} Details")
                details_window.configure(bg="#000000")
                details_window.grab_set()
                
                canvas = Canvas(details_window, bg="#000000", highlightthickness=0)
                scrollbar = ttk.Scrollbar(details_window, orient="vertical", command=canvas.yview)
                scrollable_frame = Frame(canvas, bg="#000000")
                scrollable_frame.bind(
                    "<Configure>",
                    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
                )
                canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
                canvas.configure(yscrollcommand=scrollbar.set)
                
                Label(scrollable_frame, text="TRANSACTION DETAILS", font=("Arial", 16, "bold"), bg="#000000", fg="white").pack(pady=10)
                
                details = [
                    ("Transaction Type:", record[1]),
                    ("Property Name:", record[2]),
                    ("Property Owner:", record[3]),
                    ("", ""),
                    ("Buyer/Seller Name:", record[4]),
                    ("Phone:", record[5]),
                    ("", ""),
                    ("Property Details:", ""),
                    ("  BHK:", f"{record[6]} BHK"),
                    ("  Square Feet:", f"{record[7]} sqft"),
                    ("  Location:", record[9]),
                    ("", ""),
                    ("Price:", f"₹{format_indian_number(record[8])}"),
                    ("Transaction Date:", record[10]),
                ]
                
                for label, value in details:
                    if label == "":
                        Label(scrollable_frame, text="", bg="#000000").pack()
                    else:
                        frame = Frame(scrollable_frame, bg="#000000")
                        frame.pack(fill="x", padx=15, pady=5)
                        Label(frame, text=label, font=("Arial", 11, "bold"), bg="#000000", fg="#ffcc00", width=20, anchor="w").pack(side="left")
                        Label(frame, text=value, font=("Arial", 11), bg="#000000", fg="white", wraplength=300, justify="left").pack(side="left", fill="x", expand=True)
                
                canvas.pack(side="left", fill="both", expand=True)
                scrollbar.pack(side="right", fill="y")
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    Button(button_frame, text="View Details", bg="#90ee90", fg="black", font=("Arial", 10), command=view_transaction_details).pack(side="left", padx=5)
    Button(button_frame, text="Refresh", bg="#90ee90", fg="black", font=("Arial", 10), command=fetch_history).pack(side="left", padx=5)
    
    Frame(left_sidebar, bg="#000000").pack(expand=True, fill="both")
    fetch_history()

def exit_app(): w.destroy()

nav_frame.grid_rowconfigure(0, weight=1)
for i, (txt, clr, cmd) in enumerate([("H O M E", "#ffcc00", show_home), ("C A L C U L A T O R", "violet", show_calculator),
                                      ("B U Y", "#ffcc66", show_buyer), ("S E L L", "#25dae9", show_seller),
                                      ("H I S T O R Y", "#90ee90", show_history), ("E X I T", "red", exit_app)]):
    create_nav_button(nav_frame, i, txt, clr, "#000000", cmd)
show_home()
w.mainloop()
