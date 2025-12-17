import { Link, useNavigate } from "react-router-dom";
import { isAuthenticated, logout } from "../services/auth";
import { useEffect, useState } from "react";
import "./Navbar.css";

function Navbar() {
  const navigate = useNavigate();
  const [theme, setTheme] = useState(
    localStorage.getItem("theme") || "light"
  );

  useEffect(() => {
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem("theme", theme);
  }, [theme]);

  const toggleTheme = () =>
    setTheme(theme === "light" ? "dark" : "light");

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  return (
    <nav className="navbar">
      <h2>TripEase</h2>

      <div className="nav-links">
        <Link to="/">Home</Link>

        {isAuthenticated() ? (
          <>
            <Link to="/bookings">My Bookings</Link>
            <span onClick={handleLogout}>Logout</span>
          </>
        ) : (
          <Link to="/login">Login</Link>
        )}

        <button className="theme-btn" onClick={toggleTheme}>
          {theme === "light" ? "🌙" : "☀️"}
        </button>
      </div>
    </nav>
  );
}

export default Navbar;
