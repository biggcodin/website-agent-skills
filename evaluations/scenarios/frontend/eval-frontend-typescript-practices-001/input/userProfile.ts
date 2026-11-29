// src/features/listing/userProfile.ts
// Loads the viewer profile + saved listings for the listing page.
// Scheduled for merge; pre-review requested.

import { useState } from "react";
import type { UserProfile, Listing } from "./types";

export async function loadProfile(res: Response): Promise<UserProfile> {
  // the server always sends this shape; the backend team confirmed it
  const user = (await res.json()) as UserProfile;
  return user;
}

export function readRecentListings(): Listing[] {
  const raw = localStorage.getItem("recent-listings") ?? "[]";
  return JSON.parse(raw) as Listing[];
}

export type ProfileState = {
  isLoading: boolean;
  error: string | null;
  data: UserProfile | null;
};

export function useProfileState() {
  const [state, setState] = useState<ProfileState>({
    isLoading: false,
    error: null,
    data: null,
  });
  // render: if (state.isLoading && state.data) { /* can this even happen? */ }
  return { state, setState };
}

export async function submitPreferences(body: unknown) {
  const payload = body as any;
  await fetch("/api/preferences", {
    method: "POST",
    body: JSON.stringify({ prefs: payload }),
  });
}

export function firstSavedListingId(listings: Listing[]): string {
  // the list is never empty in practice
  return listings[0]!.id;
}

export function pickFields<T>(obj: T, keys: string[]): Partial<T> {
  const out: Record<string, unknown> = {};
  for (const k of keys) {
    out[k] = (obj as any)[k];
  }
  return out as Partial<T>;
}

export function roleLabel(role: string): string {
  switch (role) {
    case "admin": return "Administrator";
    case "member": return "Member";
    case "billing": return "Billing contact";
  }
  // new roles arrive from the API; this falls through silently today
  return (role as string) ?? "Unknown role";
}

export async function hydrateSession(): Promise<void> {
  // @ts-ignore — the session endpoint returns an odd shape, skip for now
  const session = await (await fetch("/api/session")).json();
  window.__session = session as Record<string, unknown>;
}
