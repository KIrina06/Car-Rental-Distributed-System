import { jwtDecode } from "jwt-decode";

type JwtPayload = {
    role?: string;
    username?: string;
    email?: string;
};

export function getCurrentUser(): JwtPayload | null {
    const token = localStorage.getItem("access_token");

    if (!token) {
        return null;
    }

    try {
        return jwtDecode<JwtPayload>(token);
    } catch {
        return null;
    }
}

export function isAdmin(): boolean {
    return getCurrentUser()?.role === "ADMIN";
}