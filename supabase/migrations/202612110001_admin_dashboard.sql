-- Larache Web Dev admin portal: Supabase Auth + least-privilege RLS.
-- Create the first Auth user in Supabase Dashboard, then insert that user's UUID
-- into public.admin_members as owner (instructions in docs/ADMIN_SETUP.md).

create schema if not exists private;
revoke all on schema private from public, anon;
grant usage on schema private to authenticated;

create table if not exists public.admin_members (
  user_id uuid primary key references auth.users(id) on delete cascade,
  role text not null default 'editor'
    check (role in ('owner', 'admin', 'editor', 'viewer')),
  created_at timestamptz not null default now()
);

create table if not exists public.admin_activity (
  id bigint generated always as identity primary key,
  user_id uuid references auth.users(id) on delete set null,
  action text not null check (char_length(action) between 1 and 160),
  detail jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);

create index if not exists admin_activity_created_at_idx
  on public.admin_activity (created_at desc);
create index if not exists admin_activity_user_id_idx
  on public.admin_activity (user_id, created_at desc);

alter table public.admin_members enable row level security;
alter table public.admin_activity enable row level security;

-- Keep the SECURITY DEFINER helper outside exposed API schemas to avoid an RPC endpoint.
create or replace function private.is_larache_admin()
returns boolean
language sql
stable
security definer
set search_path = ''
as $$
  select exists (
    select 1 from public.admin_members
    where user_id = (select auth.uid())
      and role in ('owner', 'admin')
  );
$$;

revoke all on function private.is_larache_admin() from public, anon;
grant execute on function private.is_larache_admin() to authenticated;

drop policy if exists "Members can read their own membership" on public.admin_members;
create policy "Members can read their own membership"
  on public.admin_members for select to authenticated
  using (user_id = (select auth.uid()) or (select private.is_larache_admin()));

drop policy if exists "Members can read permitted activity" on public.admin_activity;
create policy "Members can read permitted activity"
  on public.admin_activity for select to authenticated
  using (user_id = (select auth.uid()) or (select private.is_larache_admin()));

drop policy if exists "Members can log their own activity" on public.admin_activity;
create policy "Members can log their own activity"
  on public.admin_activity for insert to authenticated
  with check (user_id = (select auth.uid()));

grant select on public.admin_members to authenticated;
grant select, insert on public.admin_activity to authenticated;
revoke insert, update, delete, truncate, references, trigger
  on public.admin_members from anon, authenticated;
revoke update, delete, truncate, references, trigger
  on public.admin_activity from anon, authenticated;

-- No public signup is required. Create users from Supabase Dashboard > Authentication.
-- Add each approved user's UUID to admin_members using the SQL in docs/ADMIN_SETUP.md.
