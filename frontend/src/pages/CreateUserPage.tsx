import { useState } from "react";
import axios from "axios";

export default function CreateUserPage() {
    const [username, setUsername] = useState("");
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [firstName, setFirstName] = useState("");
    const [lastName, setLastName] = useState("");
    const [role, setRole] = useState("USER");

    const [message, setMessage] = useState("");
    const [error, setError] = useState("");

    const createUser = async (event: React.FormEvent) => {
        event.preventDefault();

        setMessage("");
        setError("");

        try {
            const token = localStorage.getItem("access_token");

            const response = await axios.post(
                `${window.location.origin}/api/v1/users`,
                {
                    username,
                    email,
                    password,
                    firstName,
                    lastName,
                    role,
                },
                {
                    headers: {
                        Authorization: `Bearer ${token}`,
                        "Content-Type": "application/json",
                    },
                }
            );

            setMessage(`User ${response.data.username} created successfully`);

            setUsername("");
            setEmail("");
            setPassword("");
            setFirstName("");
            setLastName("");
            setRole("USER");
        } catch (e: any) {
            if (e.response?.status === 403) {
                setError("Only admin can create users");
            } else if (e.response?.data?.message) {
                setError(e.response.data.message);
            } else {
                setError("Cannot create user");
            }
        }
    };

    return (
        <div className="page">
            <div className="page-title">
                <h1>Создание пользователя</h1>
                <p>Заполните форму для создания нового пользователя.</p>
            </div>

            <form className="card form-card" onSubmit={createUser}>
                {message && <div className="success">{message}</div>}
                {error && <div className="error">{error}</div>}

                <label>Логин</label>
                <input
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                    required
                />

                <label>Email</label>
                <input
                    type="email"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    required
                />

                <label>Пароль</label>
                <input
                    type="password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    required
                />

                <label>Имя</label>
                <input
                    value={firstName}
                    onChange={(e) => setFirstName(e.target.value)}
                />

                <label>Фамилия</label>
                <input
                    value={lastName}
                    onChange={(e) => setLastName(e.target.value)}
                />

                <label>Роль</label>
                <select value={role} onChange={(e) => setRole(e.target.value)}>
                    <option value="USER">USER</option>
                    <option value="ADMIN">ADMIN</option>
                </select>

                <button type="submit" style={{ marginTop: '20px' }}>Создать пользователя</button>
            </form>
        </div>
    );
}