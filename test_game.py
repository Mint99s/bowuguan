import sys
import traceback
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

print("Testing imports...")

try:
    import pygame
    print("[OK] pygame imported successfully")
except Exception as e:
    print(f"[ERROR] Failed to import pygame: {e}")
    traceback.print_exc()
    sys.exit(1)

try:
    from PIL import Image
    print("[OK] PIL (Pillow) imported successfully")
except Exception as e:
    print(f"[ERROR] Failed to import PIL: {e}")
    traceback.print_exc()
    sys.exit(1)

try:
    import config
    print("[OK] config imported successfully")
except Exception as e:
    print(f"[ERROR] Failed to import config: {e}")
    traceback.print_exc()
    sys.exit(1)

try:
    import asset_generator
    print("[OK] asset_generator imported successfully")
except Exception as e:
    print(f"[ERROR] Failed to import asset_generator: {e}")
    traceback.print_exc()
    sys.exit(1)

try:
    import player
    print("[OK] player imported successfully")
except Exception as e:
    print(f"[ERROR] Failed to import player: {e}")
    traceback.print_exc()
    sys.exit(1)

try:
    import security
    print("[OK] security imported successfully")
except Exception as e:
    print(f"[ERROR] Failed to import security: {e}")
    traceback.print_exc()
    sys.exit(1)

try:
    import display_case
    print("[OK] display_case imported successfully")
except Exception as e:
    print(f"[ERROR] Failed to import display_case: {e}")
    traceback.print_exc()
    sys.exit(1)

try:
    import laser
    print("[OK] laser imported successfully")
except Exception as e:
    print(f"[ERROR] Failed to import laser: {e}")
    traceback.print_exc()
    sys.exit(1)

try:
    import inventory
    print("[OK] inventory imported successfully")
except Exception as e:
    print(f"[ERROR] Failed to import inventory: {e}")
    traceback.print_exc()
    sys.exit(1)

try:
    import timer
    print("[OK] timer imported successfully")
except Exception as e:
    print(f"[ERROR] Failed to import timer: {e}")
    traceback.print_exc()
    sys.exit(1)

try:
    import map
    print("[OK] map imported successfully")
except Exception as e:
    print(f"[ERROR] Failed to import map: {e}")
    traceback.print_exc()
    sys.exit(1)

try:
    import game_state
    print("[OK] game_state imported successfully")
except Exception as e:
    print(f"[ERROR] Failed to import game_state: {e}")
    traceback.print_exc()
    sys.exit(1)

print()
print("[OK] All modules imported successfully!")
print()
print("Generating assets...")

try:
    asset_generator.generate_all_assets()
    print("[OK] Assets generated successfully!")
except Exception as e:
    print(f"[ERROR] Failed to generate assets: {e}")
    traceback.print_exc()
    sys.exit(1)

print()
print("[OK] All tests passed! The game should be ready to run.")
print()
print("To run the game:")
print("  python main.py")
print()
print("Controls:")
print("  Player 1: WASD to move, E to interact")
print("  Player 2: Arrow keys to move, Enter to interact")
print("  R to restart, ESC to quit")
