-- Keep admin tables inaccessible to anon and PUBLIC; authenticated receives only the operations used by the portal.
revoke all on table public.admin_members, public.admin_activity from anon, public;
revoke all on table public.admin_members, public.admin_activity from authenticated;
grant select on table public.admin_members to authenticated;
grant select, insert on table public.admin_activity to authenticated;
