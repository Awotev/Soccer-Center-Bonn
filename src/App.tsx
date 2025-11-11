import React, { useState } from 'react';
import { getWeek, format, addDays, subDays } from 'date-fns';
import { de } from 'date-fns/locale';
import './App.css';

// Types
interface TimeSlot {
  time: string;
  available: boolean;
  price?: number;
  bookedBy?: string;
}

interface Court {
  id: string;
  name: string;
  type: 'soccer' | 'beach';
  timeSlots: TimeSlot[];
}

interface BookingData {
  court: string;
  date: string;
  timeFrom: string;
  duration: number;
  birthdayPackage: boolean;
  userEmail: string;
}

// Mock Data
const generateTimeSlots = (courtType: 'soccer' | 'beach'): TimeSlot[] => {
  const times = [
    '10:00-10:30', '10:30-11:00', '11:00-11:30', '11:30-12:00',
    '12:00-12:30', '12:30-13:00', '13:00-13:30', '13:30-14:00',
    '14:00-14:30', '14:30-15:00', '15:00-15:30', '15:30-16:00',
    '16:00-16:30', '16:30-17:00', '17:00-17:30', '17:30-18:00',
    '18:00-18:30', '18:30-19:00', '19:00-19:30', '19:30-20:00',
    '20:00-20:30', '20:30-21:00', '21:00-21:30', '21:30-22:00',
    '22:00-22:30', '22:30-23:00'
  ];

  return times.map((time, index) => {
    const isBooked = Math.random() < 0.3;
    const price = courtType === 'soccer'
      ? (index < 8 ? 22 : index < 14 ? 30 : 34)
      : 10;

    return {
      time,
      available: !isBooked,
      price: isBooked ? undefined : price,
      bookedBy: isBooked ? 'Alexander Wolf' : undefined
    };
  });
};

const mockCourts: Court[] = [
  { id: 'soccer1', name: 'Soccer1', type: 'soccer', timeSlots: generateTimeSlots('soccer') },
  { id: 'soccer2', name: 'Soccer2', type: 'soccer', timeSlots: generateTimeSlots('soccer') },
  { id: 'soccer3', name: 'Soccer3', type: 'soccer', timeSlots: generateTimeSlots('soccer') },
  { id: 'beach1', name: 'Beach1', type: 'beach', timeSlots: generateTimeSlots('beach') },
  { id: 'beach2', name: 'Beach2', type: 'beach', timeSlots: generateTimeSlots('beach') },
  { id: 'beach3', name: 'Beach3', type: 'beach', timeSlots: generateTimeSlots('beach') }
];

// Components
const LoginPage: React.FC<{ onLogin: (email: string) => void }> = ({ onLogin }) => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [showPassword, setShowPassword] = useState(false);
  const [isLoading, setIsLoading] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!email || !password) return;

    setIsLoading(true);
    setTimeout(() => {
      onLogin(email);
      setIsLoading(false);
    }, 1000);
  };

  return (
    <div className="login-container">
      <div className="login-card">
        <img src="/logo.png" alt="Soccer Center Bonn" className="login-logo" />
        <h1 className="login-title">Soccer Center Bonn Online-Buchungssystem</h1>

        <form onSubmit={handleSubmit} className="login-form">
          <h2 style={{ color: '#4a5568', fontSize: '1.125rem', marginBottom: '1rem' }}>
            Anmelden
          </h2>

          <div className="input-group">
            <span className="input-icon">👤</span>
            <input
              type="email"
              placeholder="E-Mail-Adresse"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="form-input"
              required
            />
          </div>

          <div className="input-group">
            <span className="input-icon">🔒</span>
            <input
              type={showPassword ? 'text' : 'password'}
              placeholder="Passwort"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="form-input"
              required
            />
            <button
              type="button"
              onClick={() => setShowPassword(!showPassword)}
              className="password-toggle"
            >
              {showPassword ? '🙈' : '👁️'}
            </button>
          </div>

          <button type="submit" disabled={isLoading || !email || !password} className="login-button">
            {isLoading ? 'Anmelden...' : 'Anmelden'}
          </button>
        </form>

        <div className="login-links">
          <button type="button" className="link-button">Neu registrieren</button>
          <button type="button" className="link-button">Passwort vergessen</button>
          <button type="button" className="link-button">AGBs</button>
        </div>
      </div>
    </div>
  );
};

