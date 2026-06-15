import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api/client";

export default function RentalsPage() {
    const [rentals, setRentals] = useState<any[]>([]);
    const [error, setError] = useState("");
    const [processingUid, setProcessingUid] = useState<string | null>(null);
    const navigate = useNavigate();

    useEffect(() => {
        loadRentals();
    }, []);

    const loadRentals = async () => {
        try {
            setError("");
            const response = await api.get("/api/v1/rental");
            setRentals(response.data);
        } catch (e: any) {
            if (e.response?.status === 401) {
                localStorage.removeItem("access_token");
                navigate("/login");
                return;
            }

            setError("Не удалось загрузить список аренд");
        }
    };

    const updateRentalLocally = (rentalUid: string, status: string) => {
        setRentals((prev) =>
            prev.map((rental) =>
                rental.rentalUid === rentalUid
                    ? {
                        ...rental,
                        status,
                        payment: status === "CANCELED"
                            ? { ...(rental.payment || {}), status: "CANCELED" }
                            : rental.payment,
                    }
                    : rental
            )
        );
    };

    const cancelRental = async (rentalUid: string) => {
        try {
            setError("");
            setProcessingUid(rentalUid);

            const response = await api.delete(`/api/v1/rental/${rentalUid}`);

            if (response.data?.status) {
                updateRentalLocally(rentalUid, response.data.status);
            } else {
                updateRentalLocally(rentalUid, "CANCELED");
            }

            await loadRentals();
        } catch (e: any) {
            setError(e.response?.data?.message || "Не удалось отменить аренду");
        } finally {
            setProcessingUid(null);
        }
    };

    const finishRental = async (rentalUid: string) => {
        try {
            setError("");
            setProcessingUid(rentalUid);

            const response = await api.post(`/api/v1/rental/${rentalUid}/finish`);

            if (response.data?.status) {
                updateRentalLocally(rentalUid, response.data.status);
            } else {
                updateRentalLocally(rentalUid, "FINISHED");
            }

            await loadRentals();
        } catch (e: any) {
            setError(e.response?.data?.message || "Не удалось завершить аренду");
        } finally {
            setProcessingUid(null);
        }
    };

    return (
        <div className="page">
            <div className="page-title">
                <h1>Список аренд</h1>
                <p>Просмотр активных, отмененных и завершенных аренд.</p>
            </div>

            {error && <div className="card error">{error}</div>}

            <div className="grid">
                {rentals.map((rental) => (
                    <div className="card" key={rental.rentalUid}>
                        <h3>
                            {rental.car?.brand} {rental.car?.model}
                        </h3>

                        <div>Статус: {rental.status}</div>
                        <div>Дата начала: {rental.dateFrom}</div>
                        <div>Дата окончания: {rental.dateTo}</div>
                        <div>Статус оплаты: {rental.payment?.status}</div>

                        {rental.status === "IN_PROGRESS" && (
                            <div className="actions">
                                <button
                                    disabled={processingUid === rental.rentalUid}
                                    onClick={() => cancelRental(rental.rentalUid)}
                                >
                                    Отменить
                                </button>
                                {' '}
                                <button
                                    disabled={processingUid === rental.rentalUid}
                                    onClick={() => finishRental(rental.rentalUid)}
                                >
                                    Завершить
                                </button>
                            </div>
                        )}
                    </div>
                ))}
            </div>
        </div>
    );
}
