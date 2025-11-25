import os
import shutil
import glob

def reset_data():
    files_to_delete = [
        "user_portfolio.json",
        "user_data.json",
        "user_preferences.json",
        "event_log.json"
    ]
    
    dirs_to_delete = [
        "chroma_db"
    ]
    
    # Delete specific files
    for file in files_to_delete:
        if os.path.exists(file):
            try:
                os.remove(file)
                print(f"Deleted: {file}")
            except Exception as e:
                print(f"Error deleting {file}: {e}")
        else:
            print(f"Not found: {file}")

    # Delete directories
    for directory in dirs_to_delete:
        if os.path.exists(directory):
            try:
                shutil.rmtree(directory)
                print(f"Deleted directory: {directory}")
            except Exception as e:
                print(f"Error deleting directory {directory}: {e}")
        else:
            print(f"Not found directory: {directory}")

    # Delete log files
    for log_file in glob.glob("*.log"):
        try:
            os.remove(log_file)
            print(f"Deleted log: {log_file}")
        except Exception as e:
            print(f"Error deleting log {log_file}: {e}")

    print("Data reset complete.")

if __name__ == "__main__":
    reset_data()
