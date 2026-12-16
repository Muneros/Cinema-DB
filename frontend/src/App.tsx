import React, { useState, useEffect } from 'react';
import { 
  LayoutDashboard, Film, Calendar, Users, ShoppingCart, 
  TrendingUp, DollarSign, Ticket, ArrowUpRight, ArrowDownRight,
  Plus, Edit2, Trash2, Search, Filter, X, Check, Monitor
} from 'lucide-react';

// ============================================================================
// TYPES & INTERFACES
// ============================================================================

type View = 'dashboard' | 'movies' | 'screenings' | 'customers' | 'seats' | 'theaters';

// Interfejs dla danych przychodzących z API (Backend Python)
interface MovieData {
  id: number;
  title: string;
  duration_minutes: number;
  release_date: string;
  ratings: number;
  revenue: number;
  genre: string | null;
}

// Interfejs dla danych Mockowych (Dashboard)
interface MockMovie {
  id: number;
  title: string;
  duration: number;
  rating: string;
  genre: string;
  releaseDate: string;
  revenue: number;
}

// ============================================================================
// MOCK DATA 
// ============================================================================

const mockMovies: MockMovie[] = [
  { id: 1, title: "Dune: Part Two", duration: 166, rating: "PG-13", genre: "Sci-Fi", releaseDate: "2024-03-01", revenue: 125000 },
  { id: 2, title: "The Batman", duration: 176, rating: "PG-13", genre: "Action", releaseDate: "2024-03-15", revenue: 98000 },
  { id: 3, title: "Everything Everywhere", duration: 139, rating: "R", genre: "Comedy", releaseDate: "2024-02-20", revenue: 87500 },
  { id: 4, title: "Oppenheimer", duration: 180, rating: "R", genre: "Drama", releaseDate: "2024-01-10", revenue: 156000 },
];

const mockScreenings = [
  { id: 1, movieId: 1, movieTitle: "Dune: Part Two", time: "14:00", room: "Theater 1", type: "Standard", availableSeats: 45, totalSeats: 120 },
  { id: 2, movieId: 1, movieTitle: "Dune: Part Two", time: "19:30", room: "Theater 2", type: "IMAX", availableSeats: 12, totalSeats: 80 },
  { id: 3, movieId: 2, movieTitle: "The Batman", time: "17:00", room: "Theater 3", type: "3D", availableSeats: 67, totalSeats: 100 },
  { id: 4, movieId: 3, movieTitle: "Everything Everywhere", time: "20:15", room: "Theater 1", type: "Standard", availableSeats: 89, totalSeats: 120 },
];

const mockCustomers = [
  { id: 1, name: "Alice Johnson", email: "alice@example.com", membershipType: "Gold", totalSpent: 450, visits: 12 },
  { id: 2, name: "Bob Smith", email: "bob@example.com", membershipType: "Silver", totalSpent: 280, visits: 8 },
  { id: 3, name: "Carol White", email: "carol@example.com", membershipType: "Platinum", totalSpent: 890, visits: 24 },
  { id: 4, name: "David Brown", email: "david@example.com", membershipType: null, totalSpent: 120, visits: 3 },
];

const mockTransactions = [
  { id: 1, customer: "Alice Johnson", movie: "Dune: Part Two", amount: 45, date: "2024-01-12", type: "Ticket" },
  { id: 2, customer: "Bob Smith", movie: "The Batman", amount: 38, date: "2024-01-12", type: "Ticket + Concession" },
  { id: 3, customer: "Carol White", movie: "Oppenheimer", amount: 52, date: "2024-01-11", type: "Ticket" },
];

const mockTheaters = [
  { id: 1, name: "Theater 1", capacity: 120, type: "Standard", status: "Active" },
  { id: 2, name: "Theater 2", capacity: 80, type: "IMAX", status: "Active" },
  { id: 3, name: "Theater 3", capacity: 100, type: "3D", status: "Maintenance" },
];

// ============================================================================
// UTILITY COMPONENTS
// ============================================================================

const Card: React.FC<{ children: React.ReactNode; className?: string }> = ({ children, className = '' }) => (
  <div className={`bg-white rounded-lg shadow-sm border border-gray-200 ${className}`}>
    {children}
  </div>
);

