from .world import World
from .parser import Parser

class Engine:
    def __init__(self, world):
        self.world = world

    def execute(self, command):
        if not command:
            return "I didn't understand that."

        action = command.get("action")
        target_desc = command.get("target")
        dest_desc = command.get("destination")

        if action == "pickup":
            return self.handle_pickup(target_desc)
        elif action == "put":
            return self.handle_put(target_desc, dest_desc)
        elif action == "find":
            return self.handle_find(target_desc)

        return "I don't know how to do that."

    def resolve_block(self, desc):
        if not desc:
            return []

        if desc.get("type") == "table":
            return ["table"]

        color = desc.get("color")
        shape = desc.get("shape")

        candidates = self.world.find_block(color, shape)
        return candidates

    def format_desc(self, desc):
        if not desc:
            return "thing"
        if desc.get("type") == "table":
            return "table"
        parts = []
        if desc.get("color"): parts.append(desc["color"])
        if desc.get("shape"): parts.append(desc["shape"])
        return " ".join(parts)

    def handle_pickup(self, target_desc):
        candidates = self.resolve_block(target_desc)

        if not candidates:
            return f"I can't find any {self.format_desc(target_desc)}."

        last_msg = ""
        # Try to pick a clear one.
        for block in candidates:
            if self.world.is_clear(block.id):
                success, msg = self.world.pickup(block.id)
                if success:
                    return msg
                last_msg = msg

        # If none succeeded, try to pick up the first one to get a representative error message
        success, msg = self.world.pickup(candidates[0].id)
        return msg

    def handle_put(self, target_desc, dest_desc):
        target_block = None

        if self.world.holding:
            # We are holding something. Does target_desc match it?
            if target_desc:
                holding = self.world.holding
                matches = True
                if target_desc.get("color") and target_desc["color"] != holding.color:
                    matches = False
                if target_desc.get("shape") and target_desc["shape"] != holding.shape:
                    matches = False

                if not matches:
                    return f"I'm holding the {holding}, not a {self.format_desc(target_desc)}."

            target_block = self.world.holding
        else:
            if not target_desc:
                return "What do you want me to put?"

            # We need to find and pick up the target
            candidates = self.resolve_block(target_desc)
            if not candidates:
                return f"I can't find any {self.format_desc(target_desc)}."

            # Try to find one we can pick up
            picked_up = False
            last_msg = ""
            for block in candidates:
                success, msg = self.world.pickup(block.id)
                if success:
                    target_block = block
                    picked_up = True
                    break
                last_msg = msg

            if not picked_up:
                return f"I can't pick up the {self.format_desc(target_desc)}. {last_msg}"

        # Now we are holding target_block. Where to put it?
        if not dest_desc:
            # Put on table?
            success, msg = self.world.put_down()
            return msg

        # Resolve destination
        dest_candidates = self.resolve_block(dest_desc)
        if not dest_candidates:
            return f"I can't find the {self.format_desc(dest_desc)}."

        dest_target = dest_candidates[0]

        if dest_target == "table":
             success, msg = self.world.put_down('table')
             return msg
        else:
             success, msg = self.world.put_down(dest_target.id)
             return msg

    def handle_find(self, target_desc):
        candidates = self.resolve_block(target_desc)
        if not candidates:
            return f"I don't see any {self.format_desc(target_desc)}."

        names = [str(b) for b in candidates]
        return f"I see: {', '.join(names)}"
