"""
NAME:Gideon Gikuma
ID:CIT-223-009/2024
CAT 1 Question 2(b)
"""
import time

class Environment:
    def __init__(self):
        # Initialize a 2-room environment. 1 = Dirty, 0 = Clean.
        self.rooms = {'A': 1, 'B': 1} 
        
    def is_clean(self):
        # Checks if all rooms are clean
        return self.rooms['A'] == 0 and self.rooms['B'] == 0

class VacuumAgent:
    def __init__(self, start_location):
        self.location = start_location
        
    def perceive_and_act(self, environment):
        # Percept: (Location, Status)
        status = environment.rooms[self.location]
        print(f"Agent is in Room {self.location}. Status is {'Dirty' if status == 1 else 'Clean'}.")
        
        # Action Rules
        if status == 1:
            print("Action: SUCK dirt.")
            environment.rooms[self.location] = 0 # Clean the room
        else:
            # Move to the other room
            if self.location == 'A':
                print("Action: MOVE RIGHT to Room B.")
                self.location = 'B'
            else:
                print("Action: MOVE LEFT to Room A.")
                self.location = 'A'

# --- Execution ---
env = Environment()
agent = VacuumAgent(start_location='A')

print("--- Starting Vacuum Agent ---")
step = 1
# Run until the environment is entirely clean
while not env.is_clean():
    print(f"\nStep {step}:")
    agent.perceive_and_act(env)
    step += 1
    time.sleep(1) # Pause for readability

print("\n--- Environment is fully cleaned! Agent powering down. ---")