from app.database.connection import SessionLocal
from app.models.ride_request import RideRequest, RequestStatusEnum
from app.models.passenger import Passenger
from app.models.zone import Zone
from datetime import datetime

def create_pending_ride():
    db = SessionLocal()
    
    # Check if a passenger exists
    passenger = db.query(Passenger).first()
    if not passenger:
        print("No passenger found. Creating one...")
        # (Optional: create a passenger if none exists)
        return

    new_ride = RideRequest(
        passenger_id=passenger.passenger_id,
        zone_id=5,  # Valid zone_id found in database
        pickup_location="Sousse, Center",
        dropoff_location="Port El Kantaoui",
        pickup_lat=35.8256,
        pickup_lng=10.6084,
        dropoff_lat=35.8922,
        dropoff_lng=10.5985,
        estimated_distance=8.5,
        estimated_duration=15,
        status=RequestStatusEnum.pending,
        created_at=datetime.utcnow()
    )
    
    db.add(new_ride)
    db.commit()
    db.refresh(new_ride)
    print(f"Created pending ride request ID: {new_ride.request_id}")
    db.close()

if __name__ == "__main__":
    create_pending_ride()
