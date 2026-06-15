import { useEffect, useState } from "react";
import api from "../api/client";

export default function StatisticsPage() {
    const [statistics, setStatistics] = useState<any>(null);
    const [error, setError] = useState("");

    useEffect(() => {
        loadStatistics();
    }, []);

    const loadStatistics = async () => {
        try {
            const response = await api.get("/api/v1/statistics");
            setStatistics(response.data);
        } catch (e: any) {
            if (e.response?.status === 403) {
                setError("Только администратор может видеть статистику");
            } else {
                setError("Невозможно подгрузить статистику");
            }
        }
    };

    return (
        <div className="page">
            <div className="page-title">
                <h1>Статистика</h1>
                <p>Административный отчет, основанный на событиях в Kafka.</p>
            </div>

            {error && <div className="card error">{error}</div>}

            {statistics && (
                <div className="card">
                    <h3>Всего событий: {statistics.totalEvents}</h3>
                    <h3>Суммарный доход: {statistics.totalIncome}</h3>

                    <h2>События по типам</h2>

                    {statistics.eventsByType.map((item: any) => (
                        <div className="stat-row" key={item.event_type}>
                            <span>{item.event_type}</span>
                            <strong>{item.count}</strong>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}