const Header: React.FC<{
  userEmail: string;
  currentView: string;
  onNavigate: (view: string) => void;
  onLogout: () => void;
}> = ({ userEmail, currentView, onNavigate, onLogout }) => {
  return (
    <header className="header">
      <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
        <img src="/logo.png" alt="Soccer Center Bonn" className="header-logo" />
      </div>

      <nav className="header-nav">
        <button
          className={`nav-link ${currentView === 'planer' ? 'active' : ''}`}
          onClick={() => onNavigate('planer')}
        >
          Planer
        </button>
        <button
          className={`nav-link ${currentView === 'nutzerkonto' ? 'active' : ''}`}
          onClick={() => onNavigate('nutzerkonto')}
        >
          Nutzerkonto
        </button>
        <button
          className={`nav-link ${currentView === 'buchungsübersicht' ? 'active' : ''}`}
          onClick={() => onNavigate('buchungsübersicht')}
        >
          Buchungsübersicht
        </button>
        <button className="nav-link" onClick={() => window.open('https://soccer-center-bonn.de', '_blank')}>
          ❓
        </button>
        <button className="nav-link" onClick={() => window.open('https://soccer-center-bonn.de/info', '_blank')}>
          ℹ️
        </button>
      </nav>

      <div className="user-info">
        <span>{userEmail}</span>
        <button onClick={onLogout} className="logout-button">🚪</button>
      </div>
    </header>
  );
};

const DateNavigator: React.FC<{
  selectedDate: Date;
  onDateChange: (date: Date) => void;
  currentWeek: number;
  courtFilter: 'all' | 'soccer' | 'beach';
  onCourtFilterChange: (filter: 'all' | 'soccer' | 'beach') => void;
}> = ({ selectedDate, onDateChange, currentWeek, courtFilter, onCourtFilterChange }) => {
  const [showDatePicker, setShowDatePicker] = useState(false);
  const today = new Date();
  today.setHours(0, 0, 0, 0);

  const handleDatePickerChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const newDate = new Date(e.target.value);
    onDateChange(newDate);
    setShowDatePicker(false);
  };

  const handlePrevDay = () => {
    const prevDay = subDays(selectedDate, 1);
    // Don't go before today
    if (prevDay >= today) {
      onDateChange(prevDay);
    }
  };

  const canGoBack = () => {
    const prevDay = subDays(selectedDate, 1);
    return prevDay >= today;
  };

  return (
    <div className="date-navigator">
      <div className="date-controls">
        <button
          onClick={handlePrevDay}
          className="nav-button"
          disabled={!canGoBack()}
          style={{ opacity: canGoBack() ? 1 : 0.5, cursor: canGoBack() ? 'pointer' : 'not-allowed' }}
        >
          ←
        </button>
        <div className="date-display" onClick={() => setShowDatePicker(!showDatePicker)} style={{ cursor: 'pointer', position: 'relative' }}>
          📅 {format(selectedDate, 'yyyy-MM-dd')}
          {showDatePicker && (
            <input
              type="date"
              value={format(selectedDate, 'yyyy-MM-dd')}
              onChange={handleDatePickerChange}
              min={format(today, 'yyyy-MM-dd')}
              style={{
                position: 'absolute',
                top: '100%',
                left: 0,
                zIndex: 1000,
                marginTop: '0.25rem',
                padding: '0.5rem',
                fontSize: '1rem',
                border: '2px solid #4299e1',
                borderRadius: '0.375rem'
              }}
              autoFocus
              onBlur={() => setShowDatePicker(false)}
            />
          )}
        </div>
        <button onClick={() => onDateChange(addDays(selectedDate, 1))} className="nav-button">
          →
        </button>
        <button onClick={() => onDateChange(new Date())} className="today-button">
          Heute
        </button>
      </div>

      <div className="platz-info">
        Platzbelegung: {format(selectedDate, 'EEEE d. MMMM yyyy', { locale: de })} (KW {currentWeek})
      </div>

      <div style={{ display: 'flex', gap: '0.5rem' }}>
        <button
          onClick={() => onCourtFilterChange('all')}
          className={courtFilter === 'all' ? 'filter-button active' : 'filter-button'}
        >
          Alle Plätze
        </button>
        <button
          onClick={() => onCourtFilterChange('soccer')}
          className={courtFilter === 'soccer' ? 'filter-button active' : 'filter-button'}
        >
          ⚽ Fußball
        </button>
        <button
          onClick={() => onCourtFilterChange('beach')}
          className={courtFilter === 'beach' ? 'filter-button active' : 'filter-button'}
        >
          🏖️ Beach
        </button>
      </div>
    </div>
  );
};

