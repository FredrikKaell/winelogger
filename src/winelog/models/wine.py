class Wine:
    def __init__(self, producer, grapes, country, region, note, rating):
        self.country = country
        self.region = region
        self.producer = producer
        self.grapes = grapes
        self.rating = rating
        self.note = note
        
    def present_wine(self):
        return(f"Country : {self.country} \nRegion : {self.region} \nProducer : {self.producer} \nGrapes : {",".join(self.grapes)} \nRating : {self.rating} \n\nNotes : \n{self.note}")
    
    @classmethod
    def from_dict(cls, data:dict):
        return cls(
            data.get("country", "N/A"),
            data.get("region", "N/A"),
            data.get("producer", "N/A"),
            data.get("grapes", []),
            data.get("rating", "N/A"),
            data.get("note", "N/A")
        )