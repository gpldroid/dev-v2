-- This event-trigger function is invoked by PostgreSQL's DDL event trigger, not the Data API.
-- Keep the SECURITY DEFINER helper unavailable to public API roles.
revoke all on function public.rls_auto_enable() from public, anon, authenticated;
