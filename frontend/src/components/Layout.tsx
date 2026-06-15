import { Link, Outlet, useNavigate } from "react-router-dom";
import { isAdmin } from "../api/auth";

export default function Layout() {
    const navigate = useNavigate();
    const admin = isAdmin();

    const logout = () => {
        localStorage.removeItem("access_token");
        navigate("/login");
    };

    return (
        <div>
            <header className="header">
                <div className="logo">🚗 Аренда автомобилей</div>

                <Link to="/cars">Автомобили</Link>
                <Link to="/rentals">Аренды</Link>

                {admin && <Link to="/statistics">Статистика</Link>}
                {admin && <Link to="/users/create">Создать пользователя</Link>}

                <button onClick={logout}>Выход</button>
            </header>

            <main>
                <Outlet />
            </main>
        </div>
    );
}