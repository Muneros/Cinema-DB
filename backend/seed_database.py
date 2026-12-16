import sys
import os
from pathlib import Path
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from decimal import Decimal
from datetime import datetime, timedelta
import random


BASE_DIR = Path(__file__).resolve().parent
sys.path.append(str(BASE_DIR))


from app.core.config import settings


from app.db.models.base import Base
from app.db.models.positions import Position
from app.db.models.employees import Employee
from app.db.models.customers import Customer
from app.db.models.people import Person
from app.db.models.genres import Genre
from app.db.models.movies import Movie
from app.db.models.movie_genres import MovieGenre
from app.db.models.movie_cast import MovieCast
from app.db.models.screening_rooms import ScreeningRoom
from app.db.models.seats import Seat
from app.db.models.screenings import Screening
from app.db.models.tickets import Ticket
from app.db.models.membership_types import MembershipType
from app.db.models.memberships import Membership
from app.db.models.concession_items import ConcessionItem
from app.db.models.concession_sales import ConcessionSale


print(f"Connect to the database: {settings.DATABASE_URL}")

engine = create_engine(settings.DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)

class CinemaSeeder:
    def __init__(self, session):
        self.session = session
        
    def seed_all(self):
        print("Starting database seeding...")
        
    
        try:
            if self.session.query(Movie).first():
                print("Database is already filled!")
                print("You should clear database to make it work!")
                return
        except Exception as e:
            print(f"Exception during processing data: {e}")
            return

        try:
            # Kolejność jest krytyczna ze względu na klucze obce!
            self.seed_positions()
            self.seed_employees()
            self.seed_customers()
            self.seed_membership_types()
            self.seed_memberships()
            self.seed_people()
            self.seed_genres()
            self.seed_movies()
            self.seed_movie_genres()
            self.seed_movie_cast()
            self.seed_screening_rooms()
            self.seed_seats()
            self.seed_screenings()
            self.seed_tickets()
            self.seed_concession_items()
            self.seed_concession_sales()
            
            self.session.commit()
            print("Database seeding completed successfully!")
        
        except Exception as e:
            self.session.rollback()
            print(f"Error during seeding: {e}")
            raise
    
    def seed_positions(self):
            print("→ Adding positions...")
            positions = [
                Position(position_name="Manager", base_hourly_rate=Decimal("25.00")),
                Position(position_name="Cashier", base_hourly_rate=Decimal("15.00")),
                Position(position_name="Usher", base_hourly_rate=Decimal("12.50")),
                Position(position_name="Projectionist", base_hourly_rate=Decimal("18.00")),
                Position(position_name="Concession Staff", base_hourly_rate=Decimal("13.50")),
                Position(position_name="Maintenance", base_hourly_rate=Decimal("16.00")),
            ]
            self.session.add_all(positions)
            self.session.flush()
    
    def seed_employees(self):
        print("→ Adding employees...")
        positions = self.session.query(Position).all()
        
        employees_data = [
            ("John", "Smith", "john.smith@cinema.com"),
            ("Emma", "Johnson", "emma.johnson@cinema.com"),
            ("Michael", "Williams", "michael.williams@cinema.com"),
            ("Sarah", "Brown", "sarah.brown@cinema.com"),
            ("David", "Jones", "david.jones@cinema.com"),
            ("Lisa", "Garcia", "lisa.garcia@cinema.com"),
            ("Robert", "Martinez", "robert.martinez@cinema.com"),
            ("Jennifer", "Rodriguez", "jennifer.rodriguez@cinema.com"),
        ]
        
        employees = []
        for first, last, email in employees_data:
            hire_date = datetime.now() - timedelta(days=random.randint(30, 730))
            position = random.choice(positions)
            
            employee = Employee(
                position_id=position.id,
                first_name=first,
                last_name=last,
                email=email,
                hire_date=hire_date,
                hourly_rate=position.base_hourly_rate + Decimal(str(random.uniform(0, 5))),
                status=random.choice(["Active", "Active", "Active", "On Leave"])
            )
            employees.append(employee)
        
        self.session.add_all(employees)
        self.session.flush()
    
    def seed_customers(self):
        print("→ Adding customers...")
        
        first_names = ["James", "Mary", "Robert", "Patricia", "Michael", "Linda", 
                      "William", "Barbara", "Richard", "Elizabeth", "Joseph", "Jennifer",
                      "Thomas", "Maria", "Christopher", "Susan", "Daniel", "Margaret"]
        last_names = ["Anderson", "Wilson", "Moore", "Taylor", "Thomas", "Jackson",
                     "White", "Harris", "Martin", "Thompson", "Garcia", "Martinez"]
        
        customers = []
        for i in range(50):
            first = random.choice(first_names)
            last = random.choice(last_names)
            
            customer = Customer(
                email=f"{first.lower()}.{last.lower()}{i}@email.com",
                first_name=first,
                last_name=last,
                phone=f"+48{random.randint(500000000, 999999999)}",
                birth_date=datetime.now() - timedelta(days=random.randint(6570, 25550)),
                registration_date=datetime.now() - timedelta(days=random.randint(1, 365)),
                total_spent=Decimal(str(random.uniform(0, 2000)))
            )
            customers.append(customer)
        
        self.session.add_all(customers)
        self.session.flush()
    
    def seed_membership_types(self):
        print("→ Adding membership types...")
        
        membership_types = [
            MembershipType(
                type_name="Basic",
                monthly_fee=Decimal("9.99"),
                discount_percentage=Decimal("5.00"),
                points_multiplier=1
            ),
            MembershipType(
                type_name="Premium",
                monthly_fee=Decimal("19.99"),
                discount_percentage=Decimal("10.00"),
                points_multiplier=2
            ),
            MembershipType(
                type_name="VIP",
                monthly_fee=Decimal("29.99"),
                discount_percentage=Decimal("20.00"),
                points_multiplier=3
            ),
        ]
        
        self.session.add_all(membership_types)
        self.session.flush()
    
    def seed_memberships(self):
        print("→ Adding memberships...")
        
        customers = self.session.query(Customer).all()
        membership_types = self.session.query(MembershipType).all()
        
        members = random.sample(customers, k=int(len(customers) * 0.6))
        
        memberships = []
        for customer in members:
            start_date = datetime.now() - timedelta(days=random.randint(1, 365))
            end_date = start_date + timedelta(days=30 * random.randint(1, 12))
            
            membership = Membership(
                customer_id=customer.id,
                membership_type_id=random.choice(membership_types).id,
                start_date=start_date,
                end_date=end_date,
                status="Active" if end_date > datetime.now() else "Expired",
                loyalty_points=random.randint(0, 1000)
            )
            memberships.append(membership)
        
        self.session.add_all(memberships)
        self.session.flush()
    
    def seed_people(self):
        print("→ Adding people (directors & actors)...")
        
        people_data = [
            ("Christopher", "Nolan", "British"),
            ("Steven", "Spielberg", "American"),
            ("Martin", "Scorsese", "American"),
            ("Quentin", "Tarantino", "American"),
            ("Denis", "Villeneuve", "Canadian"),
            ("Greta", "Gerwig", "American"),
            ("Leonardo", "DiCaprio", "American"),
            ("Meryl", "Streep", "American"),
            ("Tom", "Hanks", "American"),
            ("Scarlett", "Johansson", "American"),
            ("Morgan", "Freeman", "American"),
            ("Cate", "Blanchett", "Australian"),
            ("Robert", "De Niro", "American"),
            ("Viola", "Davis", "American"),
            ("Denzel", "Washington", "American"),
        ]
        
        people = []
        for first, last, nationality in people_data:
            person = Person(
                first_name=first,
                last_name=last,
                birth_date=datetime.now() - timedelta(days=random.randint(18250, 27375)),
                nationality=nationality
            )
            people.append(person)
        
        self.session.add_all(people)
        self.session.flush()
    
    def seed_genres(self):
        print("→ Adding genres...")
        
        genre_names = [
            "Action", "Adventure", "Comedy", "Drama", "Horror",
            "Science Fiction", "Thriller", "Romance", "Documentary",
            "Animation", "Fantasy", "Mystery", "Crime", "War"
        ]
        
        genres = [Genre(genre_name=name) for name in genre_names]
        self.session.add_all(genres)
        self.session.flush()
    
    def seed_movies(self):
        print("→ Adding movies...")
        
        people = self.session.query(Person).all()
        directors = people[:6]
        
        movies_data = [
            ("Inception", "A thief who steals corporate secrets through dream-sharing technology", 148, "English", "USA"),
            ("The Dark Knight", "When the menace known as the Joker wreaks havoc on Gotham", 152, "English", "USA"),
            ("Interstellar", "A team of explorers travel through a wormhole in space", 169, "English", "USA"),
            ("Pulp Fiction", "The lives of two mob hitmen, a boxer, and a pair of diner bandits intertwine", 154, "English", "USA"),
            ("Dune", "A noble family becomes embroiled in a war for control of the galaxy's most valuable asset", 155, "English", "USA"),
            ("Barbie", "Barbie and Ken are having the time of their lives in the colorful world of Barbie Land", 114, "English", "USA"),
            ("The Shawshank Redemption", "Two imprisoned men bond over a number of years", 142, "English", "USA"),
            ("Oppenheimer", "The story of American scientist J. Robert Oppenheimer", 180, "English", "USA"),
        ]
        
        movies = []
        for i, (title, desc, duration, lang, country) in enumerate(movies_data):
            movie = Movie(
                title=title,
                description=desc,
                duration_minutes=duration,
                release_date=datetime.now() - timedelta(days=random.randint(30, 3650)),
                ratings=Decimal(str(random.uniform(60, 98))),
                director_id=directors[i % len(directors)].id,
                production_cost=Decimal(str(random.uniform(50000000, 300000000))),
                language=lang,
                country=country
            )
            movies.append(movie)
        
        self.session.add_all(movies)
        self.session.flush()
    
    def seed_movie_genres(self):
        print("→ Adding movie genres...")
        movies = self.session.query(Movie).all()
        genres = self.session.query(Genre).all()
        movie_genres = []
        for movie in movies:
            num_genres = random.randint(1, 3)
            selected_genres = random.sample(genres, num_genres)
            for genre in selected_genres:
                mg = MovieGenre(movie_id=movie.id, genre_id=genre.id)
                movie_genres.append(mg)
        self.session.add_all(movie_genres)
        self.session.flush()
    
    def seed_movie_cast(self):
        print("→ Adding movie cast...")
        movies = self.session.query(Movie).all()
        people = self.session.query(Person).all()
        actors = people[6:]
        movie_casts = []
        for movie in movies:
            num_cast = random.randint(3, 5)
            selected_actors = random.sample(actors, min(num_cast, len(actors)))
            roles = ["Lead", "Supporting", "Supporting", "Supporting", "Cameo"]
            for i, actor in enumerate(selected_actors):
                mc = MovieCast(
                    movie_id=movie.id,
                    person_id=actor.id,
                    role_name=f"Character {i+1}",
                    role_type=roles[i] if i < len(roles) else "Supporting"
                )
                movie_casts.append(mc)
        self.session.add_all(movie_casts)
        self.session.flush()
    
    def seed_screening_rooms(self):
        print("→ Adding screening rooms...")
        rooms = [
            ScreeningRoom(room_name="Room 1", capacity=150, screen_type="Standard", has_3d=False, has_dolby=True),
            ScreeningRoom(room_name="Room 2", capacity=200, screen_type="IMAX", has_3d=True, has_dolby=True),
            ScreeningRoom(room_name="Room 3", capacity=100, screen_type="Standard", has_3d=False, has_dolby=False),
            ScreeningRoom(room_name="VIP Room", capacity=50, screen_type="Premium", has_3d=True, has_dolby=True),
        ]
        self.session.add_all(rooms)
        self.session.flush()
    
    def seed_seats(self):
        print("→ Adding seats...")
        rooms = self.session.query(ScreeningRoom).all()
        seats = []
        for room in rooms:
            rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']
            seats_per_row = room.capacity // len(rows)
            for row in rows:
                for seat_num in range(1, seats_per_row + 1):
                    is_premium = row in ['D', 'E', 'F']
                    seat = Seat(
                        room_id=room.id,
                        row_letter=row,
                        seat_letter=str(seat_num),
                        seat_type="Premium" if is_premium else "Standard",
                        is_premium=is_premium
                    )
                    seats.append(seat)
        self.session.add_all(seats)
        self.session.flush()
    
    def seed_screenings(self):
        print("→ Adding screenings...")
        movies = self.session.query(Movie).all()
        rooms = self.session.query(ScreeningRoom).all()
        screenings = []
        for day_offset in range(7):
            date = datetime.now() + timedelta(days=day_offset)
            for room in rooms:
                for screening_num in range(random.randint(3, 4)):
                    hour = 10 + (screening_num * 3)
                    screening_time = date.replace(hour=hour, minute=random.choice([0, 15, 30, 45]))
                    screening = Screening(
                        movie_id=random.choice(movies).id,
                        room_id=room.id,
                        screening_time=screening_time,
                        base_price=Decimal(str(random.uniform(8, 15))),
                        screening_type=random.choice(["2D", "3D", "IMAX"]),
                        available_seats=room.capacity
                    )
                    screenings.append(screening)
        self.session.add_all(screenings)
        self.session.flush()
    
    def seed_tickets(self):
        print("→ Adding tickets...")
        screenings = self.session.query(Screening).all()
        customers = self.session.query(Customer).all()
        employees = self.session.query(Employee).all()
        tickets = []
        past_screenings = [s for s in screenings if s.screening_time < datetime.now()]
        
        for screening in past_screenings[:50]:
            room_seats = self.session.query(Seat).filter(Seat.room_id == screening.room_id).all()
            if not room_seats: continue
            
            num_tickets = random.randint(int(len(room_seats) * 0.3), int(len(room_seats) * 0.7))
            sold_seats = random.sample(room_seats, min(num_tickets, len(room_seats)))
            
            for seat in sold_seats:
                ticket = Ticket(
                    screening_id=screening.id,
                    customer_id=random.choice(customers).id,
                    seat_id=seat.id,
                    employee_id=random.choice(employees).id,
                    purchase_time=screening.screening_time - timedelta(hours=random.randint(1, 72)),
                    price_paid=screening.base_price * (Decimal("1.2") if seat.is_premium else Decimal("1.0")),
                    payment_method=random.choice(["Credit Card", "Debit Card", "Cash", "Mobile Payment"]),
                    discount_applied=Decimal(str(random.choice([0, 5, 10, 15, 20]))),
                    ticket_status=random.choice(["Used", "Used", "Used", "Cancelled"])
                )
                tickets.append(ticket)
        self.session.add_all(tickets)
        self.session.flush()
    
    def seed_concession_items(self):
        print("→ Adding concession items...")
        items = [
            ("Small Popcorn", "Snacks", Decimal("5.99"), Decimal("1.50"), 500),
            ("Medium Popcorn", "Snacks", Decimal("7.99"), Decimal("2.00"), 400),
            ("Large Popcorn", "Snacks", Decimal("9.99"), Decimal("2.50"), 300),
            ("Small Soda", "Beverages", Decimal("4.99"), Decimal("1.00"), 600),
            ("Medium Soda", "Beverages", Decimal("5.99"), Decimal("1.20"), 500),
            ("Large Soda", "Beverages", Decimal("6.99"), Decimal("1.50"), 400),
            ("Candy Bar", "Candy", Decimal("3.99"), Decimal("1.50"), 200),
            ("Nachos", "Snacks", Decimal("6.99"), Decimal("2.00"), 150),
            ("Hot Dog", "Food", Decimal("5.99"), Decimal("2.50"), 100),
            ("Bottled Water", "Beverages", Decimal("3.99"), Decimal("0.50"), 300),
            ("Ice Cream", "Desserts", Decimal("4.99"), Decimal("2.00"), 80),
            ("Pretzel", "Snacks", Decimal("4.99"), Decimal("1.50"), 120),
        ]
        concession_items = []
        for name, category, price, cost, stock in items:
            item = ConcessionItem(
                item_name=name,
                category=category,
                price=price,
                cost=cost,
                stock_quantity=stock
            )
            concession_items.append(item)
        self.session.add_all(concession_items)
        self.session.flush()
    
    def seed_concession_sales(self):
        print("→ Adding concession sales...")
        tickets = self.session.query(Ticket).filter(Ticket.ticket_status == "Used").all()
        items = self.session.query(ConcessionItem).all()
        employees = self.session.query(Employee).all()
        sales = []
        if not tickets: return
        
        buyers = random.sample(tickets, int(len(tickets) * 0.6))
        for ticket in buyers:
            num_items = random.randint(1, 3)
            for _ in range(num_items):
                item = random.choice(items)
                quantity = random.randint(1, 2)
                sale = ConcessionSale(
                    ticket_id=ticket.id,
                    item_id=item.id,
                    employee_id=random.choice(employees).id,
                    quantity=quantity,
                    unit_price=item.price,
                    total_price=item.price * quantity,
                    sale_time=ticket.purchase_time + timedelta(minutes=random.randint(1, 30))
                )
                sales.append(sale)
        self.session.add_all(sales)
        self.session.flush()

def main():
    print("=" * 60)
    print("Cinema Database Seeder")
    print("=" * 60)
    
    session = SessionLocal()
    
    try:
        seeder = CinemaSeeder(session)
        seeder.seed_all()
    finally:
        session.close()

if __name__ == "__main__":
    main()