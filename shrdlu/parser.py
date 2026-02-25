import re

class Parser:
    def __init__(self):
        self.colors = ["red", "green", "blue", "yellow", "white", "black"]
        self.shapes = ["block", "pyramid", "box", "cube", "sphere"]
        self.actions = {
            "pickup": ["pick up", "take", "grab", "get"],
            "put": ["put", "place", "drop", "move"],
            "find": ["find", "where", "show"]
        }

    def parse(self, text):
        text = text.lower().strip()

        # Identify action
        action = None
        for act, keywords in self.actions.items():
            for kw in keywords:
                if kw in text:
                    action = act
                    break
            if action:
                break

        if not action:
            return None # Return None to indicate failure

        target_text = text
        destination_text = None

        # Split by preposition
        # We prioritize 'on' for placement, but 'to' is also possible for 'move'
        split_words = [" on ", " to ", " onto "]
        for sw in split_words:
            if sw in text:
                parts = text.split(sw, 1) # Split only on the first occurrence
                target_text = parts[0]
                destination_text = parts[1]
                break

        # Identify target (e.g., "red block")
        target = self.extract_entity(target_text)

        # Identify destination (e.g., "the green block")
        destination = None
        if destination_text:
            destination = self.extract_entity(destination_text)

        return {
            "action": action,
            "target": target,
            "destination": destination
        }

    def extract_entity(self, text):
        found_color = None
        found_shape = None
        is_table = False

        # Tokenize simply by splitting
        tokens = text.split()

        for token in tokens:
            # Clean token (remove punctuation)
            clean_token = re.sub(r'[^\w\s]', '', token)

            if clean_token == 'table':
                is_table = True
            elif clean_token in self.colors:
                found_color = clean_token
            elif clean_token in self.shapes:
                found_shape = clean_token

        if is_table:
            return {"type": "table"}

        if found_color or found_shape:
            return {"color": found_color, "shape": found_shape}
        return None
