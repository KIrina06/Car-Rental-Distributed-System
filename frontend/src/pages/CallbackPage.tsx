import axios from "axios";
import { useEffect } from "react";
import { useNavigate } from "react-router-dom";

export default function CallbackPage() {
    const navigate = useNavigate();

    useEffect(() => {
        const exchangeCode = async () => {
            const origin = window.location.origin;
            const params = new URLSearchParams(window.location.search);
            const code = params.get("code");

            if (!code) {
                navigate("/login");
                return;
            }

            const body = new URLSearchParams();
            body.append("grant_type", "authorization_code");
            body.append("client_id", "frontend");
            body.append("client_secret", "secret");
            body.append("code", code);
            body.append("redirect_uri", `${origin}/callback`);

            const response = await axios.post(
                `${origin}/oauth/token`,
                body,
                {
                    headers: {
                        "Content-Type": "application/x-www-form-urlencoded",
                    },
                }
            );

            localStorage.setItem("access_token", response.data.access_token);
            navigate("/cars");
        };

        exchangeCode().catch(() => navigate("/login"));
    }, [navigate]);

    return <div className="page">Идет авторизация...</div>;
}