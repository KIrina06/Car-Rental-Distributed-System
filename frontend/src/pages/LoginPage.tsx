export default function LoginPage() {
    const login = () => {
        const origin = window.location.origin;

        window.location.href =
            `${origin}/api/v1/authorize` +
            "?client_id=frontend" +
            `&redirect_uri=${encodeURIComponent(`${origin}/callback`)}` +
            "&response_type=code" +
            "&scope=openid profile email" +
            "&state=123";
    };

    return (
        <div className="auth-page">
            <div className="auth-card">
                <h1 className="auth-title">Вход</h1>

                <div className="auth-subtitle">
                    Авторизуйтесь для аренды автомобилей
                </div>

                <button className="auth-button" onClick={login}>
                    Войти
                </button>
            </div>
        </div>
    );
}