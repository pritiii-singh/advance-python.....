"""
Project 156: Story & Plot Hook Generator
Concepts: lists, random.choice, creative text assembly.
"""
import random

PROTAGONISTS = ["A disgraced astronaut", "A quirky baker", "A rogue AI engineer", "A time-traveling historian"]
SETTINGS = ["in a floating cyberpunk city", "inside an abandoned submarine", "on a remote Himalayan monastery", "in a parallel version of 1999"]
CONFLICTS = ["discovers a forbidden technology", "is framed for stealing the royal crown", "accidentally opens a portal to another dimension", "receives a transmission from their future self"]
TWISTS = ["and their closest companion is an undercover android.", "but their memories have been altered.", "while realizing the clock is ticking down to zero.", "and the villain is actually trying to save the world."]

def generate_plot():
    return f"{random.choice(PROTAGONISTS)} {random.choice(SETTINGS)} {random.choice(CONFLICTS)}, {random.choice(TWISTS)}"

def main():
    print("=== CREATIVE WRITING PLOT HOOK GENERATOR ===")
    while True:
        print("\n[HINT] Generated Story Hook:")
        print(f"\"{generate_plot()}\"")
        if input("\nGenerate another? (y/n): ").strip().lower() != 'y':
            break

if __name__ == "__main__":
    main()
