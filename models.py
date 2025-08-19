from enum import Enum

class ParcelStatus(Enum):
    REGISTERED = "Registered"
    IN_TRANSIT = "In Transit"
    OUT_FOR_DELIVERY = "Out for Delivery"
    DELIVERED = "Delivered"

class Parcel:
    def __init__(self, parcel_id, sender, receiver, weight):
        self.parcel_id = parcel_id
        self.sender = sender
        self.receiver = receiver
        self.weight = weight
        self.status = ParcelStatus.REGISTERED

class CourierService:
    def __init__(self):
        self.parcels = []
        self.ids = set()

    def register_parcel(self, parcel_id, sender, receiver, weight):
        if parcel_id in self.ids:
            raise ValueError("Parcel ID already exists!")
        parcel = Parcel(parcel_id, sender, receiver, weight)
        self.parcels.append(parcel)
        self.ids.add(parcel_id)
        return parcel

    def get_parcel(self, parcel_id):
        return next((p for p in self.parcels if str(p.parcel_id) == str(parcel_id)), None)

    def update_status(self, parcel_id, status):
        p = self.get_parcel(parcel_id)
        if p:
            p.status = status

    def search_parcels(self, query="", status=None):
        results = []
        for p in self.parcels:
            if (query.lower() in str(p.parcel_id).lower() or
                query.lower() in p.sender.lower() or
                query.lower() in p.receiver.lower()):
                if not status or p.status == status:
                    results.append(p)
        return results
