import { LoginForm } from "@/components/login-form";

export default function LoginPage() {
  return <main className="login-wrap"><section className="login-card"><div className="brand">HSM <span>●</span></div><h1>Welcome back</h1><p className="subtext">Sign in to your hospital coordination workspace.</p><LoginForm /></section></main>;
}
