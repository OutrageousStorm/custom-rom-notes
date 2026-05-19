#!/usr/bin/env python3
"""rom_compare.py -- Compare Android ROM features side-by-side
Lists LineageOS vs Pixel Experience vs GrapheneOS vs etc with feature matrix
"""
import json, sys

ROMS = {
    "LineageOS": {"privacy": 8, "performance": 8, "customization": 9, "updates": 7, "battery": 8},
    "Pixel Experience": {"privacy": 7, "performance": 9, "customization": 5, "updates": 9, "battery": 7},
    "GrapheneOS": {"privacy": 10, "performance": 8, "customization": 4, "updates": 8, "battery": 8},
    "DivestOS": {"privacy": 9, "performance": 7, "customization": 8, "updates": 6, "battery": 7},
    "Paranoid Android": {"privacy": 8, "performance": 8, "customization": 8, "updates": 7, "battery": 8},
}

def compare():
    print("\n📊 Android ROM Comparison Matrix\n")
    categories = list(next(iter(ROMS.values())).keys())
    
    # Header
    print(f"{'ROM':<25}", end="")
    for cat in categories:
        print(f" {cat:<12}", end="")
    print()
    print("─" * 90)
    
    # Rows
    for rom, scores in sorted(ROMS.items(), key=lambda x: sum(x[1].values()), reverse=True):
        print(f"{rom:<25}", end="")
        for cat in categories:
            score = scores[cat]
            bar = "█" * score + "░" * (10 - score)
            print(f" {bar:<12}", end="")
        print()
    
    print("\n(10=best, 1=worst)")
    
    # Find best for each category
    print("\n🏆 Best in each category:")
    for cat in categories:
        best = max(ROMS.items(), key=lambda x: x[1][cat])
        print(f"  • {cat:<20} {best[0]} ({best[1][cat]}/10)")

if __name__ == "__main__":
    compare()
