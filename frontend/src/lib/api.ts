const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000/api/v1";

export type Role = "supervisor" | "nurse";
export type UserProfile = {
  id: string;
  email: string;
  full_name: string;
  role: Role;
  hospital_id: string;
  hospital_name: string;
};
export type TokenPair = { access_token: string; refresh_token: string; token_type: "bearer" };
export type AuthResponse = { user: UserProfile; tokens: TokenPair };
type Envelope<T> = { data: T };

export class ApiError extends Error {
  constructor(message: string, public status: number) { super(message); }
}

export async function apiRequest<T>(path: string, options: RequestInit = {}, token?: string): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...options.headers,
    },
  });
  const body = await response.json().catch(() => null);
  if (!response.ok) {
    if (response.status === 401 && typeof window !== "undefined") {
      localStorage.removeItem("hsm.tokens");
      if (window.location.pathname !== "/login") window.location.assign("/login");
    }
    throw new ApiError(body?.error?.message ?? body?.detail ?? "The request could not be completed.", response.status);
  }
  return (body as Envelope<T>).data;
}

export function getTokens(): TokenPair | null {
  if (typeof window === "undefined") return null;
  const value = localStorage.getItem("hsm.tokens");
  if (!value) return null;
  try { return JSON.parse(value) as TokenPair; } catch { return null; }
}

export async function login(email: string, password: string): Promise<AuthResponse> {
  return apiRequest<AuthResponse>("/auth/login", { method: "POST", body: JSON.stringify({ email, password }) });
}
