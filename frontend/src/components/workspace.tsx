"use client";

import { useQuery } from "@tanstack/react-query";
import { useRouter } from "next/navigation";
import { useEffect } from "react";
import { apiRequest, getTokens, type Role, type UserProfile } from "@/lib/api";

const navigation: Record<Role, string[]> = {
  supervisor: ["Overview", "Patients", "Staff", "Workload", "Assignments", "Assistance", "Handovers", "Tasks", "Reports", "Settings"],
  nurse: ["My overview", "My patients", "My tasks", "Responsibilities", "Handovers", "Assistance", "Interruptions", "Shift history", "Profile"],
};

export function Workspace({ role }: { role: Role }) {
  const router = useRouter();
  const tokens = getTokens();
  const previewEnabled = process.env.NODE_ENV === "development" && process.env.NEXT_PUBLIC_PREVIEW_MODE === "true";
  const profile = useQuery({
    queryKey: ["current-user"],
    enabled: !previewEnabled && Boolean(tokens?.access_token),
    queryFn: () => apiRequest<UserProfile>("/auth/me", {}, tokens!.access_token),
  });
  useEffect(() => { if (!previewEnabled && !tokens) router.replace("/login"); }, [previewEnabled, tokens, router]);

  if (!previewEnabled && !tokens) return <div className="status" role="status">Opening sign in…</div>;
  if (!previewEnabled && profile.isLoading) return <div className="status" role="status">Loading your workspace…</div>;
  if (!previewEnabled && profile.isError) return <div className="status" role="alert">{profile.error.message || "Could not load your profile."}</div>;
  const currentUser: UserProfile | undefined = previewEnabled
    ? {
        id: "preview-user",
        email: role === "supervisor" ? "supervisor@preview.local" : "nurse@preview.local",
        full_name: role === "supervisor" ? "Demo Supervisor" : "Demo Nurse",
        role,
        hospital_id: "a11ce000-0000-4000-8000-000000000001",
        hospital_name: "HSM Demo Hospital",
      }
    : profile.data;
  if (!currentUser) return <div className="status">No profile is available for this account.</div>;
  if (currentUser.role !== role) {
    router.replace(currentUser.role === "supervisor" ? "/supervisor" : "/nurse");
    return <div className="status">Opening your workspace…</div>;
  }

  return <div className="frame">
    <aside className="sidebar"><div className="brand">HSM <span>●</span></div><div className="workspace-label">{role} workspace</div>{navigation[role].map((item, index) => <div className={`nav-item ${index === 0 ? "active" : ""}`} key={item}>{item}</div>)}<div className="sidebar-bottom">{currentUser.hospital_name}</div></aside>
    <div className="content"><header className="topbar"><strong>{role === "supervisor" ? "Supervisor" : "Nurse"} workspace</strong><div><small>{currentUser.full_name}</small> {!previewEnabled && <button className="logout" onClick={() => { localStorage.removeItem("hsm.tokens"); router.replace("/login"); }}>Sign out</button>}</div></header>
      <main className="main"><div className="eyebrow">{currentUser.hospital_name} · Hospital ID {currentUser.hospital_id.replaceAll("-", "")}</div>{previewEnabled && <div className="status">Development preview · demo identity and hospital only</div>}<h1>{role === "supervisor" ? "Operational overview" : "Your shift overview"}</h1><p className="subtext">{role === "supervisor" ? "Your team’s coordination workspace." : "Your personal coordination workspace."}</p><section className="panel"><h2>Workspace setup</h2><p>This Phase 1 shell is connected to your HSM account. Operational data will appear here as the backend services are added. No sample or patient data is shown.</p></section></main>
    </div>
  </div>;
}
