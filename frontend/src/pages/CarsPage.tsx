import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api/client";

export default function CarsPage() {
    const [cars, setCars] = useState<any[]>([]);
    const [error, setError] = useState("");
    const navigate = useNavigate();

    useEffect(() => {
        loadCars();
    }, []);

    const loadCars = async () => {
        try {
            setError("");

            const response = await api.get(
                "/api/v1/cars?page=1&size=10&showAll=false"
            );

            setCars(response.data.items || []);
        } catch (e: any) {
            if (e.response?.status === 401) {
                localStorage.removeItem("access_token");
                navigate("/login");
                return;
            }

            setError("Не удалось загрузить список машин");
        }
    };

    const createRental = async (carUid: string) => {
        try {
            setError("");

            await api.post("/api/v1/rental", {
                carUid,
                dateFrom: "2021-10-08",
                dateTo: "2021-10-11",
            });

            navigate("/rentals");
        } catch (e: any) {
            if (e.response?.status === 401) {
                localStorage.removeItem("access_token");
                navigate("/login");
                return;
            }

            setError("Не удалось забронировать машину");
        }
    };

    return (
        <div className="page">
            <div className="page-title">
                <h1>Доступные автомобили</h1>
                <p>Выберите доступную машину и оформите аренду.</p>
            </div>

            {error && <div className="card error">{error}</div>}

            {cars.length === 0 && !error && (
                <div className="card">
                    Доступных машин пока нет.
                </div>
            )}

            <div className="grid">
                {cars.map((car) => (
                    <div className="card car-card" key={car.carUid}>
                        <div className="car-image" />

                        <div className="car-content">
                            <h3 className="car-title">
                                {car.brand} {car.model}
                            </h3>

                            <div className="meta">
                                Регистрационный номер: {car.registrationNumber}
                            </div>

                            <div className="tags">
                                <span className="tag">{car.type}</span>

                                {car.power && (
                                    <span className="tag">{car.power} л.с.</span>
                                )}

                                <span className="tag">
                                    {car.available ? "доступна" : "занята"}
                                </span>
                            </div>

                            <div
                                className={
                                    car.available
                                        ? "status available"
                                        : "status unavailable"
                                }
                            >
                                Статус:{" "}
                                {car.available
                                    ? "доступна для аренды"
                                    : "недоступна"}
                            </div>

                            <div className="price">
                                от {car.price} ₽ / сутки
                            </div>

                            {car.available && (
                                <button onClick={() => createRental(car.carUid)}>
                                    Забронировать
                                </button>
                            )}
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
}