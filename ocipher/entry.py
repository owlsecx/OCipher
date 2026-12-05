import sys
from .menu import main_menu, color, C


def main():
    try:
        main_menu()
    except KeyboardInterrupt:
        print(color("\n\n  [!] Interrupted by user. Exiting...\n", C.YELLOW))
        sys.exit(0)
    except Exception as e:
        print(color(f"\n  [✘] Error: {e}", C.RED))
        sys.exit(1)
