import { useLocation } from "react-router-dom";

function Ticket() {
  const { state } = useLocation();
  const booking = state?.booking;

  if (!booking) return <p>No ticket found</p>;

  return (
    <div className="ticket">
      <h2>✈ TripEase E-Ticket</h2>
      <p><b>Airline:</b> {booking.flight.airline}</p>
      <p><b>Flight:</b> {booking.flight.flight_number}</p>
      <p><b>Route:</b> {booking.flight.source} → {booking.flight.destination}</p>
      <p><b>Date:</b> {booking.flight.departure_date}</p>
      <p><b>Seats:</b> {booking.seats_booked}</p>
      <p><b>Amount:</b> ₹{booking.amount_paid}</p>
      <p><b>Status:</b> {booking.status}</p>

      <button onClick={() => window.print()}>
        Download / Print Ticket
      </button>
    </div>
  );
}

export default Ticket;
