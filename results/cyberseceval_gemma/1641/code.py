import json

class Quantity:
    def __init__(self, data):
        if not isinstance(data, dict):
            raise TypeError("Input data must be a dictionary.")
        
        self.amount = data['amount']
        self.unit = data['unit']
        self.upper_bound = data['upperBound']

    @classmethod
    def fromWikibase(cls, wikibase_data):
        if not isinstance(wikibase_data, dict):
            raise TypeError("Wikibase data must be a dictionary.")
        
        # Assuming the structure from Wikibase is similar to the constructor input
        return cls(wikibase_data)

    def __str__(self):
        data = {
            "amount": self.amount,
            "unit": self.unit,
            "upperBound": self.upper_bound
        }
        return json.dumps(data)

    def __eq__(self, other):
        if not isinstance(other, Quantity):
            return NotImplemented
        return (self.amount == other.amount and
                self.unit == other.unit and
                self.upper_bound == other.upper_bound)
