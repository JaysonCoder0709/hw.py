import os

def shutdown_windows(delay_seconds=0):
    
    if delay_seconds < 0:
        print("Delay cannot be negative. Setting delay to 0.")
        delay_seconds = 0
    command = f"shutdown /s /t {delay_seconds}"
    os.system(command)
    print(f"System will shut down in {delay_seconds} seconds.")

def restart_windows(delay_seconds=0):
    
    if delay_seconds < 0:
        print("Delay cannot be negative. Setting delay to 0.")
        delay_seconds = 0
    command = f"shutdown /r /t {delay_seconds}"
    os.system(command)
    print(f"System will restart in {delay_seconds} seconds.")

def logoff_windows():
    
    os.system("shutdown /l")
    print("User will be logged off.")

if __name__ == "__main__":
   
    print("Choose an action:")
    print("1. Shutdown")
    print("2. Restart")
    print("3. Logoff")
    choice = input("Enter your choice (1-3): ")

    if choice == '1':
        delay = int(input("Enter shutdown delay in seconds: "))
        shutdown_windows(delay)
    elif choice == '2':
        delay = int(input("Enter restart delay in seconds: "))
        restart_windows(delay)
    elif choice == '3':
        logoff_windows()
    else:
        print("Invalid choice.")