const TimeGrid: React.FC<{
  courts: Court[];
  selectedDate: Date;
  onSlotClick: (court: string, timeSlot: TimeSlot) => void;
}> = ({ courts, selectedDate, onSlotClick }) => {
  const now = new Date();
  const isToday = format(selectedDate, 'yyyy-MM-dd') === format(now, 'yyyy-MM-dd');

  // Filter time slots to show only future slots (or max 2h in past for today)
  const filterTimeSlot = (timeSlot: TimeSlot) => {
    if (!isToday) return true; // Show all slots for non-today dates

    const slotTime = timeSlot.time.split('-')[0]; // Get start time e.g. "10:00"
    const [hours, minutes] = slotTime.split(':').map(Number);
    const slotDate = new Date(selectedDate);
    slotDate.setHours(hours, minutes, 0, 0);

    // Show slots that are less than 2 hours in the past
    const twoHoursAgo = new Date(now.getTime() - 2 * 60 * 60 * 1000);
    return slotDate >= twoHoursAgo;
  };

  const timeSlots = courts[0]?.timeSlots.filter(filterTimeSlot) || [];
  const gridColumns = `100px repeat(${courts.length}, 1fr)`;

  return (
    <div className="time-grid">
      <div className="grid-header" style={{ gridTemplateColumns: gridColumns }}>
        <div className="header-cell"></div>
        {courts.map(court => (
          <div key={court.id} className="header-cell">
            {court.name}
          </div>
        ))}
      </div>

      <div className="grid-body" style={{ gridTemplateColumns: gridColumns }}>
        {timeSlots.map((timeSlot) => {
          const timeIndex = courts[0].timeSlots.findIndex(ts => ts.time === timeSlot.time);

          return (
            <React.Fragment key={timeSlot.time}>
              <div className="time-cell">
                {timeSlot.time}
              </div>
              {courts.map(court => {
                const courtSlot = court.timeSlots[timeIndex];
                const isBooked = !courtSlot.available && !!courtSlot.bookedBy;
                const isAvailable = courtSlot.available;
                const showPrice = courtSlot.available && !!courtSlot.price;

                return (
                  <button
                    key={`${court.id}-${timeSlot.time}`}
                    className={`slot-cell ${isBooked ? 'booked' : isAvailable ? 'available' : ''} ${showPrice ? 'price' : ''}`}
                    onClick={() => onSlotClick(court.id, courtSlot)}
                  >
                    {isBooked ? (
                      'gebucht'
                    ) : showPrice ? (
                      `${courtSlot.price} €`
                    ) : (
                      '- gebucht -'
                    )}
                  </button>
                );
              })}
            </React.Fragment>
          );
        })}
      </div>
    </div>
  );
};

