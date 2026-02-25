import sys
import os

# Ensure we can import modules from the current directory
sys.path.append(os.getcwd())

from shrdlu.world import World, Block
from shrdlu.parser import Parser
from shrdlu.engine import Engine

def setup_world():
    w = World()

    # Add some blocks
    b1 = Block("red", "block")
    b2 = Block("green", "block")
    b3 = Block("blue", "block")
    b4 = Block("red", "pyramid")
    b5 = Block("green", "pyramid")

    w.add_block(b1) # on table
    w.add_block(b2) # on table
    w.add_block(b3, on_obj=b1.id) # blue block on red block
    w.add_block(b4) # on table
    w.add_block(b5) # on table

    return w

def main():
    print("Welcome to Modern SHRDLU!")
    print("I can understand commands like 'pick up the red block', 'put it on the green block', 'find the blue block'.")
    print("Type 'quit' or 'exit' to stop.")

    world = setup_world()
    parser = Parser()
    engine = Engine(world)

    while True:
        try:
            user_input = input("SHRDLU> ")
            if user_input.lower() in ["quit", "exit"]:
                print("Goodbye!")
                break

            if not user_input.strip():
                continue

            command = parser.parse(user_input)
            response = engine.execute(command)
            print(response)

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
