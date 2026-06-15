import {
    BrowserRouter,
    Navigate,
    Route,
    Routes,
} from "react-router-dom";

import LoginPage from "../pages/LoginPage";
import CallbackPage from "../pages/CallbackPage";
import CarsPage from "../pages/CarsPage";
import RentalsPage from "../pages/RentalsPage";
import StatisticsPage from "../pages/StatisticsPage";
import Layout from "../components/Layout";
import CreateUserPage from "../pages/CreateUserPage";

export default function AppRouter() {
    return (
        <BrowserRouter>
            <Routes>
                <Route path="/login" element={<LoginPage />} />
                <Route path="/callback" element={<CallbackPage />} />

                <Route element={<Layout />}>
                    <Route path="/cars" element={<CarsPage />} />
                    <Route path="/rentals" element={<RentalsPage />} />
                    <Route path="/statistics" element={<StatisticsPage />} />
                    <Route path="/users/create" element={<CreateUserPage />} />
                </Route>

                <Route path="*" element={<Navigate to="/cars" />} />
            </Routes>
        </BrowserRouter>
    );
}