const BookingForm: React.FC<{
  selectedDate: Date;
  userEmail: string;
  courtFilter: 'all' | 'soccer' | 'beach';
  onBook: (bookingData: BookingData) => void;
  onShowPriceInfo: () => void;
  onShowBirthdayInfo: () => void;
}> = ({ selectedDate, userEmail, courtFilter, onBook, onShowPriceInfo, onShowBirthdayInfo }) => {
  const [court, setCourt] = useState('Soccer1');
  const [timeFrom, setTimeFrom] = useState('10:00');
  const [duration, setDuration] = useState(1);
  const [birthdayPackage, setBirthdayPackage] = useState(false);

  // Filter courts based on courtFilter
  const allCourts = ['Soccer1', 'Soccer2', 'Soccer3', 'Beach1', 'Beach2', 'Beach3'];
  const courts = allCourts.filter(courtName => {
    if (courtFilter === 'all') return true;
    if (courtFilter === 'soccer') return courtName.startsWith('Soccer');
    if (courtFilter === 'beach') return courtName.startsWith('Beach');
    return true;
  });

  // Update selected court if it's not in the filtered list
  React.useEffect(() => {
    if (!courts.includes(court)) {
      setCourt(courts[0] || 'Soccer1');
    }
  }, [courtFilter, courts, court]);

  // Filter time slots to show only future slots for today
  const now = new Date();
  const isToday = format(selectedDate, 'yyyy-MM-dd') === format(now, 'yyyy-MM-dd');

  const allTimeSlots = [
    '10:00', '10:30', '11:00', '11:30', '12:00', '12:30',
    '13:00', '13:30', '14:00', '14:30', '15:00', '15:30',
    '16:00', '16:30', '17:00', '17:30', '18:00', '18:30',
    '19:00', '19:30', '20:00', '20:30', '21:00', '21:30',
    '22:00', '22:30', '23:00'
  ];

  const timeSlots = isToday ? allTimeSlots.filter(time => {
    const [hours, minutes] = time.split(':').map(Number);
    const slotDate = new Date(selectedDate);
    slotDate.setHours(hours, minutes, 0, 0);
    return slotDate >= now; // Only show future time slots
  }) : allTimeSlots;

  const durations = [
    { value: 1, label: '1.0 h' },
    { value: 1.5, label: '1.5 h' },
    { value: 2, label: '2.0 h' }
  ];

  const handleSubmit = () => {
    const bookingData: BookingData = {
      court,
      date: format(selectedDate, 'yyyy-MM-dd'),
      timeFrom,
      duration,
      birthdayPackage,
      userEmail
    };
    onBook(bookingData);
  };

  return (
    <div className="booking-form">
      <div className="form-row">
        <div className="form-group">
          <label className="form-label">
            Zieltermin: {format(selectedDate, 'EEEE d. MMMM yyyy', { locale: de })} (KW {format(selectedDate, 'w')})
          </label>
        </div>
      </div>

      <div className="form-row" style={{ marginTop: '1rem' }}>
        <div className="form-group">
          <label className="form-label">Platz:</label>
          <select value={court} onChange={(e) => setCourt(e.target.value)} className="form-select">
            {courts.map(courtOption => (
              <option key={courtOption} value={courtOption}>
                {courtOption}
              </option>
            ))}
          </select>
        </div>

        <div className="form-group">
          <label className="form-label">Von:</label>
          <select value={timeFrom} onChange={(e) => setTimeFrom(e.target.value)} className="form-select">
            {timeSlots.map(time => (
              <option key={time} value={time}>
                {time} Uhr
              </option>
            ))}
          </select>
        </div>

        <div className="form-group">
          <label className="form-label">Dauer:</label>
          <select value={duration} onChange={(e) => setDuration(Number(e.target.value))} className="form-select">
            {durations.map(dur => (
              <option key={dur.value} value={dur.value}>
                {dur.label}
              </option>
            ))}
          </select>
        </div>

        <div className="form-group">
          <label className="form-label" style={{ display: 'flex', alignItems: 'center' }}>
            Kinder-Geburtstagspaket:
            <button type="button" onClick={onShowBirthdayInfo} className="info-button">
              ℹ️
            </button>
          </label>
          <select
            value={birthdayPackage ? 'Ja' : 'Nein'}
            onChange={(e) => setBirthdayPackage(e.target.value === 'Ja')}
            className="form-select"
          >
            <option value="Nein">Nein</option>
            <option value="Ja">Ja</option>
          </select>
        </div>
      </div>

      <div className="form-row" style={{ marginTop: '1rem' }}>
        <div className="user-info-text">
          für: {userEmail}
        </div>

        <div></div>

        <button onClick={handleSubmit} className="book-button">
          Reservieren
        </button>
      </div>

      <div className="booking-info">
        Sie können ihre Bestellung und alle Kosten im nächsten Schritt überprüfen
      </div>

      <div style={{ marginTop: '0.5rem' }}>
        <button type="button" onClick={onShowPriceInfo} className="info-button">
          ℹ️
        </button>
        <span style={{ marginLeft: '0.5rem', fontSize: '0.875rem', color: '#718096' }}>
          Zeiten und Preise
        </span>
      </div>
    </div>
  );
};

const Modal: React.FC<{
  isOpen: boolean;
  onClose: () => void;
  title: string;
  children: React.ReactNode;
}> = ({ isOpen, onClose, title, children }) => {
  if (!isOpen) return null;

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content" onClick={(e) => e.stopPropagation()}>
        <div className="modal-header">
          <h2 className="modal-title">{title}</h2>
          <button onClick={onClose} className="close-button">×</button>
        </div>
        <div className="modal-body">
          {children}
        </div>
        <button onClick={onClose} className="action-button">
          Schließen
        </button>
      </div>
    </div>
  );
};

