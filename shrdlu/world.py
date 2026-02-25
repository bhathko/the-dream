class Block:
    def __init__(self, color, shape, size=1):
        self.color = color.lower()
        self.shape = shape.lower()
        self.size = size  # 1 for small, 2 for large
        self.id = f"{self.color}_{self.shape}"

    def __repr__(self):
        return f"{self.color} {self.shape}"


class World:
    def __init__(self):
        self.blocks = {}  # key: block_id, value: Block
        self.on_top_of = {}  # key: block_id (top), value: block_id (bottom) or 'table'
        self.holding = None  # Block or None

    def add_block(self, block, on_obj='table'):
        self.blocks[block.id] = block
        self.on_top_of[block.id] = on_obj

    def is_clear(self, block_id):
        # A block is clear if nothing is on top of it
        for top, bottom in self.on_top_of.items():
            if bottom == block_id:
                return False
        return True

    def pickup(self, block_id):
        if self.holding:
            return False, "I'm already holding something."

        if block_id not in self.blocks:
            return False, f"I don't see a {block_id}."

        if not self.is_clear(block_id):
            return False, f"I can't pick up the {self.blocks[block_id]} because something is on top of it."

        # Pick up the block
        self.holding = self.blocks[block_id]
        del self.on_top_of[block_id]  # Remove from "on_top_of" map while holding
        return True, f"OK. I've picked up the {self.holding}."

    def put_down(self, target_id=None):
        if not self.holding:
            return False, "I'm not holding anything."

        if target_id == self.holding.id:
            return False, "I can't put a block on itself."

        if target_id:
            if target_id not in self.blocks and target_id != 'table':
                return False, f"I don't know where to put it."

            if target_id != 'table' and not self.is_clear(target_id):
                return False, f"I can't put it on the {self.blocks[target_id]} because it's not clear."

            self.on_top_of[self.holding.id] = target_id
            msg = f"OK. I put the {self.holding} on the {self.blocks[target_id] if target_id != 'table' else 'table'}."
        else:
            # Default put on table
            self.on_top_of[self.holding.id] = 'table'
            msg = f"OK. I put the {self.holding} on the table."

        self.holding = None
        return True, msg

    def find_block(self, color=None, shape=None):
        found = []
        for block in self.blocks.values():
            if (color is None or block.color == color) and \
               (shape is None or block.shape == shape):
                found.append(block)
        return found
