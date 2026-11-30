"use client";

import { zodResolver } from "@hookform/resolvers/zod";
import { useMutation } from "@tanstack/react-query";
import { useRouter } from "next/navigation";
import { useForm } from "react-hook-form";
import { z } from "zod";
import { login } from "@/lib/api";

const schema = z.object({ email: z.string().refine((value) => value === "admin" || z.string().email().safeParse(value).success, "Enter a valid email address or the demo username admin."), password: z.string().min(1, "Enter your password.") });
type FormData = z.infer<typeof schema>;

export function LoginForm() {
  const router = useRouter();
  const form = useForm<FormData>({ resolver: zodResolver(schema), defaultValues: { email: "", password: "" } });
  const mutation = useMutation({
    mutationFn: (values: FormData) => login(values.email, values.password),
    onSuccess: ({ user, tokens }) => {
      localStorage.setItem("hsm.tokens", JSON.stringify(tokens));
      router.replace(user.role === "supervisor" ? "/supervisor" : "/nurse");
    },
  });
  return <form onSubmit={form.handleSubmit((values) => mutation.mutate(values))}>
    <div className="field"><label htmlFor="email">Email or username</label><input id="email" type="text" autoComplete="username" {...form.register("email")} />{form.formState.errors.email && <small className="error">{form.formState.errors.email.message}</small>}</div>
    <div className="field"><label htmlFor="password">Password</label><input id="password" type="password" autoComplete="current-password" {...form.register("password")} />{form.formState.errors.password && <small className="error">{form.formState.errors.password.message}</small>}</div>
    {mutation.isError && <div className="error" role="alert">{mutation.error.message}</div>}
    <button className="button" disabled={mutation.isPending}>{mutation.isPending ? "Signing in…" : "Sign in"}</button>
  </form>;
}