function App() {
  const [user, setUser] = useState<string | null>(null);
  const [selectedDate, setSelectedDate] = useState(new Date());
  const [currentView, setCurrentView] = useState('planer');
  const [showPriceInfo, setShowPriceInfo] = useState(false);
  const [showBirthdayInfo, setShowBirthdayInfo] = useState(false);
  const [courtFilter, setCourtFilter] = useState<'all' | 'soccer' | 'beach'>('all');

  const handleLogin = (email: string) => {
    setUser(email);
  };

  const handleLogout = () => {
    setUser(null);
  };

  const handleSlotClick = (court: string, timeSlot: TimeSlot) => {
    if (timeSlot.available) {
      console.log(`Booking slot ${timeSlot.time} for court ${court}`);
    }
  };

  const handleBooking = (bookingData: BookingData) => {
    console.log('Booking submitted:', bookingData);
    alert('Buchung erfolgreich! (Demo)');
  };

  // Filter courts based on courtFilter
  const filteredCourts = mockCourts.filter(court => {
    if (courtFilter === 'all') return true;
    if (courtFilter === 'soccer') return court.type === 'soccer';
    if (courtFilter === 'beach') return court.type === 'beach';
    return true;
  });

  if (!user) {
    return <LoginPage onLogin={handleLogin} />;
  }

  return (
    <div className="app">
      <Header
        userEmail={user}
        currentView={currentView}
        onNavigate={setCurrentView}
        onLogout={handleLogout}
      />

      {currentView === 'planer' && (
        <>
          <DateNavigator
            selectedDate={selectedDate}
            onDateChange={setSelectedDate}
            currentWeek={getWeek(selectedDate)}
            courtFilter={courtFilter}
            onCourtFilterChange={setCourtFilter}
          />

          <div style={{ flex: 1, overflow: 'auto' }}>
            <TimeGrid
              courts={filteredCourts}
              selectedDate={selectedDate}
              onSlotClick={handleSlotClick}
            />
          </div>

          <BookingForm
            selectedDate={selectedDate}
            userEmail={user}
            courtFilter={courtFilter}
            onBook={handleBooking}
            onShowPriceInfo={() => setShowPriceInfo(true)}
            onShowBirthdayInfo={() => setShowBirthdayInfo(true)}
          />
        </>
      )}

      {currentView === 'nutzerkonto' && (
        <div style={{ flex: 1, padding: '1.5rem', backgroundColor: '#f7fafc' }}>
          <h2>Nutzerkonto</h2>
          <p>Benutzer: {user}</p>
          <p>Diese Seite ist in Entwicklung...</p>
        </div>
      )}

      {currentView === 'buchungsübersicht' && (
        <div style={{ flex: 1, padding: '1.5rem', backgroundColor: '#f7fafc' }}>
          <h2>Buchungsübersicht</h2>
          <p>Hier werden Ihre Buchungen angezeigt...</p>
          <p>Diese Seite ist in Entwicklung...</p>
        </div>
      )}

      <Modal
        isOpen={showPriceInfo}
        onClose={() => setShowPriceInfo(false)}
        title="Info - Zeiten und Preise"
      >
        <div>
          <h3 style={{ marginBottom: '0.75rem', color: '#2d3748' }}>
            Preisstaffelung Soccer: Montags bis Freitags
          </h3>
          <ul style={{ marginBottom: '1rem', paddingLeft: '1rem' }}>
            <li>10-14h je halbe Stunde 22 €</li>
            <li>14-17h je halbe Stunde 30 €</li>
            <li>17-23h je halbe Stunde 34 €</li>
          </ul>

          <h3 style={{ marginBottom: '0.75rem', color: '#2d3748' }}>
            Preisstaffelung Beach: Montags bis Freitags
          </h3>
          <ul style={{ paddingLeft: '1rem' }}>
            <li>10-23h je halbe Stunde 15,00 €</li>
          </ul>
        </div>
      </Modal>

      <Modal
        isOpen={showBirthdayInfo}
        onClose={() => setShowBirthdayInfo(false)}
        title="Info - Kindergeburtstag"
      >
        <div>
          <h3 style={{ marginBottom: '0.75rem', color: '#2d3748' }}>
            Soccer Kinder-Geburtstagsparty
          </h3>
          <p style={{ marginBottom: '0.5rem' }}>
            Mit Essen und 4L Mineralwasser und 3L Apfelschorle Paket
          </p>
        </div>
      </Modal>
    </div>
  );
}

export default App;
