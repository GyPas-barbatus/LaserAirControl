import tkinter as tk
from tkinter import filedialog, messagebox
import os

def main(param_standard=False,path = None, path_output = None) :

    if path==None :
        path = selection_gcode()
    if path_output == None :
        path_output = modify_filename(path, suffix="_assistance_air")
    #Ajout des commandes M8 et M9 au début et à la fin
    with open(path, 'r') as fichier,open(path_output, 'w') as fichier_output:
        fichier_output.write("M8\n")
        for ligne in fichier:
            fichier_output.write(ligne)
        fichier_output.write("M9\n")

def selection_gcode():
    def browse_file():
        filepath = filedialog.askopenfilename(
            title="Sélectionnez un fichier G-CODE",
            filetypes=[("G-CODE files", "*.gcode *.nc *.txt"), ("Tous les fichiers", "*.*")]
        )
        if filepath:
            entry_var.set(filepath)
            validate_button.config(state=tk.NORMAL)

    def validate():
        path_select = entry_var.get()
        if path_select:
            print(f"G-CODE sélectionné : {path_select}")
            root.quit()  # stop mainloop
        else:
            messagebox.showwarning("Attention", "Veuillez sélectionner un fichier G-CODE")

    # Créer la fenêtre principale
    root = tk.Tk()
    root.title("Sélection G-CODE")

    # Dimensions de la fenêtre
    window_width = 500
    window_height = 150

    # Obtenir dimensions écran
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    # Position X (collé à gauche avec une petite marge)
    pos_x = 50  
    # Position Y (centré verticalement)
    pos_y = (screen_height // 2) - (window_height // 2)

    # Appliquer géométrie
    root.geometry(f"{window_width}x{window_height}+{pos_x}+{pos_y}")

    # Texte d’instruction
    label = tk.Label(root, text="Sélectionnez un fichier G-CODE :")
    label.pack(pady=10)

    # Champ texte + bouton parcourir
    entry_var = tk.StringVar()
    entry = tk.Entry(root, textvariable=entry_var, width=60)
    entry.pack(padx=10, pady=5)

    browse_button = tk.Button(root, text="Parcourir", command=browse_file)
    browse_button.pack(pady=5)

    # Bouton Valider (désactivé par défaut)
    validate_button = tk.Button(root, text="Valider", state=tk.DISABLED, command=validate)
    validate_button.pack(pady=10)

    root.mainloop()

    selected_path = entry_var.get()
    root.destroy()
    return selected_path

def modify_filename(path, suffix="", new_ext=None):
    """
    Modifie le nom du fichier (avant extension) en ajoutant un suffixe
    et éventuellement change l'extension.

    Arguments :
        path (str)     : chemin complet du fichier
        suffix (str)   : texte à ajouter avant l'extension (ex: "_mod")
        new_ext (str)  : nouvelle extension (ex: ".txt" ou "txt").
                         Si None, garde l'extension existante.

    Retourne :
        str : nouveau chemin du fichier
    """
    directory, filename = os.path.split(path)
    name, ext = os.path.splitext(filename)

    # Normaliser l’extension (ajouter le "." si absent)
    if new_ext is not None:
        if not new_ext.startswith("."):
            new_ext = "." + new_ext
    else:
        new_ext = ext

    new_filename = f"{name}{suffix}{new_ext}"
    return os.path.join(directory, new_filename)


if __name__ == "__main__" :
    main(False)



