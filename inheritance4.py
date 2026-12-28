class DadaAmma:
    def __init__(self,walking_style,talking_style):
        self.walking_style=walking_style
        self.talking_style=talking_style
class NanuAnna(DadaAmma):
    def characteristics(self):
        print(f"Walking Style: {self.walking_style}\nTalking Style: {self.talking_style}.")
nanuanna=NanuAnna("to a bit bend of body","with strong thinking and correct response")
nanuanna.characteristics()