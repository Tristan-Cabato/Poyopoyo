import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# Add the current directory to the Python path to import Artifact module
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import Artifact

class CharacterStatTracker:
    def __init__(self, master):
        self.master = master
        master.title('Genshin Impact Stat Tracker')
        master.geometry('800x600')

        # Character Base Stats Frame
        character_frame = ttk.LabelFrame(master, text='Character Base Stats')
        character_frame.grid(row=0, column=0, padx=10, pady=10, sticky='nsew')

        # Main Stat Dropdown
        ttk.Label(character_frame, text='Main Stat:').grid(row=0, column=0, sticky='w')
        self.main_stat_var = tk.StringVar()
        main_stat_options = [
            'HP', 'ATK', 'DEF', 'Elemental Mastery', 
            'CRIT Rate', 'CRIT DMG', 'Energy Recharge'
        ]
        self.main_stat_dropdown = ttk.Combobox(
            character_frame, 
            textvariable=self.main_stat_var, 
            values=main_stat_options,
            state='readonly'
        )
        self.main_stat_dropdown.grid(row=0, column=1, padx=5, pady=5)
        self.main_stat_dropdown.set('Select Main Stat')

        # Main Stat Value Entry
        ttk.Label(character_frame, text='Main Stat Value:').grid(row=1, column=0, sticky='w')
        self.main_stat_value_var = tk.StringVar()
        self.main_stat_value_entry = ttk.Entry(
            character_frame, 
            textvariable=self.main_stat_value_var
        )
        self.main_stat_value_entry.grid(row=1, column=1, padx=5, pady=5)

        # Weapon Frame
        weapon_frame = ttk.LabelFrame(master, text='Weapon Stats')
        weapon_frame.grid(row=1, column=0, padx=10, pady=10, sticky='nsew')

        # Weapon Type Dropdown
        ttk.Label(weapon_frame, text='Weapon Type:').grid(row=0, column=0, sticky='w')
        self.weapon_type_var = tk.StringVar()
        weapon_type_options = [
            'Sword', 'Claymore', 'Polearm', 'Bow', 'Catalyst'
        ]
        self.weapon_type_dropdown = ttk.Combobox(
            weapon_frame, 
            textvariable=self.weapon_type_var, 
            values=weapon_type_options,
            state='readonly'
        )
        self.weapon_type_dropdown.grid(row=0, column=1, padx=5, pady=5)
        self.weapon_type_dropdown.set('Select Weapon Type')

        # Weapon Base ATK Entry
        ttk.Label(weapon_frame, text='Base ATK:').grid(row=1, column=0, sticky='w')
        self.weapon_base_atk_var = tk.StringVar()
        self.weapon_base_atk_entry = ttk.Entry(
            weapon_frame, 
            textvariable=self.weapon_base_atk_var
        )
        self.weapon_base_atk_entry.grid(row=1, column=1, padx=5, pady=5)

        # Weapon Percentage Stat Entry
        ttk.Label(weapon_frame, text='Percentage Stat:').grid(row=2, column=0, sticky='w')
        self.weapon_percentage_stat_var = tk.StringVar()
        weapon_percentage_stat_options = [
            'CRIT Rate', 'CRIT DMG', 'ATK%', 'Energy Recharge'
        ]
        self.weapon_percentage_stat_dropdown = ttk.Combobox(
            weapon_frame, 
            textvariable=self.weapon_percentage_stat_var, 
            values=weapon_percentage_stat_options,
            state='readonly'
        )
        self.weapon_percentage_stat_dropdown.grid(row=2, column=1, padx=5, pady=5)
        self.weapon_percentage_stat_dropdown.set('Select Percentage Stat')

        # Weapon Percentage Value Entry
        ttk.Label(weapon_frame, text='Percentage Value:').grid(row=3, column=0, sticky='w')
        self.weapon_percentage_value_var = tk.StringVar()
        self.weapon_percentage_value_entry = ttk.Entry(
            weapon_frame, 
            textvariable=self.weapon_percentage_value_var
        )
        self.weapon_percentage_value_entry.grid(row=3, column=1, padx=5, pady=5)

        # Artifact Selection Frame
        artifact_selection_frame = ttk.LabelFrame(master, text='Artifact Selection')
        artifact_selection_frame.grid(row=2, column=0, columnspan=2, padx=10, pady=10, sticky='nsew')

        # Artifact Piece Dropdown
        ttk.Label(artifact_selection_frame, text='Artifact Piece:').grid(row=0, column=0, sticky='w')
        self.artifact_piece_var = tk.StringVar()
        artifact_piece_options = [
            'Flower', 'Feather', 'Sands', 'Goblet', 'Circlet'
        ]
        self.artifact_piece_dropdown = ttk.Combobox(
            artifact_selection_frame, 
            textvariable=self.artifact_piece_var, 
            values=artifact_piece_options,
            state='readonly'
        )
        self.artifact_piece_dropdown.grid(row=0, column=1, padx=5, pady=5)
        self.artifact_piece_dropdown.set('Select Artifact Piece')

        # Artifact Main Stat Dropdown
        ttk.Label(artifact_selection_frame, text='Main Stat:').grid(row=1, column=0, sticky='w')
        self.artifact_main_stat_var = tk.StringVar()
        artifact_main_stat_options = [
            'HP', 'HP%', 'ATK', 'ATK%', 'DEF', 'DEF%', 
            'Elemental Mastery', 'Energy Recharge', 
            'CRIT Rate', 'CRIT DMG'
        ]
        self.artifact_main_stat_dropdown = ttk.Combobox(
            artifact_selection_frame, 
            textvariable=self.artifact_main_stat_var, 
            values=artifact_main_stat_options,
            state='readonly'
        )
        self.artifact_main_stat_dropdown.grid(row=1, column=1, padx=5, pady=5)
        self.artifact_main_stat_dropdown.set('Select Main Stat')

        # Generate Artifact Button
        self.generate_artifact_button = ttk.Button(
            artifact_selection_frame, 
            text='Generate Artifact', 
            command=self.generate_artifact
        )
        self.generate_artifact_button.grid(row=2, column=0, columnspan=2, padx=5, pady=5)

        # Artifact Log Frame
        artifact_frame = ttk.LabelFrame(master, text='Artifact Log')
        artifact_frame.grid(row=0, column=1, rowspan=2, padx=10, pady=10, sticky='nsew')

        # Artifact Log Text Widget
        self.artifact_log_text = tk.Text(
            artifact_frame, 
            wrap=tk.WORD, 
            width=40, 
            height=20
        )
        self.artifact_log_text.grid(row=0, column=0, padx=5, pady=5)

        # Configure grid weights
        master.grid_columnconfigure(0, weight=1)
        master.grid_columnconfigure(1, weight=1)
        master.grid_rowconfigure(0, weight=1)
        master.grid_rowconfigure(1, weight=1)

        # Bind events to update automatically
        self.main_stat_dropdown.bind('<<ComboboxSelected>>', self.update_stats)
        self.main_stat_value_entry.bind('<KeyRelease>', self.update_stats)
        self.weapon_type_dropdown.bind('<<ComboboxSelected>>', self.update_stats)
        self.weapon_base_atk_entry.bind('<KeyRelease>', self.update_stats)

    def update_stats(self, event=None):
        # Clear previous log
        self.artifact_log_text.delete(1.0, tk.END)

        # Validate and log inputs
        main_stat = self.main_stat_var.get()
        weapon_type = self.weapon_type_var.get()

        try:
            main_stat_value = float(self.main_stat_value_var.get()) if self.main_stat_value_var.get() else 0
            weapon_base_atk = float(self.weapon_base_atk_var.get()) if self.weapon_base_atk_var.get() else 0
            weapon_percentage_stat = self.weapon_percentage_stat_var.get()
            weapon_percentage_value = float(self.weapon_percentage_value_var.get()) if self.weapon_percentage_value_var.get() else 0

            # Log character base stats
            self.artifact_log_text.insert(tk.END, 'Character Base Stats:\n')
            self.artifact_log_text.insert(tk.END, f'Main Stat: {main_stat} - {main_stat_value}\n')
            self.artifact_log_text.insert(tk.END, f'Weapon Type: {weapon_type}\n')
            self.artifact_log_text.insert(tk.END, f'Weapon Base ATK: {weapon_base_atk}\n')
            self.artifact_log_text.insert(tk.END, f'Weapon Percentage Stat: {weapon_percentage_stat} - {weapon_percentage_value}%\n\n')

            # Simulate artifact generation (optional)
            self.artifact_log_text.insert(tk.END, 'Artifact Simulation:\n')
            
        except ValueError:
            self.artifact_log_text.insert(tk.END, 'Please enter valid numeric values.\n')

    def generate_artifact(self):
        # Validate artifact piece and main stat selection
        artifact_piece = self.artifact_piece_var.get()
        artifact_main_stat = self.artifact_main_stat_var.get()

        if not artifact_piece or artifact_piece == 'Select Artifact Piece':
            messagebox.showerror('Error', 'Please select an artifact piece')
            return

        if not artifact_main_stat or artifact_main_stat == 'Select Main Stat':
            messagebox.showerror('Error', 'Please select a main stat')
            return

        # Generate artifact using Artifact module
        try:
            artifact = Artifact.ArtifactPiece(artifact_piece, artifact_main_stat)
            artifact_details = artifact.display_artifact_details()

            # Display artifact details in log
            self.artifact_log_text.insert(tk.END, f'Generated Artifact:\n{artifact_details}\n')
        except Exception as e:
            messagebox.showerror('Artifact Generation Error', str(e))

def main():
    root = tk.Tk()
    app = CharacterStatTracker(root)
    root.mainloop()

if __name__ == '__main__':
    main()