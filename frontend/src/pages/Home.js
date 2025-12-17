import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { API, authAPI } from "../services/api";
import PaymentModal from "../components/PaymentModal";
import { openRazorpay } from "../services/payment";
import "./Home.css";

function Home() {
  const navigate = useNavigate();

  // ===== TAB =====
  const [activeTab, setActiveTab] = useState("flight");

  // ===== FLIGHT =====
  const [source, setSource] = useState("");
  const [destination, setDestination] = useState("");
  const [date, setDate] = useState("");
  const [flights, setFlights] = useState([]);

  // ===== TRAIN =====
  const [trainSource, setTrainSource] = useState("");
  const [trainDestination, setTrainDestination] = useState("");
  const [trainDate, setTrainDate] = useState("");
  const [trains, setTrains] = useState([]);

  // ===== PAYMENT =====
  const [showPayment, setShowPayment] = useState(false);
  const [selectedBooking, setSelectedBooking] = useState(null);

  // ================= FLIGHT SEARCH =================
  const searchFlights = async () => {
    try {
      const res = await API.get(
        `flights/search/?source=${source}&destination=${destination}&date=${date}`
      );
      setFlights(res.data);
    } catch {
      alert("Flight search failed");
    }
  };

  // ================= TRAIN SEARCH =================
  const searchTrains = async () => {
    try {
      const res = await API.get(
        `trains/search/?source=${trainSource}&destination=${trainDestination}&date=${trainDate}`
      );
      setTrains(res.data);
    } catch {
      alert("Train search failed");
    }
  };

  // ================= FLIGHT BOOKING =================
  const handleFlightBooking = async (flight) => {
    try {
      const res = await authAPI.post("bookings/create/", {
        flight_id: flight.id,
        seats: 1,
      });
      setSelectedBooking(res.data);
      setShowPayment(true);
    } catch (err) {
      if (err.response?.status === 401) navigate("/login");
      else alert("Flight booking failed");
    }
  };

  // ================= TRAIN BOOKING =================
  const handleTrainBooking = async (schedule, coach) => {
    try {
      const res = await authAPI.post(
        "trains/trains-bookings/create/",
        {
          schedule_id: schedule.id,   // ✅ ADD THIS
          coach_id: coach.id,
          seats: 1,
        }
      );
      setSelectedBooking(res.data);
      setShowPayment(true);
    } catch (err) {
      if (err.response?.status === 401) {
        navigate("/login");
      } else {
        alert("Train booking failed");
      }
    }
  };


  // ================= PAYMENT =================
  const handlePayment = () => {
    if (!selectedBooking) return;

    openRazorpay({
      amount: selectedBooking.amount_paid,
      onSuccess: async (response) => {
        try {
          await authAPI.post("payments/create/", {
            booking_id: selectedBooking.id,

            // ✅ THIS IS THE MISSING LINE
            booking_type: activeTab === "train" ? "train" : "flight",

            razorpay_payment_id: response.razorpay_payment_id,
            amount: selectedBooking.amount_paid,
          });

          alert("Payment Successful ✅");
          setShowPayment(false);
        } catch (err) {
          console.error(err);
          alert("Payment save failed");
        }
      },
    });
  };

  return (
    <div className="container">

      {/* ===== TABS ===== */}
      <div style={{ marginBottom: "20px" }}>
        <button onClick={() => setActiveTab("flight")}>✈️ Flights</button>
        <button
          onClick={() => setActiveTab("train")}
          style={{ marginLeft: "10px" }}
        >
          🚆 Trains
        </button>
      </div>

      {/* ================= FLIGHTS ================= */}
      {activeTab === "flight" && (
        <>
          <div className="search-box">
            <h2>Search Flights</h2>

            <input
              placeholder="From"
              value={source}
              onChange={(e) => setSource(e.target.value)}
            />

            <input
              placeholder="To"
              value={destination}
              onChange={(e) => setDestination(e.target.value)}
            />

            <input
              type="date"
              value={date}
              onChange={(e) => setDate(e.target.value)}
            />

            <button onClick={searchFlights}>Search</button>
          </div>

          {flights.map((flight) => (
            <div className="flight-card" key={flight.id}>
              <h3>
                {flight.airline} ({flight.flight_number})
              </h3>
              <p>{flight.source} → {flight.destination}</p>
              <p>Date: {flight.departure_date}</p>
              <p>₹ {flight.price}</p>

              <button onClick={() => handleFlightBooking(flight)}>
                Book Flight
              </button>
            </div>
          ))}
        </>
      )}

      {/* ================= TRAINS ================= */}
      {activeTab === "train" && (
        <>
          <div className="search-box">
            <h2>Search Trains</h2>

            <input
              placeholder="From"
              value={trainSource}
              onChange={(e) => setTrainSource(e.target.value)}
            />

            <input
              placeholder="To"
              value={trainDestination}
              onChange={(e) => setTrainDestination(e.target.value)}
            />

            <input
              type="date"
              value={trainDate}
              onChange={(e) => setTrainDate(e.target.value)}
            />

            <button onClick={searchTrains}>Search</button>
          </div>

          {trains.map((schedule) => (
            <div className="flight-card" key={schedule.id}>
              <h3>
                {schedule.train.train_name} (
                {schedule.train.train_number})
              </h3>

              <p>{schedule.source} → {schedule.destination}</p>
              <p>Date: {schedule.departure_date}</p>

              {schedule.coaches.map((coach) => (
                <div key={coach.id} style={{ marginTop: "8px" }}>
                  <p>
                    {coach.coach_type} | ₹{coach.price}
                  </p>
                  <button onClick={() => handleTrainBooking(schedule, coach)}>

                    Book {coach.coach_type}
                  </button>
                </div>
              ))}
            </div>
          ))}
        </>
      )}

      {/* ===== PAYMENT ===== */}
      {showPayment && selectedBooking && (
        <PaymentModal
          amount={selectedBooking.amount_paid}
          onClose={() => setShowPayment(false)}
          onPay={handlePayment}
        />
      )}
    </div>
  );
}

export default Home;
