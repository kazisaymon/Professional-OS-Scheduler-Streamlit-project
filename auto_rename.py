import os

# Folder path যেখানে files আছে
folder_path = r"C:\Users\kaazi\OneDrive\Desktop\streamlit_project_professional"

# Mapping: কোন file কোন extension হবে
rename_map = {
    "app.py.txt": "app.py",
    "scheduler.py.txt": "scheduler.py",
    "requirements.txt.txt": "requirements.txt",
    "README.md.txt": "README.md"
}

for old_name, new_name in rename_map.items():
    old_path = os.path.join(folder_path, old_name)
    new_path = os.path.join(folder_path, new_name)
    if os.path.exists(old_path):
        os.rename(old_path, new_path)
        print(f"Renamed: {old_name} → {new_name}")
    else:
        print(f"File not found: {old_name}")

print("\n✅ All files renamed successfully!")
