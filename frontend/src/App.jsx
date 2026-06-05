import { BrowserRouter, Routes, Route } from "react-router-dom";

import Login from "./pages/Login";
import Register from "./pages/Register";
import Dashboard from "./pages/Dashboard";
import CreateDrive from "./pages/CreateDrive";
import AIAnalyzer from "./pages/AIAnalyzer";

function App() {

  return (

    <BrowserRouter>

      <Routes>

        <Route
          path="/"
          element={<Login />}
        />

        <Route
          path="/register"
          element={<Register />}
        />

        <Route
          path="/dashboard"
          element={<Dashboard />}
        />

        <Route
          path="/create-drive"
          element={<CreateDrive />}
        />

        <Route
          path="/analyze/:driveId"
          element={<AIAnalyzer />}
        />

      </Routes>

    </BrowserRouter>

  );
}

export default App;