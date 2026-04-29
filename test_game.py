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
    import random
    import math
    print("[OK] Standard libraries imported successfully")
except Exception as e:
    print(f"[ERROR] Failed to import standard libraries: {e}")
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
    print(f"  - Patrol modes: PATH={security.Guard.PATROL_PATH}, RANDOM={security.Guard.PATROL_RANDOM}, CIRCULAR={security.Guard.PATROL_CIRCULAR}")
    print(f"  - Guard states: MOVING={security.Guard.STATE_MOVING}, PAUSED={security.Guard.STATE_PAUSED}, LOOKING_AROUND={security.Guard.STATE_LOOKING_AROUND}")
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
print("Testing Guard patrol modes...")

try:
    test_patrol_points = [(100, 100), (200, 100), (200, 200), (100, 200)]
    
    guard1 = security.Guard((150, 150), config.GUARD_COLOR, test_patrol_points)
    guard1.set_patrol_mode(security.Guard.PATROL_PATH)
    print(f"  [OK] Guard 1: PATH patrol mode set")
    
    guard2 = security.Guard((300, 300), config.GUARD_COLOR, test_patrol_points)
    guard2.set_patrol_mode(security.Guard.PATROL_RANDOM, radius=150)
    print(f"  [OK] Guard 2: RANDOM patrol mode set (radius=150)")
    
    guard3 = security.Guard((500, 500), config.GUARD_COLOR, test_patrol_points)
    guard3.set_patrol_mode(security.Guard.PATROL_CIRCULAR, radius=100)
    print(f"  [OK] Guard 3: CIRCULAR patrol mode set (radius=100)")
    
    print(f"  [OK] Guard attributes:")
    print(f"    - speed: {guard1.speed}")
    print(f"    - detection_radius: {guard1.detection_radius}")
    print(f"    - detection_angle: {math.degrees(guard1.detection_angle):.1f} degrees")
    print(f"    - initial state: {guard1.state}")
    
except Exception as e:
    print(f"[ERROR] Failed to test guard patrol modes: {e}")
    traceback.print_exc()
    sys.exit(1)

print()
print("[OK] Guard patrol modes tested successfully!")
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
print("[OK] All tests passed!")
print()
print("=" * 50)
print("NEW FEATURES ADDED:")
print("=" * 50)
print()
print("1. Enhanced Guard Patrol System:")
print("   - Three patrol modes:")
print("     * PATH: Follows predefined waypoints (back and forth)")
print("     * RANDOM: Moves randomly within a radius")
print("     * CIRCULAR: Patrols in a circular pattern")
print()
print("   - Guard states:")
print("     * MOVING: Actively moving to target")
print("     * PAUSED: Standing still for 1-3 seconds")
print("     * LOOKING_AROUND: Turning head left and right")
print()
print("   - Alert levels:")
print("     * 0: Normal (yellow vision cone)")
print("     * 1: Suspicious (orange vision cone)")
print("     * 2: Alerted (red vision cone - detected player)")
print()
print("2. Enhanced UI Display:")
print("   - Semi-transparent UI panels with rounded corners")
print("   - Multiple font sizes for better hierarchy")
print("   - Pulsing timer warning when time < 30s")
print("   - Gold-colored gem counter")
print("   - Bottom control hint bar")
print()
print("3. Enhanced Visual Effects:")
print("   - Segmented rope with pulsing alpha")
print("   - Rope sag effect when stretched")
print("   - Interaction particles when pressing E/Enter")
print()
print("4. Enhanced Game Over/Win Screens:")
print("   - Semi-transparent overlay")
print("   - Text shadows for depth")
print("   - Pulsing win title animation")
print("   - Multi-layer glow effect on win screen")
print()
print("=" * 50)
print("To run the game: python main.py")
print("=" * 50)
