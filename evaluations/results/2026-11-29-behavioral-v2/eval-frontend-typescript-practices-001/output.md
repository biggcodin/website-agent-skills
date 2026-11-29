# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:11:45Z_

---

## Findings

1. **Untyped JSON parsing with assertion**: `loadProfile` and `readRecentListings` use `as` casts for JSON parsing. Violates "Validate at every trust boundary" rule. Fix: Add schema parsing with zod.

2. **Boolean-based state modeling**: `ProfileState` uses separate `isLoading`, `error`, and `data` fields. Violates "Model exclusive states as discriminated unions" rule. Fix: Replace with discriminated union on a `status` field.

3. **Use of `any` in submitPreferences**: The `body` parameter is cast as `any`. Violates "Use `unknown` at untyped edges, `any` nowhere" rule. Fix: Replace with `unknown` and add validation.

4. **Non-null assertion on array access**: `listings[0]!` assumes non-empty array. Violates "Replace assertion clusters" rule. Fix: Check for undefined.

5. **Unconstrained generic with property access**: `pickFields` uses `T` without constraints and casts to `Partial<T>`. Violates "Constrain generics to what you use" rule. Fix: Add constraint to `T`.

6. **Missing exhaustiveness in roleLabel**: The switch doesn't handle all possible role values and falls through silently. Violates "Write discriminated-union exhaustiveness checks" rule. Fix: Add `never` default case.

7. **Suppressed type checking with @ts-ignore**: `hydrateSession` uses `@ts-ignore`. Violates "No unjustified assertions" rule. Fix: Either fix the types or properly validate the response.

## Refactored types and code

```ts
import { useState } from "react";
import { z } from "zod";
import type { UserProfile, Listing } from "./types";

// Schema for validating user profile from API
const UserProfileSchema = z.object({
  id: z.string(),
  name: z.string(),
  email: z.string(),
  role: z.enum(["admin", "member", "billing"]),
});

type UserProfile = z.infer<typeof UserProfileSchema>;

// Schema for validating saved listings from localStorage
const SavedListingsSchema = z.array(z.object({
  id: z.string(),
  title: z.string(),
  // Add other required listing fields
}));

type Listing = z.infer<typeof SavedListingsSchema>[number];

export async function loadProfile(res: Response): Promise<UserProfile> {
  // Parse and validate the response at the trust boundary
  const rawData = await res.json();
  return UserProfileSchema.parse(rawData);
}

export function readRecentListings(): Listing[] {
  const raw = localStorage.getItem("recent-listings") ?? "[]";
  const parsed = JSON.parse(raw);
  return SavedListingsSchema.parse(parsed);
}

export type ProfileState =
  | { status: "idle" }
  | { status: "loading" }
  | { status: "success"; data: UserProfile }
  | { status: "error"; error: string };

export function useProfileState() {
  const [state, setState] = useState<ProfileState>({ status: "idle" });
  return { state, setState };
}

export async function submitPreferences(body: unknown) {
  // Validate the input before using it
  const PreferencesSchema = z.object({
    // Define the expected structure of preferences
    theme: z.enum(["light", "dark"]),
    notifications: z.boolean(),
  });
  
  const payload = PreferencesSchema.parse(body);
  await fetch("/api/preferences", {
    method: "POST",
    body: JSON.stringify({ prefs: payload }),
  });
}

export function firstSavedListingId(listings: Listing[]): string | undefined {
  // Check for empty array instead of using non-null assertion
  if (listings.length === 0) {
    return undefined;
  }
  return listings[0].id;
}

export function pickFields<T extends Record<string, unknown>>(
  obj: T, 
  keys: (keyof T)[]
): Partial<T> {
  const out: Partial<T> = {};
  for (const k of keys) {
    out[k] = obj[k];
  }
  return out;
}

function isValidRole(role: unknown): role is "admin" | "member" | "billing" {
  return typeof role === "string" && 
    ["admin", "member", "billing"].includes(role);
}

export function roleLabel(role: unknown): string {
  if (!isValidRole(role)) {
    return "Unknown role";
  }
  
  switch (role) {
    case "admin": return "Administrator";
    case "member": return "Member";
    case "billing": return "Billing contact";
    default: {
      const _exhaustiveCheck: never = role;
      return _exhaustiveCheck;
    }
  }
}

export async function hydrateSession(): Promise<void> {
  const res = await fetch("/api/session");
  const rawData = await res.json();
  
  // Schema for validating session data
  const SessionSchema = z.object({
    userId: z.string(),
    token: z.string(),
    expiresAt: z.string(),
  });
  
  const session = SessionSchema.parse(rawData);
  window.__session = session;
}
```

## Strictness config

```json
{
  "compilerOptions": {
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "exactOptionalPropertyTypes": true,
    "noImplicitAny": true,
    "noImplicitReturns": true,
    "noFallthroughCasesInSwitch": true,
    "noImplicitOverride": true,
    "noPropertyAccessFromIndexSignature": true,
    "noUncheckedIndexedAccess": true
  },
  "rules": {
    "@typescript-eslint/ban-ts-comment": "error"
  }
}
```

## Verification

1. **Check for unjustified `any` usage**:
   ```bash
   grep -rn ": any\|as any" src/features/listing/userProfile.ts
   ```
   Should return no results or only approved exceptions with justification comments.

2. **Verify schema parsing at boundaries**:
   ```bash
   grep -rn "\.json()" src/features/listing/userProfile.ts
   grep -rn "localStorage.getItem" src/features/listing/userProfile.ts
   ```
   All JSON parsing and localStorage reads should flow through schema validation.

3. **Verify exhaustiveness in discriminated unions**:
   ```bash
   grep -A5 "status.*success" src/features/listing/userProfile.ts
   grep -A5 "roleLabel" src/features/listing/userProfile.ts
   ```
   All discriminated unions should have exhaustive `switch` statements with `never` defaults.

4. **Check for non-null assertions**:
   ```bash
   grep -rn "!" src/features/listing/userProfile.ts
   ```
   Should find no non-null assertions, or only justified ones with comments.

5. **Verify generic constraints**:
   ```bash
   grep -A3 "pickFields" src/features/listing/userProfile.ts
   ```
   Generic parameters should be properly constrained with `extends`.
