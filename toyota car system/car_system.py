engine_running = False

print("Press 'w' to start the car,")

while True:
    key = input(">> ").lower().strip()

    if key == "w":
        if not engine_running:
            engine_running = True
            print("Engine started!")
        else:
            print("Engine is already running.")
    elif key == "q":
        print("Exiting...")
        break
    else:
        print(". Press 'w' to start or 'q' to quit.")
        