const StatCard: React.FC<{ 
  title: string; 
  value: string; 
  change: number; 
  icon: React.ReactNode;
  color: string;
}> = ({ title, value, change, icon, color }) => (
  <Card className="p-6">
    <div className="flex items-center justify-between">
      <div>
        <p className="text-sm text-gray-600 font-medium">{title}</p>
        <p className="text-3xl font-bold text-gray-900 mt-2">{value}</p>
        <div className="flex items-center mt-2">
          {change >= 0 ? (
            <ArrowUpRight className="w-4 h-4 text-green-600" />
          ) : (
            <ArrowDownRight className="w-4 h-4 text-red-600" />
          )}
          <span className={`text-sm font-medium ml-1 ${change >= 0 ? 'text-green-600' : 'text-red-600'}`}>
            {Math.abs(change)}%
          </span>
          <span className="text-sm text-gray-500 ml-2">vs last month</span>
        </div>
      </div>
      <div className={`w-12 h-12 rounded-lg ${color} flex items-center justify-center`}>
        {icon}
      </div>
    </div>
  </Card>
);

const Button: React.FC<{ 
  children: React.ReactNode; 
  onClick?: () => void;
  variant?: 'primary' | 'secondary' | 'danger';
  icon?: React.ReactNode;
  className?: string;
  disabled?: boolean;
}> = ({ children, onClick, variant = 'primary', icon, className = '', disabled = false }) => {
  const variants = {
    primary: 'bg-blue-600 hover:bg-blue-700 text-white',
    secondary: 'bg-gray-100 hover:bg-gray-200 text-gray-700',
    danger: 'bg-red-600 hover:bg-red-700 text-white'
  };
  
  return (
    <button 
      onClick={onClick}
      disabled={disabled}
      className={`px-4 py-2 rounded-lg font-medium transition-colors flex items-center gap-2 ${variants[variant]} ${disabled ? 'opacity-50 cursor-not-allowed' : ''} ${className}`}
    >
      {icon}
      {children}
    </button>
  );
};

// ============================================================================
// NAVIGATION SIDEBAR
// ============================================================================

