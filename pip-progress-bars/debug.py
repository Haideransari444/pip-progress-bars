#!/usr/bin/env python3
"""
Debug script to test progress bar rendering
Run this to see if the progress bars work independently
"""

from pip_progress_bars import ProgressBarRenderer
import time

print("\n" + "="*70)
print("Testing Progress Bar Rendering")
print("="*70 + "\n")

# Test 1: Fire theme with arrows
print("Test 1: Fire theme with arrows")
renderer = ProgressBarRenderer(
    shape="arrows",
    theme="fire",
    speed="smooth",
    message="Test Fire Theme"
)

renderer.start()
for i in range(0, 101, 2):
    renderer.update_progress(i)
    time.sleep(0.05)
renderer.stop()

print("\n✅ Test 1 complete!\n")
time.sleep(1)

# Test 2: Ocean blue with waves
print("Test 2: Ocean blue with waves")
renderer = ProgressBarRenderer(
    shape="waves",
    theme="ocean_blue",
    speed="fast",
    message="Test Ocean Theme"
)

renderer.start()
for i in range(0, 101, 5):
    renderer.update_progress(i)
    time.sleep(0.03)
renderer.stop()

print("\n✅ Test 2 complete!\n")
time.sleep(1)

# Test 3: Rainbow with stars
print("Test 3: Rainbow with stars")
renderer = ProgressBarRenderer(
    shape="stars",
    theme="rainbow",
    speed="smooth",
    message="Test Rainbow Theme"
)

renderer.start()
for i in range(0, 101, 1):
    renderer.update_progress(i)
    time.sleep(0.02)
renderer.stop()

print("\n✅ Test 3 complete!\n")

print("="*70)
print("If you saw colorful animated progress bars, the renderer works!")
print("If not, your terminal might not support ANSI colors.")
print("="*70 + "\n")