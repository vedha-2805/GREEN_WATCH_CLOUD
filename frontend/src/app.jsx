import React from "react";
import { createBrowserRouter, RouterProvider } from "react-router-dom";
import Dashboard from "./pages/Dashboard";
import Alerts from "./pages/Alerts";
import Reports from "./pages/Reports";
import AuthPage from "./pages/AuthPage";
import Navbar from "./components/Navbar";

// Define routes
const router = createBrowserRouter([
  {
    path: "/",
    element: (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="p-6">
          <Dashboard />
        </div>
      </div>
    ),
  },
  {
    path: "/alerts",
    element: (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="p-6">
          <Alerts />
        </div>
      </div>
    ),
  },
  {
    path: "/reports",
    element: (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="p-6">
          <Reports />
        </div>
      </div>
    ),
  },
  {
    path: "/auth",
    element: (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="p-6">
          <AuthPage />
        </div>
      </div>
    ),
  },
]);

function App() {
  return <RouterProvider router={router} />;
}

export default App;
