import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { authAPI } from "../services/api";
import Card from "../components/Card";
import "./Booking.css";

function Bookings() {
  const [bookings, setBookings] = useState([]);
  const navigate = useNavigate();

  // ================= FETCH BOOKINGS =================
  authAPI.get("bookings/")
  .then(res => setBookings(res.data))
  .catch(err => {
    console.error(err);
    if (err.response?.status === 401) {
      alert("Session expired");
      navigate("/login");
    } else {
      alert("Backend error: check server");
    }
  });

  // ================= CANCEL BOOKING =================
  const cancelBooking = async (booking) => {
    try {
      const url =
        booking.booking_type === "train"
          ? `bookings/train/cancel/${booking.id}/`
          : `bookings/cancel/${booking.id}/`;

      await authAPI.post(url);

      alert("Booking cancelled successfully");

      setBookings((prev) =>
        prev.map((b) =>
          b.id === booking.id ? { ...b, status: "CANCELLED" } : b
        )
      );
    } catch (err) {
      console.error(err);
      alert("Cancel failed");
    }
  };

  // ================= DOWNLOAD TICKET =================
  const downloadTicket = (booking) => {
    let ticket = "";

    // ✈️ FLIGHT TICKET
    if (booking.booking_type === "flight") {
      ticket = `
TripEase - Flight Ticket
-----------------------
Airline: ${booking.flight.airline}
Flight No: ${booking.flight.flight_number}
From: ${booking.flight.source}
To: ${booking.flight.destination}
Date: ${booking.flight.departure_date}
Seats: ${booking.seats_booked}
Amount: ₹${booking.amount_paid}
Status: ${booking.status}
`;
    }

    // 🚆 TRAIN TICKET
    if (booking.booking_type === "train") {
      ticket = `
TripEase - Train Ticket
-----------------------
Train: ${booking.train.train_name}
Train No: ${booking.train.train_number}
From: ${booking.source}
To: ${booking.destination}
Coach: ${booking.coach.coach_type}
Seats: ${booking.seats_booked}
Amount: ₹${booking.amount_paid}
Status: ${booking.status}
`;
    }

    const blob = new Blob([ticket], { type: "text/plain" });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = `ticket_${booking.id}.txt`;
    link.click();
  };

  return (
    <div className="bookings-container">
      <h2>My Bookings</h2>

      {bookings.length === 0 && (
        <p className="empty">No bookings found</p>
      )}

      {bookings.map((booking) => (
        <Card key={booking.id}>
          <div className="booking-header">
            <span className={`badge ${booking.booking_type}`}>
              {booking.booking_type === "flight" ? "✈️ Flight" : "🚆 Train"}
            </span>

            <span className={`status ${booking.status.toLowerCase()}`}>
              {booking.status}
            </span>
          </div>

          {/* FLIGHT */}
          {booking.booking_type === "flight" && (
            <>
              <h3>{booking.flight.airline}</h3>
              <p>
                {booking.flight.source} → {booking.flight.destination}
              </p>
            </>
          )}

          {/* TRAIN */}
          {booking.booking_type === "train" && (
            <>
              <h3>{booking.train.train_name}</h3>
              <p>
                {booking.source} → {booking.destination}
              </p>
            </>
          )}

          <div className="booking-actions">
            <button onClick={() => downloadTicket(booking)}>
              Download Ticket
            </button>

            {booking.status === "CONFIRMED" && (
              <button
                className="cancel-btn"
                onClick={() => cancelBooking(booking)}
              >
                Cancel
              </button>
            )}
          </div>
        </Card>
      ))}
    </div>
  );
}

export default Bookings;
