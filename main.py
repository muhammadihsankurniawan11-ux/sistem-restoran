from app import RestaurantApp

if __name__ == "__main__":
    try:
        RestaurantApp().run()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram berhenti.")