const Sidebar: React.FC<{ currentView: View; onViewChange: (view: View) => void }> = ({ currentView, onViewChange }) => {
  const menuItems = [
    { id: 'dashboard' as View, label: 'Dashboard', icon: <LayoutDashboard className="w-5 h-5" /> },
    { id: 'movies' as View, label: 'Movies', icon: <Film className="w-5 h-5" /> },
    { id: 'screenings' as View, label: 'Screenings', icon: <Calendar className="w-5 h-5" /> },
    { id: 'theaters' as View, label: 'Theaters & Rooms', icon: <Monitor className="w-5 h-5" /> },
    { id: 'customers' as View, label: 'Customers', icon: <Users className="w-5 h-5" /> },
    { id: 'seats' as View, label: 'Seat Selection', icon: <Ticket className="w-5 h-5" /> },
  ];

  return (
    <div className="w-64 bg-gray-900 text-white h-screen fixed left-0 top-0 flex flex-col z-10">
      <div className="p-6 border-b border-gray-800">
        <h1 className="text-2xl font-bold">Cinema Admin</h1>
        <p className="text-gray-400 text-sm mt-1">Management System</p>
      </div>
      <nav className="flex-1 p-4">
        {menuItems.map(item => (
          <button
            key={item.id}
            onClick={() => onViewChange(item.id)}
            className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg mb-2 transition-colors ${
              currentView === item.id 
                ? 'bg-blue-600 text-white' 
                : 'text-gray-300 hover:bg-gray-800'
            }`}
          >
            {item.icon}
            <span className="font-medium">{item.label}</span>
          </button>
        ))}
      </nav>
    </div>
  );
};

// ============================================================================
// DASHBOARD VIEW
// ============================================================================

const DashboardView: React.FC = () => {
  const stats = [
    { title: 'Total Revenue', value: '$156,430', change: 12.5, icon: <DollarSign className="w-6 h-6 text-white" />, color: 'bg-green-500' },
    { title: 'Tickets Sold', value: '3,842', change: 8.2, icon: <Ticket className="w-6 h-6 text-white" />, color: 'bg-blue-500' },
    { title: 'Active Members', value: '1,234', change: 5.1, icon: <Users className="w-6 h-6 text-white" />, color: 'bg-purple-500' },
    { title: 'Occupancy Rate', value: '67.3%', change: -2.3, icon: <TrendingUp className="w-6 h-6 text-white" />, color: 'bg-orange-500' },
  ];

  return (
    <div>
      <h2 className="text-3xl font-bold text-gray-900 mb-6">Dashboard Overview</h2>
      
      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        {stats.map((stat, idx) => (
          <StatCard key={idx} {...stat} />
        ))}
      </div>

      {/* Top Movies - Uses Mock Data for Stability */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
        <Card className="p-6">
          <h3 className="text-xl font-bold text-gray-900 mb-4">Top Performing Movies</h3>
          <div className="space-y-4">
            {mockMovies.slice(0, 4).map((movie, idx) => (
              <div key={movie.id} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div className="flex items-center gap-3">
                  <div className="w-8 h-8 rounded-full bg-blue-100 text-blue-600 flex items-center justify-center font-bold">
                    {idx + 1}
                  </div>
                  <div>
                    <p className="font-semibold text-gray-900">{movie.title}</p>
                    <p className="text-sm text-gray-500">{movie.genre}</p>
                  </div>
                </div>
                <p className="font-bold text-green-600">${(movie.revenue / 1000).toFixed(1)}K</p>
              </div>
            ))}
          </div>
        </Card>

        {/* Upcoming Screenings */}
        <Card className="p-6">
          <h3 className="text-xl font-bold text-gray-900 mb-4">Today's Screenings</h3>
          <div className="space-y-4">
            {mockScreenings.map(screening => (
              <div key={screening.id} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div>
                  <p className="font-semibold text-gray-900">{screening.movieTitle}</p>
                  <p className="text-sm text-gray-500">{screening.time} • {screening.room}</p>
                </div>
                <div className="text-right">
                  <p className="text-sm font-medium text-gray-900">{screening.availableSeats}/{screening.totalSeats}</p>
                  <p className="text-xs text-gray-500">seats available</p>
                </div>
              </div>
            ))}
          </div>
        </Card>
      </div>
    </div>
  );
};

// ============================================================================
// MOVIES MANAGEMENT VIEW (FETCHING FROM API)
// ============================================================================

const MoviesView: React.FC = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [showAddModal, setShowAddModal] = useState(false);
  const [movies, setMovies] = useState<MovieData[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const loadMovies = async () => {
      try {
        setIsLoading(true);
        const response = await fetch("http://localhost:8000/movies/");
        
        if (!response.ok) {
          throw new Error('Failed to fetch movies');
        }

        const data = await response.json();
        setMovies(data);
        setError(null);
      } catch (err) {
        console.error("Error fetching movies:", err);
        setError("Could not load movies from backend. Make sure API is running.");
      } finally {
        setIsLoading(false);
      }
    };

    loadMovies();
  }, []);

  const filteredMovies = movies.filter(movie => 
    movie.title.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-3xl font-bold text-gray-900">Movies Management</h2>
        <Button onClick={() => setShowAddModal(true)} icon={<Plus className="w-5 h-5" />}>
          Add New Movie
        </Button>
      </div>

      {/* Search Bar */}
      <Card className="p-4 mb-6">
        <div className="flex items-center gap-4">
          <div className="flex-1 relative">
            <Search className="w-5 h-5 text-gray-400 absolute left-3 top-1/2 transform -translate-y-1/2" />
            <input
              type="text"
              placeholder="Search movies..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
          <Button variant="secondary" icon={<Filter className="w-5 h-5" />}>
            Filter
          </Button>
        </div>
      </Card>

      {/* States: Loading / Error / Content */}
      {isLoading ? (
        <div className="flex justify-center p-12">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
        </div>
      ) : error ? (
        <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded relative">
          <strong className="font-bold">Error: </strong>
          <span className="block sm:inline">{error}</span>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filteredMovies.map(movie => (
            <Card key={movie.id} className="overflow-hidden hover:shadow-lg transition-shadow">
              <div className="h-48 bg-gradient-to-br from-blue-500 to-purple-600 flex items-center justify-center">
                <Film className="w-16 h-16 text-white opacity-50" />
              </div>
              <div className="p-6">
                <div className="flex items-start justify-between mb-3">
                  <div>
                    <h3 className="text-xl font-bold text-gray-900 mb-1">{movie.title}</h3>
                    <p className="text-sm text-gray-500">
                      {movie.genre || "No Genre"} &#11088; {movie.ratings}
                    </p>
                  </div>
                </div>
                <div className="space-y-2 mb-4">
                  <div className="flex justify-between text-sm">
                    <span className="text-gray-600">Duration:</span>
                    <span className="font-medium text-gray-900">{movie.duration_minutes} min</span>
                  </div>
                  <div className="flex justify-between text-sm">
                    <span className="text-gray-600">Revenue:</span>
                    <span className="font-medium text-green-600">${(movie.revenue / 1000).toFixed(1)}K</span>
                  </div>
                  <div className="flex justify-between text-sm">
                    <span className="text-gray-600">Release:</span>
                    <span className="font-medium text-gray-900">
                      {new Date(movie.release_date).toLocaleDateString()}
                    </span>
                  </div>
                </div>
                <div className="flex gap-2">
                  <Button variant="secondary" icon={<Edit2 className="w-4 h-4" />} className="flex-1 justify-center">
                    Edit
                  </Button>
                  <Button variant="danger" icon={<Trash2 className="w-4 h-4" />} className="flex-1 justify-center">
                    Delete
                  </Button>
                </div>
              </div>
            </Card>
          ))}
        </div>
      )}

      {/* Add Movie Modal (simplified) */}
      {showAddModal && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <Card className="w-full max-w-2xl p-6 m-4">
            <div className="flex items-center justify-between mb-6">
              <h3 className="text-2xl font-bold text-gray-900">Add New Movie</h3>
              <button onClick={() => setShowAddModal(false)} className="text-gray-400 hover:text-gray-600">
                <X className="w-6 h-6" />
              </button>
            </div>
            <div className="space-y-4">
              <input type="text" placeholder="Movie Title" className="w-full px-4 py-2 border border-gray-300 rounded-lg" />
              <input type="number" placeholder="Duration (minutes)" className="w-full px-4 py-2 border border-gray-300 rounded-lg" />
              <div className="flex gap-4 pt-4">
                <Button className="flex-1 justify-center">Save Movie</Button>
                <Button variant="secondary" onClick={() => setShowAddModal(false)} className="flex-1 justify-center">
                  Cancel
                </Button>
              </div>
            </div>
          </Card>
        </div>
      )}
    </div>
  );
};

// ============================================================================
// THEATERS VIEW (NOWY MODUŁ)
// ============================================================================

const TheatersView: React.FC = () => {
  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-3xl font-bold text-gray-900">Theaters Management</h2>
        <Button icon={<Plus className="w-5 h-5" />}>Add Theater</Button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {mockTheaters.map(theater => (
          <Card key={theater.id} className="p-6 border-l-4 border-l-blue-500">
            <div className="flex justify-between items-start mb-4">
              <div>
                <h3 className="text-xl font-bold text-gray-900">{theater.name}</h3>
                <span className={`text-xs px-2 py-1 rounded-full font-medium ${
                  theater.status === 'Active' ? 'bg-green-100 text-green-700' : 'bg-yellow-100 text-yellow-700'
                }`}>
                  {theater.status}
                </span>
              </div>
              <div className="p-2 bg-gray-100 rounded-lg">
                <Monitor className="w-6 h-6 text-gray-600" />
              </div>
            </div>
            
            <div className="space-y-3">
              <div className="flex justify-between text-sm">
                <span className="text-gray-600">Capacity:</span>
                <span className="font-bold text-gray-900">{theater.capacity} seats</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-gray-600">Screen Type:</span>
                <span className="font-medium text-blue-600">{theater.type}</span>
              </div>
            </div>

            <div className="mt-6 pt-4 border-t border-gray-100 flex gap-2">
              <Button variant="secondary" className="flex-1 justify-center text-sm">Edit Layout</Button>
              <button className="p-2 text-red-600 hover:bg-red-50 rounded-lg transition-colors">
                <Trash2 className="w-5 h-5" />
              </button>
            </div>
          </Card>
        ))}
      </div>
    </div>
  );
};

// ============================================================================
// SCREENINGS & OTHER VIEWS
// ============================================================================

const ScreeningsView: React.FC = () => {
  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-3xl font-bold text-gray-900">Screening Schedule</h2>
        <Button icon={<Plus className="w-5 h-5" />}>Add Screening</Button>
      </div>

      <Card className="p-6">
        <div className="mb-6 flex items-center gap-4">
          <div className="flex-1">
            <p className="text-sm text-gray-600 mb-1">Today's Date</p>
            <p className="text-lg font-bold text-gray-900">Monday, January 12, 2026</p>
          </div>
          <Button variant="secondary">View Calendar</Button>
        </div>

        <div className="space-y-6">
          {['Theater 1', 'Theater 2', 'Theater 3'].map(room => (
            <div key={room} className="border-l-4 border-blue-500 pl-4">
              <h3 className="font-bold text-gray-900 mb-3">{room}</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                {mockScreenings.filter(s => s.room === room).map(screening => (
                  <div key={screening.id} className="bg-gray-50 rounded-lg p-4 hover:bg-gray-100 cursor-pointer">
                    <p className="font-bold text-gray-900 mb-1">{screening.movieTitle}</p>
                    <p className="text-sm text-gray-600 mb-2">{screening.time}</p>
                    <div className="flex items-center justify-between">
                      <span className={`px-2 py-1 rounded text-xs font-medium ${
                        screening.type === 'IMAX' ? 'bg-purple-100 text-purple-700' :
                        screening.type === '3D' ? 'bg-blue-100 text-blue-700' :
                        'bg-gray-200 text-gray-700'
                      }`}>
                        {screening.type}
                      </span>
                      <span className="text-xs text-gray-500">
                        {screening.availableSeats}/{screening.totalSeats} seats
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>
      </Card>
    </div>
  );
};

const CustomersView: React.FC = () => {
  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-3xl font-bold text-gray-900">Customers</h2>
        <div className="flex gap-3">
          <Button variant="secondary" icon={<Filter className="w-5 h-5" />}>Filter</Button>
          <Button icon={<Plus className="w-5 h-5" />}>Add Customer</Button>
        </div>
      </div>

      <Card className="p-6">
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b border-gray-200">
                <th className="text-left py-3 px-4 text-sm font-semibold text-gray-600">Name</th>
                <th className="text-left py-3 px-4 text-sm font-semibold text-gray-600">Email</th>
                <th className="text-left py-3 px-4 text-sm font-semibold text-gray-600">Membership</th>
                <th className="text-left py-3 px-4 text-sm font-semibold text-gray-600">Total Spent</th>
                <th className="text-left py-3 px-4 text-sm font-semibold text-gray-600">Visits</th>
                <th className="text-left py-3 px-4 text-sm font-semibold text-gray-600">Actions</th>
              </tr>
            </thead>
            <tbody>
              {mockCustomers.map(customer => (
                <tr key={customer.id} className="border-b border-gray-100 hover:bg-gray-50">
                  <td className="py-4 px-4">
                    <p className="font-semibold text-gray-900">{customer.name}</p>
                  </td>
                  <td className="py-4 px-4 text-gray-600">{customer.email}</td>
                  <td className="py-4 px-4">
                    {customer.membershipType ? (
                      <span className={`px-3 py-1 rounded-full text-xs font-medium ${
                        customer.membershipType === 'Platinum' ? 'bg-purple-100 text-purple-700' :
                        customer.membershipType === 'Gold' ? 'bg-yellow-100 text-yellow-700' :
                        'bg-gray-100 text-gray-700'
                      }`}>
                        {customer.membershipType}
                      </span>
                    ) : (
                      <span className="text-gray-400 text-sm">None</span>
                    )}
                  </td>
                  <td className="py-4 px-4 font-semibold text-gray-900">${customer.totalSpent}</td>
                  <td className="py-4 px-4 text-gray-600">{customer.visits}</td>
                  <td className="py-4 px-4">
                    <div className="flex gap-2">
                      <button className="text-blue-600 hover:text-blue-700">
                        <Edit2 className="w-4 h-4" />
                      </button>
                      <button className="text-red-600 hover:text-red-700">
                        <Trash2 className="w-4 h-4" />
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Card>
    </div>
  );
};

const SeatSelectionView: React.FC = () => {
  const [selectedSeats, setSelectedSeats] = useState<string[]>([]);
  const rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J'];
  const seatsPerRow = 12;
  const occupiedSeats = ['A5', 'A6', 'B7', 'C3', 'C4', 'D8', 'E5', 'E6', 'F9'];
  
  const toggleSeat = (seatId: string) => {
    if (occupiedSeats.includes(seatId)) return;
    if (selectedSeats.includes(seatId)) {
      setSelectedSeats(selectedSeats.filter(s => s !== seatId));
    } else {
      setSelectedSeats([...selectedSeats, seatId]);
    }
  };

  return (
    <div>
      <h2 className="text-3xl font-bold text-gray-900 mb-6">Seat Selection</h2>
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <Card className="lg:col-span-2 p-6">
          <div className="mb-6">
            <h3 className="font-bold text-gray-900 mb-2">Dune: Part Two - IMAX</h3>
            <p className="text-sm text-gray-600">Theater 2 • 19:30 • January 12, 2026</p>
          </div>
          <div className="mb-8">
            <div className="h-2 bg-gradient-to-r from-transparent via-gray-400 to-transparent rounded mb-2"></div>
            <p className="text-center text-sm text-gray-500">SCREEN</p>
          </div>
          <div className="space-y-3">
            {rows.map(row => (
              <div key={row} className="flex items-center justify-center gap-2">
                <span className="w-8 text-center font-bold text-gray-600">{row}</span>
                <div className="flex gap-2">
                  {Array.from({ length: seatsPerRow }, (_, i) => {
                    const seatId = `${row}${i + 1}`;
                    const isOccupied = occupiedSeats.includes(seatId);
                    const isSelected = selectedSeats.includes(seatId);
                    return (
                      <button
                        key={seatId}
                        onClick={() => toggleSeat(seatId)}
                        disabled={isOccupied}
                        className={`w-8 h-8 rounded-t-lg transition-colors ${
                          isOccupied ? 'bg-gray-300 cursor-not-allowed' :
                          isSelected ? 'bg-green-500 hover:bg-green-600' :
                          'bg-blue-500 hover:bg-blue-600'
                        }`}
                        title={seatId}
                      />
                    );
                  })}
                </div>
              </div>
            ))}
          </div>
          <div className="flex items-center justify-center gap-6 mt-8 pt-6 border-t border-gray-200">
            <div className="flex items-center gap-2">
              <div className="w-6 h-6 bg-blue-500 rounded-t-lg"></div>
              <span className="text-sm text-gray-600">Available</span>
            </div>
            <div className="flex items-center gap-2">
              <div className="w-6 h-6 bg-green-500 rounded-t-lg"></div>
              <span className="text-sm text-gray-600">Selected</span>
            </div>
            <div className="flex items-center gap-2">
              <div className="w-6 h-6 bg-gray-300 rounded-t-lg"></div>
              <span className="text-sm text-gray-600">Occupied</span>
            </div>
          </div>
        </Card>

        <Card className="p-6 h-fit">
          <h3 className="font-bold text-gray-900 mb-4">Booking Summary</h3>
          <div className="space-y-4">
            <div className="bg-gray-50 rounded-lg p-4">
              <p className="text-sm text-gray-600 mb-2">Selected Seats</p>
              {selectedSeats.length > 0 ? (
                <div className="flex flex-wrap gap-2">
                  {selectedSeats.map(seat => (
                    <span key={seat} className="px-3 py-1 bg-green-100 text-green-700 rounded-full text-sm font-medium">
                      {seat}
                    </span>
                  ))}
                </div>
              ) : (
                <p className="text-gray-400 text-sm">No seats selected</p>
              )}
            </div>
            <div className="border-t border-gray-200 pt-4 space-y-2">
              <div className="flex justify-between text-sm">
                <span className="text-gray-600">Seats ({selectedSeats.length})</span>
                <span className="font-medium">${selectedSeats.length * 15}</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-gray-600">Booking Fee</span>
                <span className="font-medium">$2.50</span>
              </div>
              <div className="flex justify-between text-lg font-bold pt-2 border-t border-gray-200">
                <span>Total</span>
                <span>${selectedSeats.length * 15 + 2.50}</span>
              </div>
            </div>
            <Button 
              className="w-full justify-center" 
              disabled={selectedSeats.length === 0}
              icon={<ShoppingCart className="w-5 h-5" />}
            >
              Proceed to Checkout
            </Button>
            <Button 
              variant="secondary" 
              className="w-full justify-center"
              onClick={() => setSelectedSeats([])}
            >
              Clear Selection
            </Button>
          </div>
        </Card>
      </div>
    </div>
  );
};

// ============================================================================
// MAIN APP COMPONENT
// ============================================================================

const CinemaManagementApp: React.FC = () => {
  const [currentView, setCurrentView] = useState<View>('dashboard');

  const renderView = () => {
    switch (currentView) {
      case 'dashboard':
        return <DashboardView />;
      case 'movies':
        return <MoviesView />;
      case 'screenings':
        return <ScreeningsView />;
      case 'theaters':
        return <TheatersView />;
      case 'customers':
        return <CustomersView />;
      case 'seats':
        return <SeatSelectionView />;
      default:
        return <DashboardView />;
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <Sidebar currentView={currentView} onViewChange={setCurrentView} />
      <div className="ml-64 p-8">
        {renderView()}
      </div>
    </div>
  );
};

export default CinemaManagementApp;